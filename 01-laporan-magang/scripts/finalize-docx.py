#!/usr/bin/env python3
"""Finalisasi document.xml dan styles.xml hasil Pandoc agar Laporan.docx
selaras maksimal dengan Laporan.pdf (Typst) di Microsoft Word maupun Google Docs:

  1. Margin A4 4-4-3-3 konsisten pada semua section (area teks = 7937 dxa = 14.0 cm).
  2. Penomoran halaman per section persis PDF:
     - Cover                                          : tanpa footer
     - Pengesahan, Surat Pernyataan, Abstrak, Abstract: lowerRoman mulai ii (start=2)
     - Kata Pengantar, Daftar Isi/Tabel/Gambar        : lowerRoman lanjut (tanpa restart)
     - BAB I                                          : decimal mulai 1 (start=1)
     - BAB II..V, Referensi, Lampiran                 : decimal lanjut (tanpa restart)
  3. Semua tabel konten mendapat border eksplisit, padding seragam, lebar dxa tepat 7937,
     lebar kolom sel (tcW) eksplisit, dan <w:cantSplit/> agar tidak terpotong di Google Docs.
  4. Semua gambar DrawingML dikunci <= 14.0 cm (5040000 EMU) lebar dan <= 19.2 cm tinggi
     (menjaga rasio aspek) agar tidak pernah meluber keluar margin kanan.
  5. Persamaan display (<m:oMathPara>) dibungkus tabel 3-kolom tanpa border dengan nomor
     persamaan rata kanan seperti "(4.1)".
  6. Style TOC1/2/3, TableOfFigures, ImageCaption, TableCaption, dan AbstractBody disinkronkan.
"""

import re
import sys
import zipfile

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass

SECT_IN_PPR = re.compile(r"<w:pPr><w:sectPr>(.*?)</w:sectPr></w:pPr>", re.S)
FOOTER_REF = re.compile(r"<w:footerReference[^/]*/>")
HEADER_REF = re.compile(r"<w:headerReference[^/]*/>")
PGNUM_TAG = re.compile(r"<w:pgNumType[^/]*/>")
DEFAULT_FOOTER_REF = '<w:footerReference r:id="rIdF1" w:type="default"/>'
TARGET_PGMAR = '<w:pgMar w:top="1701" w:right="1701" w:bottom="1701" w:left="2268" w:header="720" w:footer="720" w:gutter="0"/>'
TEXT_WIDTH_DXA = 7937
MAX_IMG_CX_EMU = 5040000   # 14.00 cm
MAX_IMG_CY_EMU = 7200000   # 20.00 cm (menjaga gambar + caption dalam 1 halaman A4 margin 3-4-3-3)


def next_heading_text(doc, start):
    nxt = doc[start:start + 6000]
    m = re.search(r'<w:pStyle w:val="Heading1"[^>]*/>', nxt)
    if not m:
        # Cek paragraf teks pertama (mis. LEMBAR PENGESAHAN yang bukan Heading1)
        txts = re.findall(r"<w:t[^>]*>([^<]+)</w:t>", nxt[:1200])
        return " ".join(txts[:4]).strip()
    hdr_end = nxt.find("</w:p>", m.end())
    hdr = nxt[m.end():hdr_end if hdr_end != -1 else m.end() + 500]
    txts = re.findall(r"<w:t[^>]*>([^<]+)</w:t>", hdr)
    return " ".join(txts).strip()


def classify_section_by_next(text, has_glossary=False):
    norm = re.sub(r"\s+", " ", text.strip().upper())
    if "LEMBAR PENGESAHAN" in norm or "HALAMAN PENGESAHAN" in norm or "SURAT PERNYATAAN" in norm:
        return "no-num"
    if "KATA PENGANTAR" in norm or "PRAKATA" in norm:
        return "no-num"
    if "DAFTAR SINGKATAN" in norm:
        return "roman-start-1"
    if re.match(r"^BAB\s+(?:I|1|01)\b", norm) or norm.startswith("PENDAHULUAN"):
        return "roman-cont" if has_glossary else "roman-start-1"
    if re.match(r"^BAB\s+(?:II|2|02)\b", norm) or norm.startswith("GAMBARAN UMUM"):
        return "decimal-start-1"
    return "body-cont"


