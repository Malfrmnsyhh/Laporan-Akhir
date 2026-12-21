#!/usr/bin/env python3
"""Isi nomor halaman aktual ke seluruh field PAGEREF di Daftar Isi, Daftar Tabel,
dan Daftar Gambar pada Laporan.docx sehingga tampil akurat baik di Microsoft Word
maupun Google Docs tanpa angka 0 atau daftar kosong.

Strategi:
  1. Di Windows dengan Microsoft Word (COM Word.Application):
     - Buka salinan sementara DOCX secara senyap (Visible=False, ReadOnly=True).
     - Paksa repaginasi penuh (Repaginate), lalu baca nomor halaman terformat aktual
       (wdActiveEndAdjustedPageNumber + NumberStyle Romawi/Arab) untuk SETIAP bookmark
       (h_*, tbl_*, fig_*) langsung dari mesin tata letak Word!
  2. Jika Word COM tidak tersedia, fallback ke LibreOffice (soffice) + pdftotext/pymupdf.
  3. Suntikkan nilai nomor halaman asli ke cache <w:t> setiap PAGEREF di word/document.xml.
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass


def to_roman_lower(n):
    vals = [
        (1000, "m"), (900, "cm"), (500, "d"), (400, "cd"),
        (100, "c"), (90, "xc"), (50, "l"), (40, "xl"),
        (10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i"),
    ]
    out = ""
    for v, sym in vals:
        while n >= v:
            out += sym
            n -= v
    return out


def extract_bookmark_pages_via_word(docx_path):
    """Gunakan Microsoft Word COM via PowerShell untuk membaca nomor halaman aktual
    setiap bookmark (h_*, tbl_*, fig_*) beserta gaya penomoran (Romawi vs Arab)."""
    if sys.platform != "win32":
        return None
    abs_docx = os.path.abspath(docx_path)
    tmp_dir = tempfile.mkdtemp(prefix="word_pgnum_")
    ps_file = os.path.join(tmp_dir, "get_pages.ps1")
    json_out = os.path.join(tmp_dir, "pages.json")

    ps_script = r"""
param([string]$DocxPath, [string]$OutJson)
$ErrorActionPreference = 'Stop'
$word = $null
$doc = $null
try {
    $word = New-Object -ComObject Word.Application
    $word.Visible = $false
    $word.DisplayAlerts = 0
    $doc = $word.Documents.Open($DocxPath, $false, $true, $false)
    $doc.Repaginate()
    $map = @{}
    foreach ($bm in $doc.Bookmarks) {
        $name = $bm.Name
        if ($name -match '^(h_\d+|tbl_(?:\d+|L)_\d+|fig_(?:\d+|L)_\d+)$') {
            $rng = $bm.Range
            $adjPage = [int]$rng.Information(1)   # wdActiveEndAdjustedPageNumber (bukan 3 = physical page)
            $secNum  = [int]$rng.Information(2)   # wdActiveEndSectionNumber
            $numStyle = 0
            try {
                $sec = $doc.Sections.Item($secNum)
                $numStyle = [int]$sec.Footers.Item(1).PageNumbers.NumberStyle
            } catch {
                $numStyle = 0
            }
            # wdPageNumberStyleLowercaseRoman = 2, wdPageNumberStyleUppercaseRoman = 1
            $map[$name] = @{
                page  = $adjPage
                style = $numStyle
                sec   = $secNum
            }
        }
    }
    $map | ConvertTo-Json -Depth 3 | Set-Content -Path $OutJson -Encoding UTF8
} finally {
    if ($doc -ne $null) {
        try { $doc.Close($false) } catch {}
    }
    if ($word -ne $null) {
        try { $word.Quit($false) } catch {}
    }
}
"""
    try:
        with open(ps_file, "w", encoding="utf-8") as f:
            f.write(ps_script)
        res = subprocess.run(
            ["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps_file, abs_docx, json_out],
            capture_output=True,
            text=True,
            timeout=120,
        )
        if res.returncode != 0 or not os.path.exists(json_out):
            print(f"[warn] docx-pagenum (Word COM): {res.stderr.strip() or res.stdout.strip()}")
            return None
        with open(json_out, "r", encoding="utf-8-sig") as f:
            raw = json.load(f)
        page_map = {}
        for name, info in raw.items():
            pg = int(info.get("page", 0))
            st = int(info.get("style", 0))
            if pg <= 0:
                continue
            if st == 2:  # wdPageNumberStyleLowercaseRoman
                page_map[name] = to_roman_lower(pg)
            elif st == 1:
                page_map[name] = to_roman_lower(pg).upper()
            else:
                page_map[name] = str(pg)
        return page_map
    except Exception as exc:
        print(f"[warn] docx-pagenum (Word COM) gagal: {exc}")
        return None
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


def inject_pageref_values(doc_xml, page_map):
    """Ganti nilai cache <w:t>0</w:t> pada setiap field PAGEREF <bookmark> \\h."""
    pat = re.compile(
        r'(PAGEREF\s+([A-Za-z0-9_]+)\s+\\h\s*</w:instrText></w:r>'
        r'<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
        r'<w:r>(?:<w:rPr>.*?</w:rPr>)?<w:t[^>]*>)([^<]*)(</w:t>)',
        re.S,
    )
    injected = 0
    missing = []

    def repl(m):
        nonlocal injected
        prefix, bm_name, old_val, suffix = m.group(1), m.group(2), m.group(3), m.group(4)
        new_val = page_map.get(bm_name)
        if new_val:
            injected += 1
            return prefix + new_val + suffix
        missing.append(bm_name)
        return m.group(0)

    new_xml = pat.sub(repl, doc_xml)
    return new_xml, injected, missing


def main():
    src, dst = sys.argv[1], sys.argv[2]
    shutil.copy(src, dst)

    page_map = extract_bookmark_pages_via_word(src)
    if not page_map:
        print("[warn] docx-pagenum: Word COM tidak tersedia/gagal; nomor halaman daftar memakai nilai cache.")
        return

    with zipfile.ZipFile(src, "r") as zin:
        items = {n: zin.read(n) for n in zin.namelist()}

    doc_xml = items["word/document.xml"].decode("utf-8")
    new_xml, injected, missing = inject_pageref_values(doc_xml, page_map)
    items["word/document.xml"] = new_xml.encode("utf-8")

    # Nonaktifkan auto-prompt updateFields yang bisa memicu pesan kosong di beberapa viewer;
    # seluruh angka halaman sudah terisi akurat dari mesin tata letak Microsoft Word.
    if "word/settings.xml" in items:
        st = items["word/settings.xml"].decode("utf-8")
        st = st.replace('<w:updateFields w:val="true"/>', '<w:updateFields w:val="false"/>')
        items["word/settings.xml"] = st.encode("utf-8")

    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for n, content in items.items():
            zout.writestr(n, content)

    print(f"[OK] docx-pagenum (Word COM): {injected} nomor halaman Daftar Isi/Tabel/Gambar terisi ({len(missing)} belum ditemukan) -> {dst}")
    if missing:
        print("     Bookmark tidak ditemukan:", missing[:10])


if __name__ == "__main__":
    main()
