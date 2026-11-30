#!/usr/bin/env python3
"""Isi nomor halaman terformat aktual (wdActiveEndAdjustedPageNumber) ke seluruh field
PAGEREF di Daftar Isi, Daftar Gambar, dan Daftar Tabel pada 02-laporan-pkl/Laporan.docx
menggunakan Microsoft Word COM agar tampil akurat di Word maupun Google Docs."""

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
    if sys.platform != "win32":
        return None
    abs_docx = os.path.abspath(docx_path)
    tmp_dir = tempfile.mkdtemp(prefix="word_pgnum_pkl_")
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
        if ($name -match '^(h_\d+|tbl_\d+_\d+|fig_\d+_\d+)$') {
            $rng = $bm.Range
            $adjPage = [int]$rng.Information(1)   # wdActiveEndAdjustedPageNumber
            $secNum  = [int]$rng.Information(2)   # wdActiveEndSectionNumber
            $numStyle = 0
            try {
                $sec = $doc.Sections.Item($secNum)
                $numStyle = [int]$sec.Footers.Item(1).PageNumbers.NumberStyle
            } catch {
                $numStyle = 0
            }
            $map[$name] = @{
                page  = $adjPage
                style = $numStyle
                sec   = $secNum
            }
        }
    }
    $map | ConvertTo-Json -Depth 3 | Set-Content -Path $OutJson -Encoding UTF8
} finally {
    if ($doc -ne $null) { try { $doc.Close($false) } catch {} }
    if ($word -ne $null) { try { $word.Quit($false) } catch {} }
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
            if st == 2:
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
        prefix, bm_name, suffix = m.group(1), m.group(2), m.group(4)
        new_val = page_map.get(bm_name)
        if new_val:
            injected += 1
            return prefix + new_val + suffix
        missing.append(bm_name)
        return m.group(0)

    return pat.sub(repl, doc_xml), injected, missing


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

    if "word/settings.xml" in items:
        st = items["word/settings.xml"].decode("utf-8")
        st = st.replace('<w:updateFields w:val="true"/>', '<w:updateFields w:val="false"/>')
        items["word/settings.xml"] = st.encode("utf-8")

    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for n, content in items.items():
            zout.writestr(n, content)

    print(f"[OK] docx-pagenum (02-laporan-pkl Word COM): {injected} nomor halaman Daftar Isi/Gambar/Tabel terisi ({len(missing)} belum ditemukan) -> {dst}")
    if missing:
        print("     Bookmark tidak ditemukan:", missing[:10])


if __name__ == "__main__":
    main()