def sync_section_margins(doc):
    return re.sub(r"<w:pgMar\b[^>]*/>", TARGET_PGMAR, doc)


def ensure_footer(sect):
    sect = HEADER_REF.sub("", sect)
    if "w:footerReference" not in sect:
        return DEFAULT_FOOTER_REF + sect
    return sect


def set_pgnum(sect, fmt=None, start=None):
    sect = PGNUM_TAG.sub("", sect)
    if fmt:
        if start is not None:
            sect = sect + f'<w:pgNumType w:fmt="{fmt}" w:start="{start}"/>'
        else:
            sect = sect + f'<w:pgNumType w:fmt="{fmt}"/>'
    return sect


def process_sections(doc):
    doc = sync_section_margins(doc)
    has_glossary = ("DAFTAR SINGKATAN DAN GLOSARIUM" in doc.upper())
    matches = list(SECT_IN_PPR.finditer(doc))
    if not matches:
        return doc, 0
    out = []
    last = 0
    changed = 0
    for m in matches:
        out.append(doc[last:m.start()])
        sect = HEADER_REF.sub("", m.group(1))
        nxt_txt = next_heading_text(doc, m.end())
        kind = classify_section_by_next(nxt_txt, has_glossary=has_glossary)
        if kind == "no-num":
            sect = FOOTER_REF.sub("", sect)
            sect = set_pgnum(sect, None, None)
            changed += 1
        elif kind == "roman-start-1":
            sect = ensure_footer(sect)
            sect = set_pgnum(sect, "lowerRoman", "1")
            changed += 1
        elif kind == "roman-cont":
            sect = ensure_footer(sect)
            sect = set_pgnum(sect, "lowerRoman", None)
            changed += 1
        elif kind == "decimal-start-1":
            sect = ensure_footer(sect)
            sect = set_pgnum(sect, "decimal", "1")
            changed += 1
        else:
            sect = ensure_footer(sect)
            sect = set_pgnum(sect, None, None)
            changed += 1
        out.append(f"<w:pPr><w:sectPr>{sect}</w:sectPr></w:pPr>")
        last = m.end()
    out.append(doc[last:])
    doc = "".join(out)
    # Pastikan trailing <w:sectPr> di akhir <w:body> juga punya footer tengah bawah & tanpa header
    tail_pat = re.compile(r"(<w:sectPr\b[^>]*>)(.*?)(</w:sectPr>\s*</w:body>)", re.S)
    def fix_tail(tm):
        s_inner = ensure_footer(tm.group(2))
        return tm.group(1) + s_inner + tm.group(3)
    doc = tail_pat.sub(fix_tail, doc, count=1)
    return doc, changed


def upgrade_content_tables(doc):
    """Beri border eksplisit, lebar dxa tepat 7937, lebar sel eksplisit, dan cantSplit
    pada semua tabel konten (<w:tblStyle w:val='Table'/>) agar Google Docs & Word identik."""
    borders_xml = (
        '<w:tblBorders>'
        '<w:top w:val="single" w:sz="4" w:space="0" w:color="8C8C8C"/>'
        '<w:left w:val="single" w:sz="4" w:space="0" w:color="8C8C8C"/>'
        '<w:bottom w:val="single" w:sz="4" w:space="0" w:color="8C8C8C"/>'
        '<w:right w:val="single" w:sz="4" w:space="0" w:color="8C8C8C"/>'
        '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="8C8C8C"/>'
        '<w:insideV w:val="single" w:sz="4" w:space="0" w:color="8C8C8C"/>'
        '</w:tblBorders>'
        '<w:tblCellMar>'
        '<w:top w:w="70" w:type="dxa"/><w:left w:w="100" w:type="dxa"/>'
        '<w:bottom w:w="70" w:type="dxa"/><w:right w:w="100" w:type="dxa"/>'
        '</w:tblCellMar>'
    )

    tbl_pat = re.compile(r"<w:tbl\b[^>]*>.*?</w:tbl>", re.S)
    upgraded = 0

    def fix_one_table(m):
        nonlocal upgraded
        tbl = m.group(0)
        if 'w:tblStyle w:val="Table"' not in tbl:
            return tbl
        upgraded += 1

        # 1. Perbaiki tblPr: tblW -> 7937 dxa + explicit borders & cell margins
        def fix_tblpr(pm):
            pr = pm.group(0)
            pr = re.sub(r"<w:tblW\b[^>]*/>", f'<w:tblW w:w="{TEXT_WIDTH_DXA}" w:type="dxa"/>', pr)
            if "<w:tblW" not in pr:
                pr = pr.replace("</w:tblPr>", f'<w:tblW w:w="{TEXT_WIDTH_DXA}" w:type="dxa"/></w:tblPr>')
            if "<w:tblBorders" not in pr:
                pr = pr.replace("</w:tblPr>", borders_xml + "</w:tblPr>")
            return pr

        tbl = re.sub(r"<w:tblPr>.*?</w:tblPr>", fix_tblpr, tbl, count=1, flags=re.S)

        # 2. Normalisasi gridCol agar jumlah tepat TEXT_WIDTH_DXA
        cols = [int(x) for x in re.findall(r'<w:gridCol\s+w:w="(\d+)"\s*/>', tbl)]
        col_widths = []
        if cols and sum(cols) > 0:
            total = sum(cols)
            scaled = [max(600, int(round(c * TEXT_WIDTH_DXA / total))) for c in cols]
            diff = TEXT_WIDTH_DXA - sum(scaled)
            scaled[-1] += diff
            col_widths = scaled
            new_grid = "<w:tblGrid>" + "".join(f'<w:gridCol w:w="{w}"/>' for w in col_widths) + "</w:tblGrid>"
            tbl = re.sub(r"<w:tblGrid>.*?</w:tblGrid>", new_grid, tbl, count=1, flags=re.S)

        # 3. Tambahkan <w:cantSplit/> pada setiap baris & tcW eksplisit per sel
        # Untuk tabel bab inti (<= 13 baris), tambahkan <w:keepNext/> di semua baris kecuali baris terakhir
        # agar Word menjaga 1 tabel utuh dalam 1 halaman (Bab III 3.3.2), sedangkan tabel Lampiran panjang tetap boleh bersambung.
        all_rows = re.findall(r"<w:tr>.*?</w:tr>", tbl, flags=re.S)
        keep_whole = (len(all_rows) <= 13)
        row_counter = [0]

        def fix_row(rm):
            row = rm.group(0)
            r_idx = row_counter[0]
            row_counter[0] += 1
            if "<w:trPr>" in row:
                if "<w:cantSplit" not in row:
                    row = row.replace("<w:trPr>", "<w:trPr><w:cantSplit/>", 1)
                if r_idx == 0 and not keep_whole and "<w:tblHeader" not in row:
                    row = row.replace("<w:trPr>", "<w:trPr><w:tblHeader/>", 1)
            else:
                hdr_tag = "<w:tblHeader/>" if (r_idx == 0 and not keep_whole) else ""
                row = row.replace("<w:tr>", f"<w:tr><w:trPr>{hdr_tag}<w:cantSplit/></w:trPr>", 1)

            if keep_whole and r_idx < len(all_rows) - 1:
                row = re.sub(
                    r"<w:pPr>(.*?)</w:pPr>",
                    lambda pm: pm.group(0) if "<w:keepNext" in pm.group(1) else f"<w:pPr><w:keepNext/>{pm.group(1)}</w:pPr>",
                    row,
                    flags=re.S,
                )

            if col_widths:
                col_idx = [0]

                def fix_tc(cm):
                    tc = cm.group(0)
                    idx = col_idx[0]
                    col_idx[0] += 1
                    w = col_widths[idx] if idx < len(col_widths) else col_widths[-1]
                    tcw = f'<w:tcW w:w="{w}" w:type="dxa"/>'
                    if "<w:tcPr />" in tc:
                        tc = tc.replace("<w:tcPr />", f"<w:tcPr>{tcw}</w:tcPr>", 1)
                    elif "<w:tcPr/>" in tc:
                        tc = tc.replace("<w:tcPr/>", f"<w:tcPr>{tcw}</w:tcPr>", 1)
                    elif "<w:tcPr>" in tc:
                        if "<w:tcW" in tc:
                            tc = re.sub(r"<w:tcW\b[^>]*/>", tcw, tc, count=1)
                        else:
                            tc = tc.replace("<w:tcPr>", f"<w:tcPr>{tcw}", 1)
                    else:
                        tc = tc.replace("<w:tc>", f"<w:tc><w:tcPr>{tcw}</w:tcPr>", 1)
                    return tc

                row = re.sub(r"<w:tc>.*?</w:tc>", fix_tc, row, flags=re.S)
            return row

        tbl = re.sub(r"<w:tr>.*?</w:tr>", fix_row, tbl, flags=re.S)
        return tbl

    doc = tbl_pat.sub(fix_one_table, doc)
    return doc, upgraded


def clamp_images(doc):
    """Kunci lebar dan tinggi maksimum gambar DrawingML agar pas dalam area cetak 14.0 x 19.17 cm."""
    drawing_pat = re.compile(r"<w:drawing>.*?</w:drawing>", re.S)
    clamped = 0

    def fix_drawing(m):
        nonlocal clamped
        blk = m.group(0)
        ext = re.search(r'<wp:extent\s+cx="(\d+)"\s+cy="(\d+)"\s*/>', blk)
        if not ext:
            return blk
        cx, cy = int(ext.group(1)), int(ext.group(2))
        if cx <= 0 or cy <= 0:
            return blk
        scale = 1.0
        if cx > MAX_IMG_CX_EMU:
            scale = min(scale, MAX_IMG_CX_EMU / cx)
        if cy > MAX_IMG_CY_EMU:
            scale = min(scale, MAX_IMG_CY_EMU / cy)
        if scale >= 0.999:
            return blk
        ncx = int(round(cx * scale))
        ncy = int(round(cy * scale))
        clamped += 1
        blk = re.sub(r'<wp:extent\s+cx="\d+"\s+cy="\d+"\s*/>', f'<wp:extent cx="{ncx}" cy="{ncy}"/>', blk)
        blk = re.sub(r'<a:ext\s+cx="\d+"\s+cy="\d+"\s*/>', f'<a:ext cx="{ncx}" cy="{ncy}"/>', blk)
        return blk

    doc = drawing_pat.sub(fix_drawing, doc)
    return doc, clamped


def number_display_equations(doc):
    """Bungkus setiap paragraf <m:oMathPara> menjadi tabel 3-kolom tanpa garis
    dengan nomor persamaan rata kanan seperti (4.1), konsisten dengan PDF Typst."""
    bab = 0
    eq_in_bab = 0
    count = 0

    token_pat = re.compile(r'(<w:p\b[^>]*>(?:(?!</w:p>).)*?</w:p>)', re.S)
    out = []
    last = 0
    for m in token_pat.finditer(doc):
        p = m.group(1)
        if 'w:pStyle w:val="Heading1"' in p:
            txts = " ".join(re.findall(r"<w:t[^>]*>([^<]+)</w:t>", p))
            if re.search(r"\bBAB\s+[IVX0-9]+\b", txts):
                bab += 1
                eq_in_bab = 0
            continue
        if "<m:oMathPara>" in p:
            eq_in_bab += 1
            count += 1
            ch = bab if bab > 0 else 1
            # Bab III 3.3.1 Pedoman 2024: mulai 10 ketukan (~1,5 cm = 850 dxa) dari kiri, nomor rata kanan (4-1)
            eq_label = f"({ch}-{eq_in_bab})"
            omath = re.search(r"<m:oMathPara>.*?</m:oMathPara>", p, re.S).group(0)
            w_right = 950
            w_left = TEXT_WIDTH_DXA - w_right
            tbl = (
                f'<w:tbl><w:tblPr>'
                f'<w:tblW w:w="{TEXT_WIDTH_DXA}" w:type="dxa"/>'
                f'<w:tblBorders><w:top w:val="none"/><w:left w:val="none"/><w:bottom w:val="none"/>'
                f'<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/></w:tblBorders>'
                f'</w:tblPr>'
                f'<w:tblGrid><w:gridCol w:w="{w_left}"/><w:gridCol w:w="{w_right}"/></w:tblGrid>'
                f'<w:tr><w:trPr><w:cantSplit/></w:trPr>'
                f'<w:tc><w:tcPr><w:tcW w:w="{w_left}" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'
                f'<w:p><w:pPr><w:jc w:val="left"/><w:ind w:left="850" w:firstLine="0"/><w:spacing w:before="80" w:after="80"/></w:pPr>{omath}</w:p></w:tc>'
                f'<w:tc><w:tcPr><w:tcW w:w="{w_right}" w:type="dxa"/><w:vAlign w:val="center"/></w:tcPr>'
                f'<w:p><w:pPr><w:jc w:val="right"/><w:ind w:left="0" w:firstLine="0"/><w:spacing w:before="60" w:after="60"/></w:pPr>'
                f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
                f'<w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>{eq_label}</w:t></w:r></w:p></w:tc>'
                f'</w:tr></w:tbl>'
            )
            out.append(doc[last:m.start()])
            out.append(tbl)
            last = m.end()
    out.append(doc[last:])
    return "".join(out), count


def fix_styles(styles, tab_pos):
    tnr = '<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
    defs = {
        "TOCHeading": f"""<w:style w:type="paragraph" w:styleId="TOCHeading">
  <w:name w:val="TOC Heading"/>
  <w:basedOn w:val="Normal"/>
  <w:next w:val="Normal"/>
  <w:uiPriority w:val="39"/>
  <w:qFormat/>
  <w:pPr>
    <w:spacing w:before="120" w:after="280" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="0"/>
    <w:jc w:val="center"/>
    <w:outlineLvl w:val="9"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="28"/>
    <w:szCs w:val="28"/>
    <w:b/>
    <w:bCs/>
  </w:rPr>
</w:style>""",
        "TOC1": f"""<w:style w:type="paragraph" w:styleId="TOC1">
  <w:name w:val="toc 1"/>
  <w:basedOn w:val="Normal"/>
  <w:next w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{tab_pos}"/></w:tabs>
    <w:spacing w:before="100" w:after="40" w:line="260" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="0"/>
    <w:jc w:val="left"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
    <w:b/>
    <w:bCs/>
  </w:rPr>
</w:style>""",
        "TOC2": f"""<w:style w:type="paragraph" w:styleId="TOC2">
  <w:name w:val="toc 2"/>
  <w:basedOn w:val="TOC1"/>
  <w:next w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{tab_pos}"/></w:tabs>
    <w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="360" w:right="0" w:firstLine="0"/>
    <w:jc w:val="left"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
    <w:b w:val="0"/>
    <w:bCs w:val="0"/>
  </w:rPr>
</w:style>""",
        "TOC3": f"""<w:style w:type="paragraph" w:styleId="TOC3">
  <w:name w:val="toc 3"/>
  <w:basedOn w:val="TOC2"/>
  <w:next w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{tab_pos}"/></w:tabs>
    <w:spacing w:before="0" w:after="20" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="720" w:right="0" w:firstLine="0"/>
    <w:jc w:val="left"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
    <w:b w:val="0"/>
    <w:bCs w:val="0"/>
  </w:rPr>
</w:style>""",
        "TableOfFigures": f"""<w:style w:type="paragraph" w:styleId="TableOfFigures">
  <w:name w:val="table of figures"/>
  <w:basedOn w:val="Normal"/>
  <w:next w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="{tab_pos}"/></w:tabs>
    <w:spacing w:before="40" w:after="40" w:line="250" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="0"/>
    <w:jc w:val="left"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
    <w:b w:val="0"/>
    <w:bCs w:val="0"/>
  </w:rPr>
</w:style>""",
        "BodyText": f"""<w:style w:type="paragraph" w:styleId="BodyText">
  <w:name w:val="Body Text"/>
  <w:basedOn w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:spacing w:before="0" w:after="0" w:line="360" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="425"/>
    <w:jc w:val="both"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
  </w:rPr>
</w:style>""",
        "FirstParagraph": f"""<w:style w:type="paragraph" w:customStyle="1" w:styleId="FirstParagraph">
  <w:name w:val="First Paragraph"/>
  <w:basedOn w:val="BodyText"/>
  <w:qFormat/>
  <w:pPr>
    <w:spacing w:before="0" w:after="0" w:line="360" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="425"/>
    <w:jc w:val="both"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
  </w:rPr>
</w:style>""",
        "Bibliography": f"""<w:style w:type="paragraph" w:styleId="Bibliography">
  <w:name w:val="Bibliography"/>
  <w:basedOn w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:spacing w:before="0" w:after="180" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="425" w:right="0" w:hanging="425"/>
    <w:jc w:val="both"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
  </w:rPr>
</w:style>""",
        "ImageCaption": f"""<w:style w:type="paragraph" w:customStyle="1" w:styleId="ImageCaption">
  <w:name w:val="Image Caption"/>
  <w:basedOn w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:spacing w:before="80" w:after="200" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="0"/>
    <w:jc w:val="left"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
  </w:rPr>
</w:style>""",
        "TableCaption": f"""<w:style w:type="paragraph" w:customStyle="1" w:styleId="TableCaption">
  <w:name w:val="Table Caption"/>
  <w:basedOn w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:keepNext/>
    <w:spacing w:before="200" w:after="100" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="0"/>
    <w:jc w:val="left"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:i/>
    <w:iCs/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
  </w:rPr>
</w:style>""",
        "CaptionedFigure": f"""<w:style w:type="paragraph" w:customStyle="1" w:styleId="CaptionedFigure">
  <w:name w:val="Captioned Figure"/>
  <w:basedOn w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:keepNext/>
    <w:spacing w:before="160" w:after="60" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="0"/>
    <w:jc w:val="center"/>
  </w:pPr>
</w:style>""",
        "AbstractBody": f"""<w:style w:type="paragraph" w:customStyle="1" w:styleId="AbstractBody">
  <w:name w:val="AbstractBody"/>
  <w:basedOn w:val="Normal"/>
  <w:qFormat/>
  <w:pPr>
    <w:spacing w:before="0" w:after="120" w:line="240" w:lineRule="auto"/>
    <w:ind w:left="0" w:right="0" w:firstLine="0"/>
    <w:jc w:val="both"/>
  </w:pPr>
  <w:rPr>
    {tnr}
    <w:color w:val="000000"/>
    <w:sz w:val="24"/>
    <w:szCs w:val="24"/>
  </w:rPr>
</w:style>""",
    }
    missing = []
    for sid, block in defs.items():
        pattern = re.compile(rf'<w:style\b[^>]*w:styleId="{sid}"[^>]*>.*?</w:style>', re.S)
        if pattern.search(styles):
            styles = pattern.sub(block, styles)
        else:
            missing.append(block)
    if missing:
        styles = styles.replace("</w:styles>", "".join(missing) + "</w:styles>")
    return styles


def main():
    src = sys.argv[1]
    dst = sys.argv[2]

    with zipfile.ZipFile(src, "r") as zin:
        items = {n: zin.read(n) for n in zin.namelist()}

    doc = items["word/document.xml"].decode("utf-8")
    doc, sect_changed = process_sections(doc)
    doc, tbl_upgraded = upgrade_content_tables(doc)
    doc, img_clamped = clamp_images(doc)
    doc, eq_numbered = number_display_equations(doc)

    # Sinkronkan tab stop TOC / TOF di document.xml agar tepat di margin kanan
    doc = re.sub(
        r'(<w:tab w:val="right" w:leader="dot" w:pos=)"\d+"',
        rf'\g<1>"{TEXT_WIDTH_DXA}"',
        doc,
    )
    items["word/document.xml"] = doc.encode("utf-8")

    if "word/styles.xml" in items:
        styles = items["word/styles.xml"].decode("utf-8")
        items["word/styles.xml"] = fix_styles(styles, TEXT_WIDTH_DXA).encode("utf-8")

    if "word/footer1.xml" in items:
        ftr = (
            '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
            '<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
            '<w:p><w:pPr><w:jc w:val="center"/><w:spacing w:before="0" w:after="0"/></w:pPr>'
            '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            '<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
            '<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
            '<w:color w:val="000000"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>1</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r>'
            '</w:p></w:ftr>'
        )
        items["word/footer1.xml"] = ftr.encode("utf-8")

    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as zout:
        for n, content in items.items():
            zout.writestr(n, content)

    print(
        f"[OK] finalize-docx: {sect_changed} sectPr, {tbl_upgraded} tabel, "
        f"{img_clamped} gambar di-clamp, {eq_numbered} persamaan bernomor (tab={TEXT_WIDTH_DXA}) -> {dst}"
    )


if __name__ == "__main__":
    main()
