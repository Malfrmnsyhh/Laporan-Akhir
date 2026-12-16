#!/usr/bin/env python3
"""
Minimalist Corporate-Academic PowerPoint Builder — Presentasi Sidang PKL Konversi
MSDC Enterprise ERP — PT Jawa Pos Media Televisi (JTV) Surabaya
Pemilik: Muhammad Akmal Firmansyah (NPM 24081010291)

Gaya visual: Minimalis bersih mengacu TEMPLATE-ANALYSIS.md (tanpa ornamen setengah lingkaran/kubah).
Gelombang 1: Slide 01-06; Gelombang 2A: Slide 07-11; Gelombang 2B Final: Slide 12-16 (Total 16 slide).
Kanvas: 13.333 x 7.500 in (16:9 standar).
"""

from __future__ import annotations

import argparse
import io
from pathlib import Path
from typing import Any

from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, MSO_AUTO_SIZE, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

BASE_DIR = Path(__file__).resolve().parent

SLIDE_W = 13.333
SLIDE_H = 7.500
MARGIN_X = 0.667
CONTENT_W = 12.000

FONT_MAIN = "Segoe UI"
FONT_KPI = "Bahnschrift"
FONT_MONO = "Consolas"

# Palet minimalis korporat-akademik (100% dari hasil bedah template baru)
C = {
    "navy": "#002655",
    "navy_card": "#0A366C",
    "navy_line": "#1E3A8A",
    "orange": "#FF6C00",
    "cyan": "#0891B2",
    "white": "#FFFFFF",
    "slate50": "#F8FAFC",
    "slate100": "#F1F5F9",
    "soft_blue": "#F0F4F8",
    "warm_tint": "#FFF7ED",
    "warm_ink": "#9A3412",
    "border": "#E2E8F0",
    "img_border": "#CBD5E1",
    "ink_dark": "#0F172A",
    "ink_body": "#334155",
    "ink_muted": "#475569",
    "ink_light": "#FFFFFF",
    "ink_light_sub": "#CBD5E1",
    "ink_light_dim": "#94A3B8",
    "ink_light_soft": "#E2E8F0",
    "ok_bg": "#ECFDF5",
    "ok_ink": "#065F46",
    "warn_bg": "#FFFBEB",
    "warn_ink": "#92400E",
    "crit_bg": "#FEF2F2",
    "crit_ink": "#991B1B",
}

ASSETS = {
    "PPT-ID-01": "../01-laporan-magang/gambar/01-profil/logo-upn.png",
    "PPT-ID-02": "../01-laporan-magang/gambar/01-profil/logo-jtv.png",
    "PPT-ID-04": "../01-laporan-magang/gambar/01-profil/Logo-Tut-Wuri-Handayani-PNG-Warna.webp",
    "PPT-ID-05": "../01-laporan-magang/gambar/01-profil/logo-BLU-Speed.png",
    "PPT-ID-06": "../01-laporan-magang/gambar/01-profil/Primary_Horizontal-Logo.png",
    "PPT-FIG-02": "../01-laporan-magang/gambar/02-uiux-figma/FIG-02.png",
    "PPT-FIG-03": "../01-laporan-magang/gambar/02-uiux-figma/FIG-03.png",
    "PPT-FIG-04": "../01-laporan-magang/gambar/02-uiux-figma/FIG-04.png",
    "PPT-SYS-01": "../01-laporan-magang/gambar/03-dc-ops/00-dfd-konteks-dc-ops.png",
    "PPT-K1-03": "../01-laporan-magang/gambar/03-dc-ops/k1-rack-visual-42u.png",
    "PPT-K2-02": "../01-laporan-magang/gambar/03-dc-ops/k2-cross-connect-ipam.png",
    "PPT-K3-01": "../01-laporan-magang/gambar/03-dc-ops/k3-dashboard-telemetri.png",
    "PPT-K3-03": "../01-laporan-magang/gambar/03-dc-ops/k3-cctv-hls-modal.png",
    "PPT-K4-01": "../01-laporan-magang/gambar/03-dc-ops/k4-work-order-ticket.png",
    "PPT-K4-02": "../01-laporan-magang/gambar/03-dc-ops/k4-usage-surat-dc.png",
    "PPT-K5-02": "../01-laporan-magang/gambar/03-dc-ops/k5-ebadge-lifecycle-komposit.png",
    "PPT-K5-03": "../01-laporan-magang/gambar/03-dc-ops/k5-scanner-antireplay-komposit.png",
    "PPT-INT-01": "../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-01.png",
    "PPT-INT-02": "../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-02.png",
    "PPT-INT-03": "../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-03.png",
    "PPT-INT-04": "../01-laporan-magang/gambar/04-integrasi-tim/INT-UI-04.png",
    "PPT-TST-01": "../01-laporan-magang/gambar/05-pengujian/04-phpunit-automated-tests.png",
    "PPT-TST-04": "../01-laporan-magang/gambar/05-pengujian/03-postman-security-409.png",
    "PPT-WFO-02": "../01-laporan-magang/gambar/06-wfo/2.jpeg",
}


def rgb(hex_str: str) -> RGBColor:
    h = hex_str.lstrip("#")
    return RGBColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16))


def asset_path(asset_id: str) -> Path:
    p = (BASE_DIR / ASSETS[asset_id]).resolve()
    if not p.is_file():
        raise FileNotFoundError(f"Aset {asset_id} tidak ditemukan: {p}")
    return p


def set_slide_bg(slide: Any, hex_color: str) -> None:
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = rgb(hex_color)


def add_rect(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    fill: str | None = None,
    line: str | None = None,
    line_pt: float = 0.75,
    rounded: bool = False,
    radius: float = 0.08,
) -> Any:
    if w <= 0 or h <= 0:
        raise ValueError(f"Bounding box tidak valid: ({x}, {y}, {w}, {h})")
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = rgb(fill)
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = rgb(line)
        sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    if rounded and len(sh.adjustments) > 0:
        sh.adjustments[0] = radius
    sh.shadow.inherit = False
    return sh


def add_textbox(
    slide: Any,
    x: float,
    y: float,
    w: float,
    h: float,
    paragraphs: list[dict[str, Any]],
    align: PP_ALIGN = PP_ALIGN.LEFT,
    valign: MSO_ANCHOR = MSO_ANCHOR.TOP,
    margin: tuple[float, float, float, float] = (0.02, 0.02, 0.01, 0.01),
) -> Any:
    if w <= 0 or h <= 0:
        raise ValueError(f"Textbox bbox tidak valid: ({x}, {y}, {w}, {h})")
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = valign
    tf.margin_left = Inches(margin[0])
    tf.margin_right = Inches(margin[1])
    tf.margin_top = Inches(margin[2])
    tf.margin_bottom = Inches(margin[3])

    for idx, pspec in enumerate(paragraphs):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = pspec.get("align", align)
        if "space_before" in pspec:
            p.space_before = Pt(pspec["space_before"])
        if "space_after" in pspec:
            p.space_after = Pt(pspec["space_after"])
        if "line_spacing" in pspec:
            p.line_spacing = pspec["line_spacing"]
        for rspec in pspec.get("runs", []):
            r = p.add_run()
            r.text = rspec["text"]
            r.font.name = rspec.get("font", FONT_MAIN)
            r.font.size = Pt(rspec.get("size", 13.5))
            r.font.bold = rspec.get("bold", False)
            r.font.italic = rspec.get("italic", False)
            if "color" in rspec:
                r.font.color.rgb = rgb(rspec["color"])
    return tb


def set_alt_text(shape: Any, alt_text: str) -> None:
    if not alt_text:
        return
    cNvPr = shape._element.find(f".//{qn('p:cNvPr')}")
    if cNvPr is not None:
        cNvPr.set("descr", alt_text)


def add_picture_fit(
    slide: Any,
    img_path: Path,
    x: float,
    y: float,
    w: float,
    h: float,
    pad: float = 0.0,
    frame_fill: str | None = None,
    border_color: str | None = None,
    border_pt: float = 1.0,
    rounded_frame: bool = False,
    alt_text: str = "",
) -> tuple[Any, tuple[float, float, float, float]]:
    """Memasang gambar menjaga rasio aspek asli (fit-contain) di dalam bounding box."""
    if frame_fill or (border_color and pad > 0):
        add_rect(
            slide,
            x,
            y,
            w,
            h,
            fill=frame_fill,
            line=border_color,
            line_pt=border_pt,
            rounded=rounded_frame,
            radius=0.04,
        )

    bx, by, bw, bh = x + pad, y + pad, w - 2 * pad, h - 2 * pad
    with Image.open(img_path) as im:
        iw, ih = im.size
        needs_png_stream = img_path.suffix.lower() in {".webp"} or im.mode == "P"
        img_source: str | io.BytesIO = str(img_path)
        if needs_png_stream:
            buf = io.BytesIO()
            im.convert("RGBA").save(buf, format="PNG")
            buf.seek(0)
            img_source = buf

    img_ratio = iw / ih
    box_ratio = bw / bh
    if img_ratio > box_ratio:
        dw = bw
        dh = bw / img_ratio
    else:
        dh = bh
        dw = bh * img_ratio

    dx = bx + (bw - dw) / 2.0
    dy = by + (bh - dh) / 2.0
    pic = slide.shapes.add_picture(img_source, Inches(dx), Inches(dy), Inches(dw), Inches(dh))
    if border_color and pad == 0:
        pic.line.color.rgb = rgb(border_color)
        pic.line.width = Pt(border_pt)
    set_alt_text(pic, alt_text)
    return pic, (dx, dy, dw, dh)


def add_speaker_notes(slide: Any, text: str) -> None:
    slide.notes_slide.notes_text_frame.text = text.strip()


def add_content_header(
    slide: Any,
    kicker: str,
    title: str,
    slide_num: int,
    total_slides: int,
) -> None:
    """Header minimalis seragam ala template baru: garis oranye + kicker + judul Navy + nomor kanan atas."""
    # Garis aksen oranye horizontal kecil
    add_rect(slide, MARGIN_X, 0.56, 0.30, 0.045, fill=C["orange"])
    # Kicker kapital
    add_textbox(
        slide,
        1.08,
        0.47,
        9.60,
        0.24,
        [
            {
                "runs": [
                    {
                        "text": kicker.upper(),
                        "size": 10.5,
                        "bold": True,
                        "color": C["ink_dark"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    # Nomor slide tipis di kanan atas (sejajar kicker, menyisakan bagian bawah bersih)
    add_textbox(
        slide,
        11.20,
        0.47,
        1.467,
        0.24,
        [
            {
                "runs": [
                    {
                        "text": f"{slide_num:02d} / {total_slides:02d}",
                        "size": 10.0,
                        "bold": True,
                        "font": FONT_KPI,
                        "color": C["ink_muted"],
                    }
                ],
                "align": PP_ALIGN.RIGHT,
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    # Judul utama Navy tegas
    add_textbox(
        slide,
        MARGIN_X,
        0.78,
        CONTENT_W,
        0.48,
        [
            {
                "runs": [
                    {
                        "text": title,
                        "size": 25.0,
                        "bold": True,
                        "color": C["navy"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )


def add_icon_badge(
    slide: Any,
    x: float,
    y: float,
    size: float,
    label: str,
    fill: str,
    text_color: str = "#FFFFFF",
    font_size: float = 11.5,
    font_name: str = FONT_KPI,
) -> None:
    """Lencana ikon geometris ringkas (pengganti gambar ikon template referensi)."""
    add_rect(slide, x, y, size, size, fill=fill, rounded=True, radius=0.24)
    add_textbox(
        slide,
        x,
        y,
        size,
        size,
        [
            {
                "runs": [
                    {
                        "text": label,
                        "size": font_size,
                        "bold": True,
                        "font": font_name,
                        "color": text_color,
                    }
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )


# ==============================================================================
# SLIDE 01 — Cover Minimalis Navy (#002655)
# ==============================================================================
def build_slide_01(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["navy"])

    # Kicker oranye kiri atas (sejajar sumbu vertikal dengan deretan logo kanan atas)
    add_textbox(
        slide,
        0.75,
        0.63,
        6.95,
        0.28,
        [
            {
                "runs": [
                    {
                        "text": 'SEMINAR HASIL / SIDANG PKL KONVERSI  •  INFORMATIKA UPN "VETERAN" JAWA TIMUR',
                        "size": 10.2,
                        "bold": True,
                        "color": C["orange"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Satu pill putih elegan tipis di pojok kanan atas memuat 5 logo resmi sejajar horizontal:
    # UPN "Veteran" Jawa Timur -> Tut Wuri Handayani -> BLU Speed -> Diktisaintek Berdampak | JTV
    pill_w, pill_h = 4.62, 0.70
    pill_x = SLIDE_W - 0.75 - pill_w  # right edge 12.583, left edge 7.963 (jarak aman >1.1 in dari kicker)
    pill_y = 0.42
    add_rect(
        slide,
        pill_x,
        pill_y,
        pill_w,
        pill_h,
        fill=C["white"],
        rounded=True,
        radius=0.22,
    )

    logo_slots = [
        ("PPT-ID-01", 0.48, 0.48, "Logo resmi UPN Veteran Jawa Timur"),
        ("PPT-ID-04", 0.46, 0.48, "Logo resmi Tut Wuri Handayani"),
        ("PPT-ID-05", 0.46, 0.46, "Logo resmi BLU Speed"),
        ("PPT-ID-06", 1.48, 0.44, "Logo resmi Diktisaintek Berdampak"),
    ]
    cur_x = pill_x + 0.18
    for aid, sw, sh, alt in logo_slots:
        ly = pill_y + (pill_h - sh) / 2.0
        add_picture_fit(slide, asset_path(aid), cur_x, ly, sw, sh, alt_text=alt)
        cur_x += sw + 0.15

    # Garis pemisah tipis antara logo akademik/kementerian dan logo mitra industri JTV
    add_rect(slide, cur_x + 0.01, pill_y + 0.15, 0.015, pill_h - 0.30, fill=C["img_border"])
    cur_x += 0.17

    jtv_w, jtv_h = 0.56, 0.48
    add_picture_fit(
        slide,
        asset_path("PPT-ID-02"),
        cur_x,
        pill_y + (pill_h - jtv_h) / 2.0,
        jtv_w,
        jtv_h,
        alt_text="Logo resmi PT Jawa Pos Media Televisi (JTV)",
    )

    # Garis aksen oranye kecil di atas judul utama
    add_rect(slide, 0.75, 1.78, 0.65, 0.06, fill=C["orange"])

    # Judul utama putih tegas (1 TextBox bersih, 3 baris lega)
    add_textbox(
        slide,
        0.75,
        2.00,
        11.65,
        2.05,
        [
            {
                "runs": [
                    {
                        "text": "Rekayasa Modul Data Center Operations\nTerintegrasi Berbasis Modular Architecture\ndan RESTful API pada Sistem ERP MSDC",
                        "size": 30.5,
                        "bold": True,
                        "color": C["white"],
                    }
                ],
                "line_spacing": 1.16,
            }
        ],
        valign=MSO_ANCHOR.TOP,
        margin=(0, 0, 0, 0),
    )

    # Subjudul institusi mitra (bersih tanpa No. PKS)
    add_textbox(
        slide,
        0.75,
        4.26,
        11.80,
        0.42,
        [
            {
                "runs": [
                    {
                        "text": "Pada PT Jawa Pos Media Televisi (JTV) Surabaya",
                        "size": 15.5,
                        "color": C["ink_light_sub"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Garis pemisah horizontal halus (#1E3A8A) ala Slide 1 template baru
    add_rect(slide, 0.75, 5.96, 11.833, 0.015, fill=C["navy_line"])

    # Identitas penyaji kiri bawah
    add_textbox(
        slide,
        0.75,
        6.18,
        6.80,
        0.78,
        [
            {
                "runs": [
                    {
                        "text": "Muhammad Akmal Firmansyah (NPM: 24081010291)",
                        "size": 16.0,
                        "bold": True,
                        "color": C["white"],
                    }
                ],
                "space_after": 4,
            },
            {
                "runs": [
                    {
                        "text": "Fullstack Developer  •  Unit IT Direktorat Teknik JTV",
                        "size": 11.8,
                        "color": C["ink_light_dim"],
                    }
                ]
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Pembimbing kanan bawah (rata kanan rapi)
    add_textbox(
        slide,
        7.65,
        6.20,
        4.933,
        0.74,
        [
            {
                "runs": [
                    {
                        "text": "Dosen Pembimbing: ",
                        "size": 11.2,
                        "bold": True,
                        "color": C["ink_light_soft"],
                    },
                    {
                        "text": "Ardhon Rakhmadi, S.Tr.T., M.Kom.",
                        "size": 11.2,
                        "color": C["ink_light_sub"],
                    },
                ],
                "align": PP_ALIGN.RIGHT,
                "space_after": 5,
            },
            {
                "runs": [
                    {
                        "text": "Pembimbing Lapangan: ",
                        "size": 11.2,
                        "bold": True,
                        "color": C["ink_light_soft"],
                    },
                    {
                        "text": "M. Triman Prasodjo, S.T.",
                        "size": 11.2,
                        "color": C["ink_light_sub"],
                    },
                ],
                "align": PP_ALIGN.RIGHT,
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    add_speaker_notes(
        slide,
        "Selamat pagi/siang Bapak/Ibu dosen penguji dan pembimbing. Saya Muhammad Akmal Firmansyah, "
        "NPM 24081010291. Hari ini saya mempresentasikan hasil Praktik Kerja Lapangan Konversi selama "
        "20 minggu sebagai Fullstack Developer di Unit IT PT Jawa Pos Media Televisi (JTV) Surabaya "
        "dengan judul Rekayasa Modul Data Center Operations Terintegrasi Berbasis Modular "
        "Architecture dan RESTful API pada Sistem ERP MSDC.",
    )


# ==============================================================================
# SLIDE 02 — Grid 2x2: Profil PT JTV & Alasan Proyek MSDC ERP Dibangun
# ==============================================================================
def build_slide_02(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Profil Mitra & Latar Proyek",
        "Profil PT JTV & Alasan Proyek MSDC ERP Dibangun",
        2,
        total_slides,
    )

    body_sz = 10.8
    cards = [
        {
            "x": 0.667,
            "y": 1.80,
            "fill": C["slate50"],
            "border": C["border"],
            "top_accent": None,
            "badge": "VISI",
            "badge_fill": C["navy"],
            "bullet_color": C["navy"],
            "title": "Visi PT JTV",
            "title_color": C["navy"],
            "paragraphs": [
                {
                    "runs": [
                        {"text": "Pelopor ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "televisi swasta regional", "size": body_sz, "bold": True, "color": C["ink_dark"]},
                        {"text": " pertama di Indonesia (Jawa Pos Group, sejak 2001).", "size": body_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.22,
                    "space_after": 10,
                },
                {
                    "runs": [
                        {"text": "Bertransformasi menjadi media sekaligus ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "penyedia infrastruktur TI", "size": body_sz, "bold": True, "color": C["ink_dark"]},
                        {"text": " yang inovatif dan berdaya saing.", "size": body_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.22,
                },
            ],
        },
        {
            "x": 6.854,
            "y": 1.80,
            "fill": C["slate50"],
            "border": C["border"],
            "top_accent": None,
            "badge": "MISI",
            "badge_fill": C["navy"],
            "bullet_color": C["navy"],
            "title": "Misi Mitra",
            "title_color": C["navy"],
            "paragraphs": [
                {
                    "runs": [
                        {"text": "Menyajikan siaran dan konten digital yang dekat dengan ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "kearifan lokal Jawa Timur", "size": body_sz, "bold": True, "color": C["ink_dark"]},
                        {"text": ".", "size": body_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.22,
                    "space_after": 10,
                },
                {
                    "runs": [
                        {"text": "Menghadirkan layanan ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "pusat data komersial", "size": body_sz, "bold": True, "color": C["ink_dark"]},
                        {"text": " yang andal, aman, dan dikelola secara transparan.", "size": body_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.22,
                },
            ],
        },
        {
            "x": 0.667,
            "y": 4.24,
            "fill": C["warm_tint"],
            "border": "#FED7AA",
            "top_accent": C["orange"],
            "badge": "MSDC",
            "badge_fill": C["orange"],
            "bullet_color": C["orange"],
            "title": "Mengapa Proyek Ini Diberikan?",
            "title_color": C["warm_ink"],
            "paragraphs": [
                {
                    "runs": [
                        {"text": "Merespons ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "transformasi digital", "size": body_sz, "bold": True, "color": C["warm_ink"]},
                        {"text": ", JTV merintis unit bisnis baru (", "size": body_sz, "color": C["ink_body"]},
                        {"text": "startup", "size": body_sz, "italic": True, "color": C["ink_body"]},
                        {"text": " internal) berupa ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "sewa ruang server (", "size": body_sz, "bold": True, "color": C["warm_ink"]},
                        {"text": "Micro Scale Data Center", "size": body_sz, "bold": True, "italic": True, "color": C["warm_ink"]},
                        {"text": ")", "size": body_sz, "bold": True, "color": C["warm_ink"]},
                        {"text": " di Graha Pena.", "size": body_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.22,
                    "space_after": 10,
                },
                {
                    "runs": [
                        {"text": "Karena lini usaha masih baru dan ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "belum ada sistem terpadu", "size": body_sz, "bold": True, "color": C["warm_ink"]},
                        {"text": ", JTV menugaskan pembangunan ", "size": body_sz, "color": C["ink_body"]},
                        {"text": "MSDC ERP dari nol", "size": body_sz, "bold": True, "color": C["warm_ink"]},
                        {"text": ".", "size": body_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.20,
                },
            ],
        },
        {
            "x": 6.854,
            "y": 4.24,
            "fill": C["soft_blue"],
            "border": "#CBD5E1",
            "top_accent": None,
            "badge": "TIM 3",
            "badge_fill": C["navy"],
            "bullet_color": C["navy"],
            "title": "Peran Saya di Proyek",
            "title_color": C["navy"],
            "paragraphs": [
                {
                    "runs": [
                        {"text": "Ditempatkan di ", "size": body_sz, "color": C["ink_dark"]},
                        {"text": "Unit IT Direktorat Teknik", "size": body_sz, "bold": True, "color": C["navy"]},
                        {"text": " (hibrida Senin–Jumat) sebagai ", "size": body_sz, "color": C["ink_dark"]},
                        {"text": "Fullstack Developer", "size": body_sz, "bold": True, "italic": True, "color": C["navy"]},
                        {"text": " ", "size": body_sz, "bold": True, "color": C["navy"]},
                        {"text": "Tim 3", "size": body_sz, "bold": True, "color": C["navy"]},
                        {"text": ".", "size": body_sz, "color": C["ink_dark"]},
                    ],
                    "line_spacing": 1.22,
                    "space_after": 10,
                },
                {
                    "runs": [
                        {"text": "Fokus membangun ", "size": body_sz, "color": C["ink_dark"]},
                        {"text": "standar tampilan lintas modul", "size": body_sz, "bold": True, "color": C["navy"]},
                        {"text": " dan ", "size": body_sz, "color": C["ink_dark"]},
                        {"text": "modul inti operasional ruang server", "size": body_sz, "bold": True, "color": C["navy"]},
                        {"text": " (", "size": body_sz, "color": C["ink_dark"]},
                        {"text": "Data Center Operations", "size": body_sz, "italic": True, "color": C["ink_dark"]},
                        {"text": ") yang terhubung dengan tim lain.", "size": body_sz, "color": C["ink_dark"]},
                    ],
                    "line_spacing": 1.20,
                },
            ],
        },
    ]

    from pptx.oxml.xmlchemy import OxmlElement

    cw, ch = 5.812, 2.22
    for c in cards:
        add_rect(
            slide,
            c["x"],
            c["y"],
            cw,
            ch,
            fill=c["fill"],
            line=c["border"],
            line_pt=0.8,
            rounded=True,
            radius=0.09,
        )
        if c["top_accent"]:
            add_rect(slide, c["x"] + 0.24, c["y"] + 0.01, cw - 0.48, 0.055, fill=c["top_accent"])

        add_icon_badge(
            slide, c["x"] + 0.28, c["y"] + 0.24, 0.42, c["badge"], c["badge_fill"], font_size=8.8
        )
        add_textbox(
            slide,
            c["x"] + 0.82,
            c["y"] + 0.24,
            cw - 1.08,
            0.42,
            [
                {
                    "runs": [
                        {
                            "text": c["title"],
                            "size": 15.0,
                            "bold": True,
                            "color": c["title_color"],
                        }
                    ]
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        tb = add_textbox(
            slide,
            c["x"] + 0.26,
            c["y"] + 0.78,
            cw - 0.50,
            1.34,
            c["paragraphs"],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )
        bullet_hex = c["bullet_color"].lstrip("#")
        for p in tb.text_frame.paragraphs:
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(int(Inches(0.18))))
            pPr.set("indent", str(-int(Inches(0.18))))
            buClr = OxmlElement("a:buClr")
            srgb = OxmlElement("a:srgbClr")
            srgb.set("val", bullet_hex)
            buClr.append(srgb)
            pPr.append(buClr)
            buChar = OxmlElement("a:buChar")
            buChar.set("char", "•")
            pPr.append(buChar)

    add_speaker_notes(
        slide,
        "Sebelum masuk ke teknis sistem, saya ingin menjelaskan singkat profil mitra dan alasan "
        "proyek ini ada. PT Jawa Pos Media Televisi atau JTV adalah televisi swasta regional "
        "pertama di Indonesia di bawah Jawa Pos Group yang berdiri sejak 2001. Seiring perkembangan "
        "teknologi digital, JTV tidak hanya berhenti di penyiaran televisi—mereka merintis lini "
        "bisnis baru, semacam startup internal di Graha Pena Surabaya, yaitu layanan penyewaan "
        "ruang server atau Micro Scale Data Center (MSDC). Nah, karena bisnis pusat data ini masih "
        "baru dirintis, JTV belum punya aplikasi terpadu untuk mengelolanya. Dari situlah proyek ini "
        "diberikan kepada kami untuk membangun ekosistem MSDC ERP dari nol. Di Unit IT Direktorat "
        "Teknik JTV, saya tergabung di Tim 3 sebagai Fullstack Developer. Fokus utama saya ada dua: "
        "membuat standar tampilan agar aplikasi lintas tim seragam, dan membangun penuh modul inti "
        "operasional ruang server dari sisi frontend hingga backend. Lalu, kendala apa saja di "
        "lapangan yang harus diselesaikan sistem baru ini? Mari kita lihat di slide berikutnya.",
    )


# ==============================================================================
# SLIDE 03 — Grid 3-Atas + 2-Bawah Terpusat: 5 Kendala Awal -> Solusi
# ==============================================================================
def build_slide_03(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])

    # Header minimalis konsisten (judul aksi tegas 1 baris + subjudul tenang 1 baris)
    add_rect(slide, MARGIN_X, 0.52, 0.30, 0.045, fill=C["orange"])
    add_textbox(
        slide,
        1.08,
        0.43,
        9.60,
        0.24,
        [
            {
                "runs": [
                    {
                        "text": "LATAR BELAKANG MASALAH",
                        "size": 10.5,
                        "bold": True,
                        "color": C["ink_dark"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        11.20,
        0.43,
        1.467,
        0.24,
        [
            {
                "runs": [
                    {
                        "text": f"03 / {total_slides:02d}",
                        "size": 10.0,
                        "bold": True,
                        "font": FONT_KPI,
                        "color": C["ink_muted"],
                    }
                ],
                "align": PP_ALIGN.RIGHT,
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        MARGIN_X,
        0.72,
        CONTENT_W,
        0.44,
        [
            {
                "runs": [
                    {
                        "text": "5 Kendala Operasional Awal yang Mendorong Pembangunan MSDC ERP",
                        "size": 22.5,
                        "bold": True,
                        "color": C["navy"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        MARGIN_X,
        1.18,
        CONTENT_W,
        0.28,
        [
            {
                "runs": [
                    {
                        "text": "Menjawab kebutuhan sistem terintegrasi dari awal agar operasional ruang server lebih akurat, efisien, dan aman.",
                        "size": 12.0,
                        "color": C["ink_muted"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Baris Atas (3 kartu sama lebar) + Baris Bawah (2 kartu terpusat simetris)
    top_w, top_gap, card_h = 3.82, 0.27, 2.62
    top_y = 1.64
    bot_w, bot_gap = 4.95, 0.36
    bot_start_x = MARGIN_X + (CONTENT_W - (2 * bot_w + bot_gap)) / 2.0
    bot_y = 4.48

    cards = [
        {
            "x": MARGIN_X,
            "y": top_y,
            "w": top_w,
            "num": "01",
            "title": "Risiko Bentrok Ruang Rak 42U",
            "problem": "Slot rak masih dicatat terpisah sehingga rawan dipesan ganda atau terhapus saat kontrak masih aktif.",
            "solution": "Peta visual rak 42U dengan penguncian alokasi otomatis dan pengaman penghapusan aset.",
        },
        {
            "x": MARGIN_X + (top_w + top_gap),
            "y": top_y,
            "w": top_w,
            "num": "02",
            "title": "Pelacakan Kabel & Alamat IP Lambat",
            "problem": "Catatan perangkat, kabel jaringan, OTB, dan alamat IP tersebar sehingga menyulitkan pelacakan saat gangguan.",
            "solution": "Katalog konektivitas dan manajemen IP (IPAM) terpusat dengan validasi otomatis.",
        },
        {
            "x": MARGIN_X + 2 * (top_w + top_gap),
            "y": top_y,
            "w": top_w,
            "num": "03",
            "title": "Pantauan Suhu & CCTV Terpisah",
            "problem": "Pengecekan suhu ruangan masih manual dan tayangan CCTV berdiri sendiri di luar layar operator NOC.",
            "solution": "Dasbor pemantauan suhu otomatis (batas aman atas–bawah) terintegrasi siaran CCTV langsung.",
        },
        {
            "x": bot_start_x,
            "y": bot_y,
            "w": bot_w,
            "num": "04",
            "title": "Selisih Tagihan & Berkas Manual",
            "problem": "Durasi bantuan teknisi (Remote Hands) kerap luput tercatat untuk tagihan, sedangkan berita acara kertas rawan tercecer.",
            "solution": "Tiket layanan, perintah kerja terhubung kontrak, rekap tagihan otomatis, dan surat digital ber-QR.",
        },
        {
            "x": bot_start_x + bot_w + bot_gap,
            "y": bot_y,
            "w": bot_w,
            "num": "05",
            "title": "Akses Tamu Rentan & Tampilan Tak Seragam",
            "problem": "Buku tamu atau QR statis mudah digandakan, sementara modul ERP lintas tim belum punya standar tampilan bersama.",
            "solution": "Izin kunjungan QR sekali pakai (anti-replay), pemindai pos jaga, serta Design System bersama.",
        },
    ]

    for c in cards:
        cx, cy, cw = c["x"], c["y"], c["w"]
        add_rect(
            slide,
            cx,
            cy,
            cw,
            card_h,
            fill=C["white"],
            line=C["border"],
            line_pt=0.85,
            rounded=True,
            radius=0.08,
        )
        add_icon_badge(slide, cx + 0.20, cy + 0.18, 0.34, c["num"], C["orange"], font_size=10.5)
        add_textbox(
            slide,
            cx + 0.62,
            cy + 0.14,
            cw - 0.78,
            0.44,
            [
                {
                    "runs": [
                        {
                            "text": c["title"],
                            "size": 13.0,
                            "bold": True,
                            "color": C["navy"],
                        }
                    ],
                    "line_spacing": 1.10,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

        # Baris Kendala
        add_textbox(
            slide,
            cx + 0.20,
            cy + 0.64,
            cw - 0.40,
            0.84,
            [
                {
                    "runs": [
                        {
                            "text": "Kendala: ",
                            "size": 11.2,
                            "bold": True,
                            "color": C["ink_dark"],
                        },
                        {
                            "text": c["problem"],
                            "size": 11.2,
                            "color": C["ink_body"],
                        },
                    ],
                    "line_spacing": 1.16,
                }
            ],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

        # Pemisah tipis + strip solusi lembut #F0F4F8
        add_rect(slide, cx + 0.20, cy + 1.52, cw - 0.40, 0.015, fill=C["border"])
        add_rect(
            slide,
            cx + 0.18,
            cy + 1.60,
            cw - 0.36,
            0.88,
            fill=C["soft_blue"],
            rounded=True,
            radius=0.14,
        )
        add_textbox(
            slide,
            cx + 0.30,
            cy + 1.64,
            cw - 0.60,
            0.80,
            [
                {
                    "runs": [
                        {
                            "text": "→ Solusi: ",
                            "size": 11.2,
                            "bold": True,
                            "color": C["orange"],
                        },
                        {
                            "text": c["solution"],
                            "size": 11.2,
                            "bold": True,
                            "color": C["navy"],
                        },
                    ],
                    "line_spacing": 1.16,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Setelah melihat rencana JTV merintis layanan Micro Scale Data Center, pertanyaan utamanya adalah: "
        "kendala apa yang terjadi di lapangan sehingga sistem ini perlu dibangun dari awal? Dari observasi "
        "ruang server, ada lima masalah utama. Pertama, pencatatan slot rak 42U masih terpisah sehingga "
        "berisiko terjadi pemesanan ganda atau data terhapus padahal kontrak pelanggan masih berjalan. "
        "Kedua, data perangkat, kabel, dan alamat IP tersebar di berkas berbeda sehingga teknisi lambat "
        "melacak jalur saat ada gangguan. Ketiga, pemantauan suhu ruangan dan kamera CCTV masih terpisah "
        "dari ruang kendali NOC, sehingga perubahan suhu ekstrem rawan terlambat terdeteksi. Keempat, jam "
        "kerja bantuan teknisi atau Remote Hands sering luput tercatat yang memicu selisih tagihan bulanan, "
        "sementara berita acara kertas mudah tercecer. Kelima, buku tamu dan kode QR statis rawan digandakan, "
        "ditambah lagi karena ERP ini dikerjakan beberapa tim, tanpa Design System bersama tampilannya tidak "
        "akan seragam. Kelima kendala inilah yang mendasari pembangunan MSDC ERP dari awal agar operasional "
        "ruang server lebih efisien, akurat, dan siap diaudit.",
    )


# ==============================================================================
# SLIDE 04 — 2 Kolom + Strip Metodologi: Peran, Tech Stack & Keselarasan MK
# ==============================================================================
def build_slide_04(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Peran, Tech Stack & Konversi MK",
        "Peran, Tech Stack, Metodologi & Keselarasan MK Konversi",
        4,
        total_slides,
    )

    # --- KOLOM KIRI: Posisi + Kartu Tech Stack (x=0.667, w=5.76, y=1.38..6.18) ---
    lx, lw = MARGIN_X, 5.76

    # Banner Posisi (Navy)
    add_rect(slide, lx, 1.38, lw, 0.78, fill=C["navy"], rounded=True, radius=0.14)
    add_textbox(
        slide,
        lx + 0.22,
        1.44,
        lw - 0.44,
        0.66,
        [
            {
                "runs": [
                    {
                        "text": "POSISI & PERAN",
                        "size": 9.5,
                        "bold": True,
                        "color": C["orange"],
                    }
                ],
                "space_after": 2,
            },
            {
                "runs": [
                    {
                        "text": "Fullstack Developer — Modul Data Center Operations (Tim 3)",
                        "size": 13.0,
                        "bold": True,
                        "color": C["white"],
                    }
                ],
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Kartu Tech Stack
    add_rect(
        slide,
        lx,
        2.28,
        lw,
        3.90,
        fill=C["slate50"],
        line=C["border"],
        line_pt=0.85,
        rounded=True,
        radius=0.08,
    )
    add_textbox(
        slide,
        lx + 0.22,
        2.40,
        lw - 0.44,
        0.28,
        [
            {
                "runs": [
                    {
                        "text": "TECH STACK PENGEMBANGAN MODUL",
                        "size": 10.5,
                        "bold": True,
                        "color": C["navy"],
                    }
                ]
            }
        ],
        margin=(0, 0, 0, 0),
    )

    stacks = [
        ("UI/UX Design", C["orange"], "Figma (Design System, 2-Tier Sidebar, prototipe 5 klaster)"),
        ("Frontend Web", C["cyan"], "React 18, TypeScript 5.6, Vite, Tailwind CSS, TanStack Query, Axios"),
        ("Backend & API", C["navy"], "Laravel 12 Modular (PHP 8.4), RESTful JSON, OAuth2 Passport, RBAC"),
        ("Data & Media", C["navy_card"], "MySQL 8 (12 tabel dc_*), MediaMTX + HLS (hls.js), ffprobe"),
        ("QA & Kolaborasi", C["ink_muted"], "PHPUnit (11 suite), Postman, Git Branch/PR, UAT Staging"),
    ]
    for idx, (label, badge_bg, desc) in enumerate(stacks):
        ry = 2.76 + idx * 0.66
        add_rect(slide, lx + 0.22, ry + 0.06, 1.46, 0.38, fill=badge_bg, rounded=True, radius=0.22)
        add_textbox(
            slide,
            lx + 0.22,
            ry + 0.06,
            1.46,
            0.38,
            [
                {
                    "runs": [
                        {
                            "text": label,
                            "size": 10.0,
                            "bold": True,
                            "color": C["white"],
                        }
                    ],
                    "align": PP_ALIGN.CENTER,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            lx + 1.80,
            ry,
            lw - 2.00,
            0.52,
            [
                {
                    "runs": [
                        {
                            "text": desc,
                            "size": 11.0,
                            "color": C["ink_body"],
                        }
                    ],
                    "line_spacing": 1.15,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        if idx < len(stacks) - 1:
            add_rect(slide, lx + 0.22, ry + 0.59, lw - 0.44, 0.012, fill=C["border"])

    # --- KOLOM KANAN: Keselarasan 3 MK Teknis Inti Konversi MG220 (x=6.707, w=5.96) ---
    rx, rw = lx + lw + 0.28, CONTENT_W - lw - 0.28
    add_textbox(
        slide,
        rx,
        1.41,
        3.90,
        0.30,
        [
            {
                "runs": [
                    {
                        "text": "KESELARASAN MATA KULIAH KONVERSI",
                        "size": 10.5,
                        "bold": True,
                        "color": C["navy"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    add_rect(
        slide,
        rx + rw - 1.88,
        1.39,
        1.88,
        0.32,
        fill=C["warm_tint"],
        line=C["orange"],
        line_pt=0.85,
        rounded=True,
        radius=0.35,
    )
    add_textbox(
        slide,
        rx + rw - 1.88,
        1.39,
        1.88,
        0.32,
        [
            {
                "runs": [
                    {
                        "text": "Paket MG220 • 20 SKS",
                        "size": 9.5,
                        "bold": True,
                        "color": C["warm_ink"],
                    }
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    courses = [
        (
            "IF261206",
            "Analisis Kebutuhan",
            C["orange"],
            "Observasi ruang server, spesifikasi FR/NFR (ASHRAE, TIA-942, ISO 27001), DFD Konteks, & alur pengguna.",
        ),
        (
            "IF261208",
            "Pemrograman Framework",
            C["navy"],
            "Laravel 12 modular (Controller–Service, Multi-Tenancy) & Component-Driven UI React 18 + uji PHPUnit.",
        ),
        (
            "IF261217",
            "Pemrograman API",
            C["cyan"],
            "Kontrak RESTful API /api/v1/, keamanan OAuth2/RBAC/API-Key, integrasi 4 modul mitra, & uji Postman.",
        ),
    ]
    # 3 kartu diselaraskan presisi dari y=1.82 hingga y=6.18 (sejajar bawah Kartu Tech Stack kiri)
    # 3 * 1.34 + 2 * 0.17 = 4.36 in -> 1.82 + 4.36 = 6.18 in
    for idx, (code, title, accent, body) in enumerate(courses):
        cy = 1.82 + idx * 1.51
        ch = 1.34
        add_rect(
            slide,
            rx,
            cy,
            rw,
            ch,
            fill=C["slate50"],
            line=C["border"],
            line_pt=0.85,
            rounded=True,
            radius=0.09,
        )
        # Aksen strip kiri
        add_rect(slide, rx, cy + 0.18, 0.07, ch - 0.36, fill=accent, rounded=True, radius=0.45)
        add_textbox(
            slide,
            rx + 0.22,
            cy + 0.20,
            rw - 0.38,
            0.32,
            [
                {
                    "runs": [
                        {
                            "text": f"{title}  ",
                            "size": 12.8,
                            "bold": True,
                            "color": C["navy"],
                        },
                        {
                            "text": f"({code})",
                            "size": 10.2,
                            "bold": True,
                            "color": accent,
                            "font": FONT_MONO,
                        },
                    ]
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            rx + 0.22,
            cy + 0.56,
            rw - 0.38,
            0.62,
            [
                {
                    "runs": [
                        {
                            "text": body,
                            "size": 11.2,
                            "color": C["ink_body"],
                        }
                    ],
                    "line_spacing": 1.24,
                }
            ],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

    # --- STRIP BAWAH FULL-WIDTH: Alur Metodologi Kerja (5 Tahap) ---
    my, mh = 6.32, 0.74
    add_rect(
        slide,
        MARGIN_X,
        my,
        CONTENT_W,
        mh,
        fill=C["soft_blue"],
        line=C["img_border"],
        line_pt=0.85,
        rounded=True,
        radius=0.16,
    )
    add_textbox(
        slide,
        MARGIN_X + 0.20,
        my,
        1.32,
        mh,
        [
            {
                "runs": [
                    {
                        "text": "METODOLOGI:",
                        "size": 10.5,
                        "bold": True,
                        "color": C["navy"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    steps = [
        ("1. Analisis Kebutuhan", C["navy"], C["white"], None),
        ("2. Perancangan UI/UX", C["white"], C["navy"], C["img_border"]),
        ("3. Implementasi Fullstack", C["white"], C["navy"], C["img_border"]),
        ("4. Integrasi API", C["white"], C["navy"], C["img_border"]),
        ("5. Pengujian & UAT", C["orange"], C["white"], None),
    ]
    step_w, arrow_w = 1.86, 0.24
    start_x = MARGIN_X + 1.56
    for idx, (st_text, bg, fg, bd) in enumerate(steps):
        sx = start_x + idx * (step_w + arrow_w)
        add_rect(
            slide,
            sx,
            my + 0.15,
            step_w,
            0.44,
            fill=bg,
            line=bd,
            line_pt=0.85,
            rounded=True,
            radius=0.22,
        )
        add_textbox(
            slide,
            sx + 0.04,
            my + 0.15,
            step_w - 0.08,
            0.44,
            [
                {
                    "runs": [
                        {
                            "text": st_text,
                            "size": 10.0,
                            "bold": True,
                            "color": fg,
                        }
                    ],
                    "align": PP_ALIGN.CENTER,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        if idx < len(steps) - 1:
            add_textbox(
                slide,
                sx + step_w,
                my + 0.15,
                arrow_w,
                0.44,
                [
                    {
                        "runs": [
                            {
                                "text": "→",
                                "size": 12.5,
                                "bold": True,
                                "color": C["orange"],
                            }
                        ],
                        "align": PP_ALIGN.CENTER,
                    }
                ],
                valign=MSO_ANCHOR.MIDDLE,
                margin=(0, 0, 0, 0),
            )

    add_speaker_notes(
        slide,
        "Untuk menyelesaikan kelima kendala tadi, saya bekerja sebagai Fullstack Developer Tim 3 "
        "dengan fokus pada modul Data Center Operations. Dari sisi tech stack, perancangan antarmuka "
        "memakai Figma, sisi frontend menggunakan React 18, TypeScript 5.6, Vite, Tailwind CSS, "
        "TanStack Query, dan Axios, sedangkan sisi backend memakai Laravel 12 modular di atas PHP 8.4 "
        "dengan MySQL 8, OAuth2 Passport, serta MediaMTX dan hls.js untuk siaran CCTV. Untuk pengujian "
        "dan kolaborasi, saya memakai PHPUnit, Postman, dan Git. Seluruh tahapan kerja dari analisis "
        "kebutuhan, perancangan UI/UX, implementasi fullstack, integrasi API, hingga pengujian ini "
        "selaras langsung dengan mata kuliah konversi paket MG220 sebesar 20 SKS, khususnya "
        "Analisis Kebutuhan, Pemrograman Framework, dan Pemrograman API.",
    )


# ==============================================================================
# SLIDE 05 — Kiri 3 Blok Ringkas + Kanan Galeri 3 Gambar: Fondasi UI/UX Figma
# ==============================================================================
def build_slide_05(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Fondasi UI/UX Figma",
        "Design System & Navigasi Global 2-Tier Sidebar",
        5,
        total_slides,
    )

    # --- KOLOM KIRI: 3 Kartu Pilar Ringkas (x=0.667, w=4.35, y=1.44..6.98) ---
    lx, lw, lh, lgap = 0.667, 4.35, 1.72, 0.20

    # Kartu 1: Palet Warna & Identitas JTV (dengan 3 swatch warna)
    y1 = 1.44
    add_rect(slide, lx, y1, lw, lh, fill=C["slate50"], rounded=True, radius=0.09)
    add_rect(slide, lx + 0.24, y1 + 0.20, 0.32, 0.32, fill=C["navy"], rounded=True, radius=0.22)
    add_rect(slide, lx + 0.64, y1 + 0.20, 0.32, 0.32, fill=C["orange"], rounded=True, radius=0.22)
    add_rect(slide, lx + 1.04, y1 + 0.20, 0.32, 0.32, fill=C["cyan"], rounded=True, radius=0.22)
    add_textbox(
        slide,
        lx + 0.24,
        y1 + 0.60,
        lw - 0.48,
        0.28,
        [{"runs": [{"text": "Palet Warna & Identitas JTV", "size": 14.5, "bold": True, "color": C["navy"]}]}],
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        lx + 0.24,
        y1 + 0.90,
        lw - 0.48,
        0.74,
        [
            {
                "runs": [
                    {
                        "text": "Warna biru–jingga khas JTV dipadukan dengan pembeda modul ERP serta penanda status (normal, peringatan, kritis) agar kondisi cepat terbaca.",
                        "size": 11.4,
                        "color": C["ink_body"],
                    }
                ],
                "line_spacing": 1.18,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    # Kartu 2: Tipografi & Komponen Siap Pakai (ikon "Aa")
    y2 = y1 + lh + lgap
    add_rect(slide, lx, y2, lw, lh, fill=C["slate50"], rounded=True, radius=0.09)
    add_icon_badge(slide, lx + 0.24, y2 + 0.20, 0.36, "Aa", C["navy"], font_size=12.0, font_name=FONT_MAIN)
    add_textbox(
        slide,
        lx + 0.24,
        y2 + 0.60,
        lw - 0.48,
        0.28,
        [{"runs": [{"text": "Tipografi & Komponen Siap Pakai", "size": 14.5, "bold": True, "color": C["navy"]}]}],
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        lx + 0.24,
        y2 + 0.90,
        lw - 0.48,
        0.74,
        [
            {
                "runs": [
                    {
                        "text": "Huruf Inter untuk judul & angka KPI, Poppins untuk tabel & formulir, dilengkapi kartu, tabel, dan modal standar agar antarmuka antar-tim seragam.",
                        "size": 11.4,
                        "color": C["ink_body"],
                    }
                ],
                "line_spacing": 1.18,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    # Kartu 3: Navigasi 2-Tier Sidebar Berbasis Peran (ikon garis menu oranye)
    y3 = y2 + lh + lgap
    add_rect(slide, lx, y3, lw, lh, fill=C["slate50"], rounded=True, radius=0.09)
    add_icon_badge(slide, lx + 0.24, y3 + 0.20, 0.36, "≡", C["orange"], font_size=14.5, font_name=FONT_MAIN)
    add_textbox(
        slide,
        lx + 0.24,
        y3 + 0.60,
        lw - 0.48,
        0.28,
        [{"runs": [{"text": "Navigasi 2-Tier Sidebar Berbasis Peran", "size": 14.0, "bold": True, "color": C["navy"]}]}],
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        lx + 0.24,
        y3 + 0.90,
        lw - 0.48,
        0.74,
        [
            {
                "runs": [
                    {
                        "text": "Tier 1 memuat 6 modul utama ERP; Tier 2 menampilkan 18 sub-menu Data Center Ops yang otomatis tersaring sesuai hak akses (RBAC).",
                        "size": 11.4,
                        "color": C["ink_body"],
                    }
                ],
                "line_spacing": 1.18,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    # --- KOLOM KANAN: Galeri 3 Gambar Figma Rapi (x=5.24 .. 12.667, w=7.427) ---
    # Baris Atas: FIG-02 (kiri, kotak 0.97) + FIG-03 (kanan, lebar 1.80)
    gx, top_y, top_h = 5.24, 1.44, 2.48
    w_fig2 = 2.62
    w_fig3 = 4.60
    add_picture_fit(
        slide,
        asset_path("PPT-FIG-02"),
        gx,
        top_y,
        w_fig2,
        top_h,
        pad=0.04,
        frame_fill=C["white"],
        border_color=C["img_border"],
        border_pt=1.0,
        alt_text="Papan Design System Figma palet warna JTV dan tipografi",
    )
    add_textbox(
        slide,
        gx,
        top_y + top_h + 0.04,
        w_fig2,
        0.22,
        [{"runs": [{"text": "FIG-02 — Palet Warna JTV & Tipografi", "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
        margin=(0, 0, 0, 0),
    )

    gx3 = gx + w_fig2 + 0.207
    add_picture_fit(
        slide,
        asset_path("PPT-FIG-03"),
        gx3,
        top_y,
        w_fig3,
        top_h,
        pad=0.04,
        frame_fill=C["white"],
        border_color=C["img_border"],
        border_pt=1.0,
        alt_text="Pustaka Komponen Standar Pakai Ulang Design System Figma",
    )
    add_textbox(
        slide,
        gx3,
        top_y + top_h + 0.04,
        w_fig3,
        0.22,
        [{"runs": [{"text": "FIG-03 — Pustaka Komponen Antarmuka Siap Pakai", "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
        margin=(0, 0, 0, 0),
    )

    # Baris Bawah: FIG-04 (13 Varian 2-Tier Sidebar, penuh lebar kanan)
    bot_y, bot_h = 4.30, 2.66
    add_picture_fit(
        slide,
        asset_path("PPT-FIG-04"),
        gx,
        bot_y,
        7.427,
        bot_h,
        pad=0.05,
        frame_fill=C["white"],
        border_color=C["img_border"],
        border_pt=1.0,
        alt_text="Rancangan 13 Varian Status Aktif 2-Tier Sidebar Lintas 6 Modul ERP",
    )
    add_textbox(
        slide,
        gx,
        bot_y + bot_h + 0.05,
        7.427,
        0.22,
        [
            {
                "runs": [
                    {
                        "text": "FIG-04 — Rancangan 13 Varian Navigasi 2-Tier Sidebar Lintas Modul",
                        "size": 9.5,
                        "color": C["ink_muted"],
                    }
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    add_speaker_notes(
        slide,
        "Masuk ke tahap pertama yang saya kerjakan, yaitu perancangan Design System dan pola navigasi "
        "antarmuka di Figma sebelum penulisan kode dimulai. Karena MSDC ERP ini dikembangkan oleh "
        "beberapa tim secara bersamaan, kami membutuhkan satu standar desain bersama agar tampilan "
        "seluruh modul tetap seragam. Pertama, dari sisi warna, saya mengadopsi identitas biru dan "
        "jingga khas JTV, ditambah warna pembeda tiap modul serta indikator status normal, peringatan, "
        "dan kritis agar operator NOC bisa membaca kondisi ruang server secara cepat. Kedua, untuk "
        "keterbacaan data operasional yang padat, saya memasangkan font Inter untuk judul dan angka KPI "
        "dengan Poppins untuk isi tabel dan formulir, lalu menyusun pustaka komponen siap pakai seperti "
        "kartu, tabel, dan modal yang bisa langsung digunakan ulang. Ketiga, agar menu yang banyak tidak "
        "menumpuk dalam satu daftar panjang, saya merancang navigasi 2-Tier Sidebar: kolom pertama "
        "menampilkan enam modul utama ERP, sedangkan kolom kedua menampilkan delapan belas sub-menu "
        "khusus modul Data Center Operations yang otomatis menyesuaikan hak akses tiap peran pengguna.",
    )


# ==============================================================================
# SLIDE 06 — KPI Strip + Diagram Alur 3 Lapisan + Peta Aktor (Visual Sederhana)
# ==============================================================================
def build_slide_06(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])
    add_content_header(
        slide,
        "Arsitektur Sistem",
        "Alur Kerja Arsitektur Terpisah (Decoupled) Laravel 12 & React 18",
        6,
        total_slides,
    )

    # 1. Strip KPI Navy Ringkas (y=1.34, h=0.78)
    strip_y, strip_h = 1.34, 0.78
    add_rect(slide, MARGIN_X, strip_y, CONTENT_W, strip_h, fill=C["navy"], rounded=True, radius=0.16)

    kpis = [
        ("5", "Klaster DC Ops", C["orange"]),
        ("12", "Tabel Inti MySQL", C["white"]),
        ("18", "Sub-Menu Modul", C["white"]),
        ("4", "Modul Mitra Terhubung", C["orange"]),
    ]
    col_w = CONTENT_W / 4.0
    for idx, (val, lbl, clr) in enumerate(kpis):
        kx = MARGIN_X + idx * col_w
        add_textbox(
            slide,
            kx,
            strip_y + 0.04,
            col_w,
            0.44,
            [
                {
                    "runs": [
                        {
                            "text": val,
                            "size": 26.0,
                            "bold": True,
                            "font": FONT_KPI,
                            "color": clr,
                        }
                    ],
                    "align": PP_ALIGN.CENTER,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            kx,
            strip_y + 0.48,
            col_w,
            0.24,
            [
                {
                    "runs": [
                        {
                            "text": lbl,
                            "size": 10.5,
                            "color": C["ink_light_soft"],
                        }
                    ],
                    "align": PP_ALIGN.CENTER,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

    # 2. Diagram Alur Visual 3 Lapisan Kiri -> Kanan (y=2.34..5.28, h=2.94)
    ly, lh = 2.34, 2.94
    cw, conn_w = 3.42, 0.87
    layers = [
        {
            "num": "1",
            "accent": C["orange"],
            "title": "Tampilan Web (Frontend)",
            "tech": "React 18 • TypeScript • Vite",
            "points": [
                "Antarmuka interaktif: peta rak 42U, CCTV, & scanner QR.",
                "Otomatis kirim token login & identitas organisasi.",
                "Caching data lokal agar halaman responsif & cepat.",
            ],
        },
        {
            "num": "2",
            "accent": C["navy"],
            "title": "Server & Logika (Backend)",
            "tech": "Laravel 12 Modular • PHP 8.4",
            "points": [
                "Kode terisolasi rapi dalam modul Data Center Ops.",
                "Pisah pengatur rute (Controller) & aturan bisnis (Service).",
                "Verifikasi login OAuth2, hak akses RBAC, & validasi input.",
            ],
        },
        {
            "num": "3",
            "accent": C["cyan"],
            "title": "Basis Data & Layanan Luar",
            "tech": "MySQL 8 • MediaMTX • IoT",
            "points": [
                "12 tabel inti terpisah per organisasi (multi-tenant).",
                "Penguncian transaksi cegah bentrok slot rak & QR.",
                "Terhubung sensor suhu, kamera CCTV, & 4 modul ERP.",
            ],
        },
    ]

    connectors = [
        ("REST API", "JSON / HTTPS", C["orange"]),
        ("Transaksi", "Kunci Aman", C["navy"]),
    ]

    for idx, lay in enumerate(layers):
        lx = MARGIN_X + idx * (cw + conn_w)
        add_rect(
            slide,
            lx,
            ly,
            cw,
            lh,
            fill=C["white"],
            line=C["border"],
            line_pt=0.90,
            rounded=True,
            radius=0.08,
        )
        # Garis aksen atas kartu
        add_rect(slide, lx + 0.18, ly, cw - 0.36, 0.06, fill=lay["accent"])

        # Nomor + Judul Lapisan
        add_icon_badge(slide, lx + 0.20, ly + 0.20, 0.34, lay["num"], lay["accent"], font_size=11.0)
        add_textbox(
            slide,
            lx + 0.62,
            ly + 0.17,
            cw - 0.78,
            0.38,
            [
                {
                    "runs": [
                        {
                            "text": lay["title"],
                            "size": 13.2,
                            "bold": True,
                            "color": C["navy"],
                        }
                    ]
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        # Tag teknologi
        add_rect(slide, lx + 0.20, ly + 0.64, cw - 0.40, 0.30, fill=C["soft_blue"], rounded=True, radius=0.22)
        add_textbox(
            slide,
            lx + 0.26,
            ly + 0.64,
            cw - 0.52,
            0.30,
            [
                {
                    "runs": [
                        {
                            "text": lay["tech"],
                            "size": 9.8,
                            "bold": True,
                            "font": FONT_MONO,
                            "color": lay["accent"],
                        }
                    ],
                    "align": PP_ALIGN.CENTER,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

        # 3 Poin ringkas
        paragraphs = []
        for pt_text in lay["points"]:
            paragraphs.append(
                {
                    "runs": [
                        {"text": "• ", "size": 11.2, "bold": True, "color": lay["accent"]},
                        {"text": pt_text, "size": 11.0, "color": C["ink_body"]},
                    ],
                    "space_after": 6,
                    "line_spacing": 1.15,
                }
            )
        add_textbox(
            slide,
            lx + 0.20,
            ly + 1.06,
            cw - 0.40,
            lh - 1.18,
            paragraphs,
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

        # Konektor antar-lapisan
        if idx < len(connectors):
            c_title, c_sub, c_clr = connectors[idx]
            cx = lx + cw + 0.05
            cw_in = conn_w - 0.10
            cy_mid = ly + lh / 2.0
            add_rect(slide, cx, cy_mid - 0.54, cw_in, 0.32, fill=c_clr, rounded=True, radius=0.30)
            add_textbox(
                slide,
                cx,
                cy_mid - 0.54,
                cw_in,
                0.32,
                [
                    {
                        "runs": [
                            {
                                "text": c_title,
                                "size": 9.0,
                                "bold": True,
                                "color": C["white"],
                            }
                        ],
                        "align": PP_ALIGN.CENTER,
                    }
                ],
                valign=MSO_ANCHOR.MIDDLE,
                margin=(0, 0, 0, 0),
            )
            add_textbox(
                slide,
                cx,
                cy_mid - 0.22,
                cw_in,
                0.42,
                [
                    {
                        "runs": [
                            {
                                "text": "⇄",
                                "size": 24.0,
                                "bold": True,
                                "color": c_clr,
                            }
                        ],
                        "align": PP_ALIGN.CENTER,
                    }
                ],
                valign=MSO_ANCHOR.MIDDLE,
                margin=(0, 0, 0, 0),
            )
            add_textbox(
                slide,
                cx,
                cy_mid + 0.20,
                cw_in,
                0.32,
                [
                    {
                        "runs": [
                            {
                                "text": c_sub,
                                "size": 8.6,
                                "bold": True,
                                "color": C["ink_muted"],
                            }
                        ],
                        "align": PP_ALIGN.CENTER,
                    }
                ],
                valign=MSO_ANCHOR.MIDDLE,
                margin=(0, 0, 0, 0),
            )

    # 3. Strip Bawah: Peta Pengguna Internal & Koneksi Eksternal (y=5.48..6.98, h=1.50)
    by, bh = 5.48, 1.50
    bw, bgap = 5.86, 0.28
    groups = [
        (
            MARGIN_X,
            "PENGGUNA INTERNAL (AKSES BERBASIS PERAN)",
            C["navy"],
            [
                ("Petugas Satpam", "Scan QR Tamu"),
                ("Teknisi NOC", "Rak, Suhu, CCTV"),
                ("Manajer", "Persetujuan & Audit"),
            ],
        ),
        (
            MARGIN_X + bw + bgap,
            "KONEKSI & SUBSISTEM EKSTERNAL",
            C["orange"],
            [
                ("Pengunjung", "Daftar Mandiri"),
                ("4 Modul ERP", "CRM, Finance, HR"),
                ("IoT & CCTV", "Sensor & MediaMTX"),
            ],
        ),
    ]
    for gx, gtitle, gclr, pills in groups:
        add_rect(
            slide,
            gx,
            by,
            bw,
            bh,
            fill=C["white"],
            line=C["border"],
            line_pt=0.85,
            rounded=True,
            radius=0.09,
        )
        add_textbox(
            slide,
            gx + 0.22,
            by + 0.14,
            bw - 0.44,
            0.26,
            [
                {
                    "runs": [
                        {
                            "text": gtitle,
                            "size": 9.8,
                            "bold": True,
                            "color": gclr,
                        }
                    ]
                }
            ],
            margin=(0, 0, 0, 0),
        )
        pw = (bw - 0.44 - 0.24) / 3.0
        for p_idx, (ptitle, psub) in enumerate(pills):
            px = gx + 0.22 + p_idx * (pw + 0.12)
            add_rect(
                slide,
                px,
                by + 0.48,
                pw,
                0.86,
                fill=C["soft_blue"],
                line=C["border"],
                line_pt=0.65,
                rounded=True,
                radius=0.14,
            )
            add_textbox(
                slide,
                px + 0.08,
                by + 0.54,
                pw - 0.16,
                0.74,
                [
                    {
                        "runs": [
                            {
                                "text": ptitle,
                                "size": 11.2,
                                "bold": True,
                                "color": C["navy"],
                            }
                        ],
                        "align": PP_ALIGN.CENTER,
                        "space_after": 3,
                    },
                    {
                        "runs": [
                            {
                                "text": psub,
                                "size": 9.8,
                                "color": C["ink_muted"],
                            }
                        ],
                        "align": PP_ALIGN.CENTER,
                    },
                ],
                valign=MSO_ANCHOR.MIDDLE,
                margin=(0, 0, 0, 0),
            )

    add_speaker_notes(
        slide,
        "Setelah desain antarmuka selesai, kita masuk ke cara kerja arsitektur sistemnya. Saya membangun "
        "modul Data Center Operations dengan pola arsitektur terpisah atau decoupled, jadi bagian "
        "tampilan web dan bagian server berdiri sendiri dan saling berkomunikasi lewat RESTful API "
        "berformat JSON. Alurnya sederhana, dari kiri ke kanan. Di sisi kiri ada Frontend berbasis "
        "React 18 dan TypeScript yang menangani tampilan interaktif seperti peta rak 42U, layar CCTV, "
        "dan pemindai QR, sambil otomatis mengirimkan token login di setiap permintaan. Permintaan itu "
        "masuk ke lapisan tengah, yaitu Backend Laravel 12 modular. Di sini kode modul saya terisolasi "
        "rapi, memisahkan pengatur rute dan logika bisnis, sekaligus memeriksa login OAuth2, hak akses "
        "RBAC, dan validasi data. Terakhir di sisi kanan, Backend menyimpan data ke 12 tabel MySQL yang "
        "terpisah per organisasi dengan penguncian transaksi agar alokasi rak dan scan QR tidak pernah "
        "bentrok, sekaligus terhubung ke sensor suhu IoT, server CCTV MediaMTX, dan empat modul ERP "
        "mitra. Di bagian bawah terlihat siapa saja penggunanya: Satpam, Teknisi NOC, dan Manajer di "
        "sisi internal, serta pengunjung dan sistem eksternal.",
    )


# ==============================================================================
# SLIDE 07 — P6 (#FFFFFF): Klaster 1 & 2 — Ruang Rak 42U, Jalur Kabel, & IPAM
# ==============================================================================
def build_slide_07(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Implementasi Inti • Klaster 1 & 2",
        "Klaster 1 & 2: Penataan Ruang Rak 42U, Jalur Kabel, dan Alamat IP",
        7,
        total_slides,
    )

    from pptx.oxml.xmlchemy import OxmlElement

    # 2 Kartu Atas (y=1.38..3.74, h=2.36)
    cy, ch, cw, gap = 1.38, 2.36, 5.86, 0.28
    pt_sz = 10.2
    cards = [
        {
            "x": MARGIN_X,
            "badge": "K1",
            "accent": C["orange"],
            "title": "Fasilitas Fisik & Rak 42U (ANSI/TIA-942-C)",
            "paragraphs": [
                {
                    "runs": [
                        {"text": "Peta Rak Interaktif: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                        {"text": "Menata Gedung, Ruangan, hingga slot rak U1–U42 lewat tampilan visual ", "size": pt_sz, "color": C["ink_body"]},
                        {"text": "RackVisualPicker", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                        {"text": ".", "size": pt_sz, "color": C["ink_body"]},
                    ],
                    "space_after": 6,
                    "line_spacing": 1.16,
                },
                {
                    "runs": [
                        {"text": "Cegah Pesan Ganda: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                        {"text": "Sistem mengunci slot otomatis saat transaksi agar dua pelanggan tidak memesan ruang yang sama.", "size": pt_sz, "color": C["ink_body"]},
                    ],
                    "space_after": 6,
                    "line_spacing": 1.16,
                },
                {
                    "runs": [
                        {"text": "Pengaman Aset: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                        {"text": "Rak yang masih terikat kontrak ditolak dihapus otomatis (", "size": pt_sz, "color": C["ink_body"]},
                        {"text": "409", "size": pt_sz, "bold": True, "font": FONT_MONO, "color": C["orange"]},
                        {"text": "); pelepasan rak wajib disetujui manajer.", "size": pt_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.16,
                },
            ],
        },
        {
            "x": MARGIN_X + cw + gap,
            "badge": "K2",
            "accent": C["navy"],
            "title": "Alur Konektivitas: Perangkat, Kabel, & Alamat IP",
            "paragraphs": [
                {
                    "runs": [
                        {"text": "1. Perangkat & Port: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                        {"text": "Mencatat server terpasang beserta lubang port-nya dengan pengecekan otomatis format MAC dan IP.", "size": pt_sz, "color": C["ink_body"]},
                    ],
                    "space_after": 5,
                    "line_spacing": 1.15,
                },
                {
                    "runs": [
                        {"text": "2. Kabel Cross-Connect & Panel OTB: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                        {"text": "Mencatat jalur kabel penghubung dari port server menuju panel serat optik (OTB) yang langsung tertaut kontrak pelanggan.", "size": pt_sz, "color": C["ink_body"]},
                    ],
                    "space_after": 5,
                    "line_spacing": 1.15,
                },
                {
                    "runs": [
                        {"text": "3. Alamat IP (IPAM): ", "size": pt_sz, "bold": True, "color": C["navy"]},
                        {"text": "Membagi daftar alamat IP otomatis dari blok jaringan, dan menolak hapus jika masih ada IP yang aktif dipakai (", "size": pt_sz, "color": C["ink_body"]},
                        {"text": "409", "size": pt_sz, "bold": True, "font": FONT_MONO, "color": C["navy"]},
                        {"text": ").", "size": pt_sz, "color": C["ink_body"]},
                    ],
                    "line_spacing": 1.15,
                },
            ],
        },
    ]

    for c in cards:
        cx = c["x"]
        add_rect(
            slide,
            cx,
            cy,
            cw,
            ch,
            fill=C["slate50"],
            line=C["border"],
            line_pt=0.85,
            rounded=True,
            radius=0.08,
        )
        add_rect(slide, cx + 0.18, cy, cw - 0.36, 0.055, fill=c["accent"])
        add_icon_badge(slide, cx + 0.20, cy + 0.17, 0.34, c["badge"], c["accent"], font_size=10.5)
        add_textbox(
            slide,
            cx + 0.62,
            cy + 0.14,
            cw - 0.80,
            0.38,
            [{"runs": [{"text": c["title"], "size": 12.6, "bold": True, "color": C["navy"]}]}],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        tb = add_textbox(
            slide,
            cx + 0.20,
            cy + 0.58,
            cw - 0.40,
            ch - 0.66,
            c["paragraphs"],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )
        bullet_hex = c["accent"].lstrip("#")
        for p in tb.text_frame.paragraphs:
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(int(Inches(0.16))))
            pPr.set("indent", str(-int(Inches(0.16))))
            buClr = OxmlElement("a:buClr")
            srgb = OxmlElement("a:srgbClr")
            srgb.set("val", bullet_hex)
            buClr.append(srgb)
            pPr.append(buClr)
            buChar = OxmlElement("a:buChar")
            buChar.set("char", "•")
            pPr.append(buChar)

    # 2 Screenshot Bawah (y=3.90..6.96, h=3.06)
    iy, ih = 3.90, 3.06
    shots = [
        (MARGIN_X, "PPT-K1-03", "Pemilih Slot Rak 42U Interaktif (RackVisualPicker)"),
        (MARGIN_X + cw + gap, "PPT-K2-02", "Katalog Kabel Cross-Connect Tertaut Panel OTB & Kontrak"),
    ]
    for sx, aid, cap in shots:
        add_picture_fit(
            slide,
            asset_path(aid),
            sx,
            iy,
            cw,
            ih,
            pad=0.05,
            frame_fill=C["white"],
            border_color=C["img_border"],
            border_pt=1.0,
            rounded_frame=True,
            alt_text=cap,
        )
        add_textbox(
            slide,
            sx,
            iy + ih + 0.05,
            cw,
            0.22,
            [{"runs": [{"text": cap, "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Dari arsitektur tiga lapis tadi, sekarang kita masuk ke implementasi lima klaster Data "
        "Center Operations, dimulai dari fondasi fisiknya pada Klaster 1 dan Klaster 2. Di Klaster 1, "
        "sistem menata ruang fisik dari level gedung, ruangan, sampai posisi tiap slot rak U1 hingga "
        "U42 lewat tampilan visual RackVisualPicker di kiri bawah. Saat slot dipilih, sistem mengunci "
        "transaksi secara otomatis agar tidak terjadi pemesanan ganda, menolak penghapusan rak yang "
        "masih punya kontrak aktif, dan mewajibkan persetujuan manajer saat pelepasan rak. Setelah "
        "server mendapat tempat di rak, Klaster 2 mengatur cara server tersebut tersambung ke jaringan "
        "secara berurutan. Pertama, perangkat dan lubang port-nya didaftarkan dengan pengecekan otomatis "
        "format MAC dan IP. Kedua, jalur kabel fisiknya dicatat: kabel penghubung Cross-Connect "
        "ditarik dari port server menuju kotak panel serat optik atau OTB, dan langsung diikat ke "
        "nomor kontrak pelanggan seperti pada tampilan kanan bawah—jadi saat ada gangguan, teknisi "
        "langsung tahu ujung kabelnya milik siapa. Ketiga, agar server bisa berkomunikasi, modul IPAM "
        "membagi daftar alamat IP secara otomatis dari blok jaringan dan mencegah blok IP terhapus "
        "jika masih ada alamat yang aktif dipakai. Nah, setelah perangkat, kabel, dan IP sudah "
        "berjalan, tantangannya adalah menjaga ruang server tetap aman selama 24 jam lewat "
        "pemantauan suhu dan CCTV di Klaster 3.",
    )


# ==============================================================================
# SLIDE 08 — P7 (#F8FAFC): Klaster 3 — Suhu Dua Arah ASHRAE & Siaran CCTV Aman
# ==============================================================================
def build_slide_08(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])
    add_content_header(
        slide,
        "Pemantauan NOC Waktu Nyata • Klaster 3",
        "Klaster 3: Deteksi Suhu Dua Arah ASHRAE & Siaran CCTV Aman",
        8,
        total_slides,
    )

    from pptx.oxml.xmlchemy import OxmlElement

    def _apply_hanging_bullets(tb: Any, color_hex: str) -> None:
        hx = color_hex.lstrip("#")
        for p in tb.text_frame.paragraphs:
            pPr = p._p.get_or_add_pPr()
            pPr.set("marL", str(int(Inches(0.16))))
            pPr.set("indent", str(-int(Inches(0.16))))
            buClr = OxmlElement("a:buClr")
            srgb = OxmlElement("a:srgbClr")
            srgb.set("val", hx)
            buClr.append(srgb)
            pPr.append(buClr)
            buChar = OxmlElement("a:buChar")
            buChar.set("char", "•")
            pPr.append(buChar)

    cy, ch, cw, gap = 1.38, 2.48, 5.86, 0.28
    pt_sz = 9.7

    # --- KARTU KIRI: Dasbor NOC & Alur Suhu Dua Arah (ASHRAE TC 9.9) ---
    lx = MARGIN_X
    add_rect(slide, lx, cy, cw, ch, fill=C["white"], line=C["border"], line_pt=0.85, rounded=True, radius=0.08)
    add_rect(slide, lx + 0.18, cy, cw - 0.36, 0.055, fill=C["cyan"])
    add_textbox(
        slide,
        lx + 0.22,
        cy + 0.14,
        cw - 0.44,
        0.30,
        [{"runs": [{"text": "Dasbor NOC & Alur Suhu Dua Arah (ASHRAE TC 9.9)", "size": 12.8, "bold": True, "color": C["navy"]}]}],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # 3 Lencana Status Semantik
    badges = [
        ("● Normal  (18–27 °C)", C["ok_bg"], C["ok_ink"], 1.82),
        ("● Warning  (Mendekati Batas)", C["warn_bg"], C["warn_ink"], 2.02),
        ("● Critical  (Bahaya)", C["crit_bg"], C["crit_ink"], 1.46),
    ]
    bx = lx + 0.22
    for btxt, bbg, bfg, bw in badges:
        add_rect(slide, bx, cy + 0.48, bw, 0.28, fill=bbg, rounded=True, radius=0.35)
        add_textbox(
            slide,
            bx + 0.04,
            cy + 0.48,
            bw - 0.08,
            0.28,
            [{"runs": [{"text": btxt, "size": 8.8, "bold": True, "color": bfg}], "align": PP_ALIGN.CENTER}],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        bx += bw + 0.06

    k3_left_paras = [
        {
            "runs": [
                {"text": "Alur Sensor IoT → API: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                {"text": "Sensor rak mengirim data suhu & kelembapan via API (", "size": pt_sz, "color": C["ink_body"]},
                {"text": "X-API-Key", "size": pt_sz - 0.3, "font": FONT_MONO, "bold": True, "color": C["navy"]},
                {"text": ") ke Laravel, lalu dasbor React memuat ringkasannya tiap 15 detik otomatis.", "size": pt_sz, "color": C["ink_body"]},
            ],
            "space_after": 4,
            "line_spacing": 1.13,
        },
        {
            "runs": [
                {"text": "Deteksi Dua Arah (ASHRAE): ", "size": pt_sz, "bold": True, "color": C["navy"]},
                {"text": "Mengawasi rentang 18–27 °C & 40–60% RH—mendeteksi terlalu panas maupun terlalu dingin/kering (misal ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "RACK-00004", "size": pt_sz - 0.3, "font": FONT_MONO, "bold": True, "color": C["crit_ink"]},
                {"text": ": 14 °C / 25% ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "Critical", "size": pt_sz, "italic": True, "bold": True, "color": C["crit_ink"]},
                {"text": ").", "size": pt_sz, "color": C["ink_body"]},
            ],
            "space_after": 4,
            "line_spacing": 1.13,
        },
        {
            "runs": [
                {"text": "Anti Banjir Alarm & Piket: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                {"text": "Menyaring peringatan berulang (", "size": pt_sz, "color": C["ink_body"]},
                {"text": "deduplikasi", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": ") dan menampilkan jadwal teknisi piket dari modul ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "HR", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": ".", "size": pt_sz, "color": C["ink_body"]},
            ],
            "line_spacing": 1.13,
        },
    ]
    tb_left = add_textbox(
        slide,
        lx + 0.22,
        cy + 0.83,
        cw - 0.44,
        ch - 0.90,
        k3_left_paras,
        valign=MSO_ANCHOR.TOP,
        margin=(0, 0, 0, 0),
    )
    _apply_hanging_bullets(tb_left, C["cyan"])

    # --- KARTU KANAN: Pemantauan CCTV HLS & Pemisahan Beban Server ---
    rx = MARGIN_X + cw + gap
    add_rect(slide, rx, cy, cw, ch, fill=C["white"], line=C["border"], line_pt=0.85, rounded=True, radius=0.08)
    add_rect(slide, rx + 0.18, cy, cw - 0.36, 0.055, fill=C["orange"])
    add_textbox(
        slide,
        rx + 0.22,
        cy + 0.14,
        cw - 0.44,
        0.30,
        [{"runs": [{"text": "Pemantauan CCTV HLS & Pemisahan Beban Server", "size": 12.8, "bold": True, "color": C["navy"]}]}],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    add_rect(slide, rx + 0.22, cy + 0.48, cw - 0.44, 0.28, fill=C["soft_blue"], rounded=True, radius=0.35)
    add_textbox(
        slide,
        rx + 0.26,
        cy + 0.48,
        cw - 0.52,
        0.28,
        [
            {
                "runs": [
                    {
                        "text": "Kamera RTMP → MediaMTX (HLS) → Browser  •  Laravel: Metadata & Keamanan",
                        "size": 8.8,
                        "bold": True,
                        "font": FONT_MONO,
                        "color": C["navy"],
                    }
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    k3_right_paras = [
        {
            "runs": [
                {"text": "Laravel Tidak Memproses Video: ", "size": pt_sz, "bold": True, "color": C["navy"]},
                {"text": "Video diubah ke format web (", "size": pt_sz, "color": C["ink_body"]},
                {"text": "HLS .m3u8", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": ") oleh ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "MediaMTX", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": "; Laravel hanya mengirim JSON alamat putar, lalu ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "browser", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": " mengambil video langsung dari ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "MediaMTX", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": ".", "size": pt_sz, "color": C["ink_body"]},
            ],
            "space_after": 4,
            "line_spacing": 1.13,
        },
        {
            "runs": [
                {"text": "Pemutar Ringan (Lazy-Load): ", "size": pt_sz, "bold": True, "color": C["navy"]},
                {"text": "Komponen ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "HlsPlayer", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": " baru dimuat saat dibuka (maks. 4 kamera serentak) agar ", "size": pt_sz, "color": C["ink_body"]},
                {"text": "browser", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": " operator tidak berat.", "size": pt_sz, "color": C["ink_body"]},
            ],
            "space_after": 4,
            "line_spacing": 1.13,
        },
        {
            "runs": [
                {"text": "Keamanan Tautan (Anti-SSRF): ", "size": pt_sz, "bold": True, "color": C["navy"]},
                {"text": "Memblokir alamat ilegal lewat validasi server, mengenkripsi URL asli (", "size": pt_sz, "color": C["ink_body"]},
                {"text": "AES-256", "size": pt_sz, "italic": True, "color": C["ink_body"]},
                {"text": "), dan menyamarkannya di layar.", "size": pt_sz, "color": C["ink_body"]},
            ],
            "line_spacing": 1.13,
        },
    ]
    tb_right = add_textbox(
        slide,
        rx + 0.22,
        cy + 0.83,
        cw - 0.44,
        ch - 0.90,
        k3_right_paras,
        valign=MSO_ANCHOR.TOP,
        margin=(0, 0, 0, 0),
    )
    _apply_hanging_bullets(tb_right, C["orange"])

    # 2 Screenshot Bawah (y=4.02..6.96, h=2.94)
    iy, ih = 4.02, 2.94
    shots = [
        (lx, "PPT-K3-01", "Dasbor Telemetri Seluruh Rak (Dual-Bounds ASHRAE TC 9.9)"),
        (rx, "PPT-K3-03", "Pemutar CCTV HLS dengan URL Tersamar & Proteksi Anti-SSRF"),
    ]
    for sx, aid, cap in shots:
        add_picture_fit(
            slide,
            asset_path(aid),
            sx,
            iy,
            cw,
            ih,
            pad=0.05,
            frame_fill=C["white"],
            border_color=C["img_border"],
            border_pt=1.0,
            rounded_frame=True,
            alt_text=cap,
        )
        add_textbox(
            slide,
            sx,
            iy + ih + 0.05,
            cw,
            0.22,
            [{"runs": [{"text": cap, "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Setelah perangkat dan kabel terpasang rapi di Klaster 1 dan 2, ruang server harus dipantau "
        "24 jam oleh operator NOC pada Klaster 3. Pertama, di sisi kiri untuk pemantauan suhu, alur "
        "datanya berjalan otomatis: sensor IoT di tiap rak—atau input manual sebagai cadangan—mengirim "
        "data suhu dan kelembapan dalam format JSON ke API Laravel memakai kunci X-API-Key. Laravel "
        "langsung mengevaluasi angka tersebut berdasarkan standar ASHRAE TC 9.9 secara dua arah, bukan "
        "hanya saat terlalu panas tetapi juga saat terlalu dingin atau kering—contohnya RACK-00004 di "
        "14 derajat Celsius dan kelembapan 25 persen yang langsung berstatus Critical. Selanjutnya, "
        "dasbor React mengambil ringkasan data dari API tiap 15 detik di latar belakang, lengkap dengan "
        "penyaring alarm berulang dan daftar teknisi piket dari modul HR. Kedua, di sisi kanan untuk "
        "pemantauan CCTV, arsitekturnya sengaja dipisah agar tidak membebani server Laravel. Kamera "
        "mengirim siaran mentah lewat RTMP ke server media terpisah bernama MediaMTX, lalu MediaMTX "
        "yang mengubahnya menjadi format HLS berekstensi .m3u8 agar bisa diputar di browser. Jadi, "
        "backend Laravel sama sekali tidak memproses gambar atau video—Laravel hanya menyimpan data "
        "kamera, mengecek keamanannya dengan proteksi Anti-SSRF dan enkripsi AES-256, lalu mengirimkan "
        "teks JSON berisi alamat putar HLS ke frontend. Setelah itu, browser operator melalui HlsPlayer "
        "menarik aliran video langsung dari MediaMTX dengan metode lazy-load maksimal 4 kamera "
        "sekaligus. Ketika ruang server sudah terpantau aman, selanjutnya kita lihat bagaimana "
        "teknisi menangani tiket, perintah kerja, dan tagihan pelanggan pada Klaster 4.",
    )


# ==============================================================================
# SLIDE 09 — P8 (#FFFFFF): Klaster 4 — Tiket SLA, Work Order, Tagihan, & Surat DC
# ==============================================================================
def build_slide_09(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Operasional & Administrasi • Klaster 4",
        "Klaster 4: Menyatukan Tiket Layanan, Perintah Kerja, Tagihan, & Surat DC",
        9,
        total_slides,
    )

    # 3 Kartu Bernomor Sejajar Atas (y=1.38..3.76, h=2.38)
    cy, ch, cw, gap = 1.38, 2.38, 3.82, 0.27
    cards = [
        (
            "1",
            C["orange"],
            "Tiket SLA & Perintah Kerja",
            "Tiket gangguan otomatis menghitung tenggat SLA dan mengirim pengingat tiap 15 menit via Email/WhatsApp. Pesanan dari CRM langsung menjadi daftar periksa instalasi yang memperbarui progres kontrak.",
        ),
        (
            "2",
            C["navy"],
            "Rekap Pemakaian & Tagihan",
            "Menghitung pemakaian rak, porsi daya listrik proporsional, dan jam bantuan teknisi (Remote Hands) tanpa data ganda, lalu meneruskannya sebagai draf tagihan ke modul Finance (anti-tagih ganda 409).",
        ),
        (
            "3",
            C["cyan"],
            "Surat Operasional DC Digital",
            "Menerbitkan Berita Acara Instalasi (BAI) dan Uji Terima (BAUT) dengan tanda tangan digital ganda serta kode QR yang dapat diverifikasi publik tanpa perlu login.",
        ),
    ]
    for idx, (num, accent, title, body) in enumerate(cards):
        cx = MARGIN_X + idx * (cw + gap)
        add_rect(
            slide,
            cx,
            cy,
            cw,
            ch,
            fill=C["slate50"],
            line=C["border"],
            line_pt=0.85,
            rounded=True,
            radius=0.08,
        )
        add_rect(slide, cx + 0.16, cy, cw - 0.32, 0.055, fill=accent)
        add_icon_badge(slide, cx + 0.20, cy + 0.18, 0.34, num, accent, font_size=11.0)
        add_textbox(
            slide,
            cx + 0.62,
            cy + 0.15,
            cw - 0.78,
            0.38,
            [{"runs": [{"text": title, "size": 12.6, "bold": True, "color": C["navy"]}]}],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            cx + 0.20,
            cy + 0.62,
            cw - 0.40,
            ch - 0.72,
            [{"runs": [{"text": body, "size": 10.4, "color": C["ink_body"]}], "line_spacing": 1.18}],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

    # 2 Screenshot Bawah (y=3.92..6.96, h=3.04)
    iy, ih, sw, sgap = 3.92, 3.04, 5.86, 0.28
    shots = [
        (MARGIN_X, "PPT-K4-01", "Antrean Perintah Kerja Terhubung Kontrak CRM"),
        (MARGIN_X + sw + sgap, "PPT-K4-02", "Rekap Usage Record & Status Kirim Tagihan ke Finance"),
    ]
    for sx, aid, cap in shots:
        add_picture_fit(
            slide,
            asset_path(aid),
            sx,
            iy,
            sw,
            ih,
            pad=0.05,
            frame_fill=C["white"],
            border_color=C["img_border"],
            border_pt=1.0,
            rounded_frame=True,
            alt_text=cap,
        )
        add_textbox(
            slide,
            sx,
            iy + ih + 0.05,
            sw,
            0.22,
            [{"runs": [{"text": cap, "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Melanjutkan dari pemantauan ruang server di Klaster 3, Klaster 4 menertibkan seluruh "
        "pekerjaan harian teknisi yang menyentuh langsung kontrak, tagihan, dan administrasi pelanggan. "
        "Alurnya terhubung dalam tiga bagian. Pertama, setiap gangguan masuk sebagai tiket dengan "
        "perhitungan tenggat SLA otomatis yang diingatkan setiap 15 menit, sementara pesanan pelanggan "
        "dari modul CRM langsung berubah menjadi daftar periksa Work Order yang otomatis menyinkronkan "
        "tanggal progres kontrak. Kedua, pemakaian rak, pembagian daya listrik proporsional, serta jam "
        "kerja bantuan teknisi atau Remote Hands direkap dalam Usage Record lalu dikirim sebagai draf "
        "faktur ke modul Finance—lengkap dengan pengaman 409 agar tidak pernah tertagih dua kali. "
        "Ketiga, Berita Acara Instalasi dan Uji Terima kini diterbitkan secara digital lewat Surat DC "
        "bertanda tangan ganda yang keasliannya bisa dipindai lewat kode QR publik tanpa perlu login. "
        "Setelah operasional harian dan penagihan tertib, celah paling sensitif berikutnya adalah "
        "memastikan keamanan akses fisik setiap tamu yang masuk ke ruang server pada Klaster 5.",
    )


# ==============================================================================
# SLIDE 10 — P9 (#F8FAFC): Klaster 5 — Visitor Pass QR Sekali Pakai & 6 Lapis
# ==============================================================================
def build_slide_10(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])
    add_content_header(
        slide,
        "Keamanan Akses Fisik • Klaster 5 (ISO/IEC 27001:2022)",
        "Klaster 5: Izin Kunjungan QR Sekali Pakai & Verifikasi 6 Lapis Pos Jaga",
        10,
        total_slides,
    )

    # 2 Kartu Kontras Atas (y=1.38..3.94, h=2.56)
    cy, ch, cw, gap = 1.38, 2.56, 5.86, 0.28

    # Kiri: Kartu Navy Gelap (Pendaftaran Mandiri & E-Badge Fail-Closed)
    lx = MARGIN_X
    add_rect(slide, lx, cy, cw, ch, fill=C["navy"], rounded=True, radius=0.08)
    add_icon_badge(slide, lx + 0.22, cy + 0.18, 0.34, "QR", C["orange"], font_size=9.5)
    add_textbox(
        slide,
        lx + 0.64,
        cy + 0.15,
        cw - 0.84,
        0.38,
        [{"runs": [{"text": "Pendaftaran Mandiri & E-Badge Fail-Closed", "size": 13.0, "bold": True, "color": C["orange"]}]}],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    k5_left_pts = [
        "Tamu mendaftar lewat tautan undangan unik dengan persetujuan aturan K3 dan kerahasiaan (NDA) yang tercatat waktunya.",
        "Halaman publik hanya menampilkan 8 data dasar (tanpa nomor KTP atau catatan internal).",
        "Begitu tamu check-in di pos jaga, kode QR pada kartu digital langsung hilang (fail-closed) sehingga tidak bisa dipakai ulang.",
    ]
    add_textbox(
        slide,
        lx + 0.22,
        cy + 0.62,
        cw - 0.44,
        ch - 0.72,
        [
            {
                "runs": [
                    {"text": "• ", "size": 10.6, "bold": True, "color": C["orange"]},
                    {"text": pt, "size": 10.3, "color": C["ink_light_soft"]},
                ],
                "space_after": 5,
                "line_spacing": 1.15,
            }
            for pt in k5_left_pts
        ],
        valign=MSO_ANCHOR.TOP,
        margin=(0, 0, 0, 0),
    )

    # Kanan: Kartu Putih (Stasiun Pos Jaga & Pipa 6 Lapis Anti-Replay)
    rx = MARGIN_X + cw + gap
    add_rect(slide, rx, cy, cw, ch, fill=C["white"], line=C["border"], line_pt=0.85, rounded=True, radius=0.08)
    add_rect(slide, rx + 0.18, cy, cw - 0.36, 0.055, fill=C["navy"])
    add_icon_badge(slide, rx + 0.22, cy + 0.18, 0.34, "6×", C["navy"], font_size=10.5)
    add_textbox(
        slide,
        rx + 0.64,
        cy + 0.15,
        cw - 0.84,
        0.38,
        [{"runs": [{"text": "Stasiun Pos Jaga & Pipa 6 Lapis Anti-Replay", "size": 13.0, "bold": True, "color": C["navy"]}]}],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    k5_right_pts = [
        "Pemindaian dikunci transaksi (lockForUpdate) untuk memeriksa 6 lapis: keaslian token, kesesuaian gedung, kontrak aktif, jadwal WIB, status belum terpakai, dan izin siap masuk.",
        "Tangkapan layar QR yang dipindai ulang langsung ditolak (409 Conflict) sementara jejak percobaannya dicatat permanen untuk audit.",
        "Menampilkan jumlah tamu aktif di dalam gedung (Live Headcount) dan mendeteksi kunjungan lewat waktu (overstay).",
    ]
    add_textbox(
        slide,
        rx + 0.22,
        cy + 0.62,
        cw - 0.44,
        ch - 0.72,
        [
            {
                "runs": [
                    {"text": "• ", "size": 10.6, "bold": True, "color": C["navy"]},
                    {"text": pt, "size": 10.1, "color": C["ink_body"]},
                ],
                "space_after": 4,
                "line_spacing": 1.14,
            }
            for pt in k5_right_pts
        ],
        valign=MSO_ANCHOR.TOP,
        margin=(0, 0, 0, 0),
    )

    # 2 Bukti Komposit Bawah (lebar proporsional: 6.72 in untuk 2.70 + 5.00 in untuk 1.61)
    iy, ih = 4.10, 2.86
    w_ebadge, w_scan = 6.72, 5.00
    add_picture_fit(
        slide,
        asset_path("PPT-K5-02"),
        MARGIN_X,
        iy,
        w_ebadge,
        ih,
        pad=0.05,
        frame_fill=C["white"],
        border_color=C["img_border"],
        border_pt=1.0,
        rounded_frame=True,
        alt_text="Perubahan E-Badge VP-202611-0004 Menjadi Fail-Closed Setelah Check-In",
    )
    add_textbox(
        slide,
        MARGIN_X,
        iy + ih + 0.05,
        w_ebadge,
        0.22,
        [
            {
                "runs": [
                    {
                        "text": "Perubahan E-Badge VP-202611-0004 Menjadi Fail-Closed Setelah Check-In",
                        "size": 9.3,
                        "color": C["ink_muted"],
                    }
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    sx2 = MARGIN_X + w_ebadge + gap
    add_picture_fit(
        slide,
        asset_path("PPT-K5-03"),
        sx2,
        iy,
        w_scan,
        ih,
        pad=0.05,
        frame_fill=C["white"],
        border_color=C["img_border"],
        border_pt=1.0,
        rounded_frame=True,
        alt_text="Pengujian Pos Jaga hingga Penolakan Replay 409 & Live Headcount",
    )
    add_textbox(
        slide,
        sx2,
        iy + ih + 0.05,
        w_scan,
        0.22,
        [
            {
                "runs": [
                    {
                        "text": "Pengujian Pos Jaga hingga Penolakan Replay 409 & Live Headcount",
                        "size": 9.3,
                        "color": C["ink_muted"],
                    }
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    add_speaker_notes(
        slide,
        "Setelah alur operasional dan tagihan tertib di Klaster 4, Klaster 5 mengamankan perimeter fisik "
        "ruang server sesuai standar ISO/IEC 27001. Contoh nyatanya terlihat pada tiket VP-202611-0004 "
        "di bawah. Tamu mendaftar mandiri lewat tautan undangan dan menyetujui aturan K3 serta NDA, "
        "sementara halaman publik hanya membuka delapan data dasar agar data sensitif tetap terlindungi. "
        "Ketika tamu tiba di pos jaga, pemindaian dikunci secara transaksional untuk memeriksa enam "
        "lapis berurutan—mulai dari keaslian token, lokasi gedung, status kontrak, jendela waktu WIB, "
        "hingga memastikan kode belum pernah dipakai. Begitu check-in berhasil, Live Headcount bertambah "
        "dan kode QR pada kartu digital tamu langsung menghilang atau fail-closed. Jika ada yang mencoba "
        "memindai ulang tangkapan layar QR tersebut, sistem langsung menolaknya dengan kode 409 Conflict "
        "tanpa menggandakan jumlah tamu, sambil menyimpan log percobaannya secara permanen untuk audit. "
        "Dari Klaster 1 hingga Klaster 5 tadi, terlihat jelas bahwa login, kontrak, tagihan, hingga "
        "jadwal piket saling terhubung dengan modul tim lain, yang akan kita lihat integrasinya pada "
        "slide berikutnya.",
    )


# ==============================================================================
# SLIDE 11 — P6 Grid 2x2 (#FFFFFF): Integrasi Kontrak API Lintas 4 Modul Mitra
# ==============================================================================
def build_slide_11(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Integrasi Lintas Tim ERP",
        "Integrasi Kontrak API dengan Empat Modul Mitra ERP",
        11,
        total_slides,
    )

    # Strip Batas Peran (hangat & jelas)
    add_rect(
        slide,
        MARGIN_X,
        1.30,
        CONTENT_W,
        0.36,
        fill=C["warm_tint"],
        line=C["orange"],
        line_pt=0.75,
        rounded=True,
        radius=0.25,
    )
    add_textbox(
        slide,
        MARGIN_X + 0.16,
        1.30,
        CONTENT_W - 0.32,
        0.36,
        [
            {
                "runs": [
                    {"text": "Batas Peran: ", "size": 9.8, "bold": True, "color": C["warm_ink"]},
                    {
                        "text": "Fokus penulis pada penyelarasan kontrak API dari sisi DC Ops — logika internal keempat modul mitra dikembangkan tim kolaborator.",
                        "size": 9.8,
                        "color": C["ink_body"],
                    },
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Grid 2x2 Kartu (y=1.78..6.90, h=2.48 each, gap_y=0.16, w=5.86, gap_x=0.28)
    cw, ch, gap_x, gap_y = 5.86, 2.48, 0.28, 0.16
    y_rows = [1.78, 1.78 + ch + gap_y]
    x_cols = [MARGIN_X, MARGIN_X + cw + gap_x]

    modules = [
        {
            "num": "1",
            "accent": C["navy"],
            "name": "CorePlatform",
            "tag": "Tim 1 • Pondasi Keamanan",
            "desc": "Menyediakan login OAuth2, pemisahan data organisasi, hak akses RBAC, penomoran otomatis, persetujuan alur kerja, dan notifikasi.",
            "asset": "PPT-INT-01",
            "cap": "Staging CorePlatform — Organisasi MSDC-SBY",
        },
        {
            "num": "2",
            "accent": C["orange"],
            "name": "CRM & Sales",
            "tag": "Tim 2 • Integrasi Dua Arah",
            "desc": "Memasok data pelanggan, kontrak aktif, pesanan instalasi (Sales Order), dan penjamin tamu; menerima balik tanggal selesai instalasi.",
            "asset": "PPT-INT-02",
            "cap": "Staging CRM & Sales — Daftar Pelanggan & Kontrak",
        },
        {
            "num": "3",
            "accent": C["cyan"],
            "name": "Finance & Accounting",
            "tag": "Tim 4 • Penagihan & Aset",
            "desc": "Menerima kiriman rekap Remote Hands menjadi draf faktur piutang serta menautkan data perangkat ke daftar aset tetap.",
            "asset": "PPT-INT-03",
            "cap": "Staging Finance — Faktur Piutang Customer",
        },
        {
            "num": "4",
            "accent": C["ink_muted"],
            "name": "HR & Service Support",
            "tag": "Tim 6 • Integrasi Dua Arah",
            "desc": "Memasok jadwal piket teknisi harian ke dasbor NOC serta menerima penerusan alarm kritis ruang server.",
            "asset": "PPT-INT-04",
            "cap": "Staging HR — Jadwal Piket Shift Roster",
        },
    ]

    for idx, m in enumerate(modules):
        gx = x_cols[idx % 2]
        gy = y_rows[idx // 2]
        add_rect(
            slide,
            gx,
            gy,
            cw,
            ch,
            fill=C["slate50"],
            line=C["border"],
            line_pt=0.85,
            rounded=True,
            radius=0.08,
        )
        # Header kartu
        add_icon_badge(slide, gx + 0.16, gy + 0.14, 0.30, m["num"], m["accent"], font_size=10.0)
        add_textbox(
            slide,
            gx + 0.54,
            gy + 0.12,
            2.45,
            0.34,
            [{"runs": [{"text": m["name"], "size": 12.2, "bold": True, "color": C["navy"]}]}],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_rect(slide, gx + cw - 2.38, gy + 0.16, 2.22, 0.26, fill=C["soft_blue"], rounded=True, radius=0.35)
        add_textbox(
            slide,
            gx + cw - 2.38,
            gy + 0.16,
            2.22,
            0.26,
            [{"runs": [{"text": m["tag"], "size": 8.6, "bold": True, "color": m["accent"]}], "align": PP_ALIGN.CENTER}],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

        # Kiri: Deskripsi singkat (w=2.16)
        add_textbox(
            slide,
            gx + 0.16,
            gy + 0.56,
            2.16,
            1.78,
            [{"runs": [{"text": m["desc"], "size": 10.0, "color": C["ink_body"]}], "line_spacing": 1.18}],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

        # Kanan: Tangkapan Layar Staging (w=3.30, h=1.66) + caption
        img_x, img_y, img_w, img_h = gx + 2.42, gy + 0.54, 3.28, 1.66
        add_picture_fit(
            slide,
            asset_path(m["asset"]),
            img_x,
            img_y,
            img_w,
            img_h,
            pad=0.03,
            frame_fill=C["white"],
            border_color=C["img_border"],
            border_pt=0.85,
            rounded_frame=True,
            alt_text=m["cap"],
        )
        add_textbox(
            slide,
            img_x,
            img_y + img_h + 0.03,
            img_w,
            0.20,
            [{"runs": [{"text": m["cap"], "size": 8.4, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
            margin=(0, 0, 0, 0),
        )

    # Footer tipis catatan makro
    add_textbox(
        slide,
        MARGIN_X,
        7.02,
        CONTENT_W,
        0.24,
        [
            {
                "runs": [
                    {
                        "text": "Ekosistem makro juga mencakup Procurement & Inventory (Tim 5) dan Integration & Analytics (Tim 7) di luar cakupan implementasi penulis.",
                        "size": 9.2,
                        "italic": True,
                        "color": C["ink_muted"],
                    }
                ],
                "align": PP_ALIGN.CENTER,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    add_speaker_notes(
        slide,
        "Seperti yang terlihat pada lima klaster sebelumnya, modul Data Center Operations tidak berdiri "
        "sendiri melainkan terintegrasi langsung melalui kontrak API dengan empat modul mitra yang "
        "dikerjakan tim lain. Pertama, dengan CorePlatform sebagai pondasi login OAuth2, isolasi "
        "organisasi, hak akses RBAC, penomoran, dan persetujuan manajer. Kedua, dua arah dengan CRM dan "
        "Sales untuk mengambil data kontrak dan Sales Order sekaligus mengirim balik tanggal selesai "
        "instalasi. Ketiga, dengan Finance dan Accounting untuk meneruskan draf tagihan Remote Hands dan "
        "menautkan perangkat ke daftar aset tetap. Keempat, dua arah dengan HR dan Service Support untuk "
        "menarik jadwal piket teknisi dan meneruskan alarm kritis. Saya menegaskan bahwa kode internal "
        "keempat modul ini dikembangkan tim kolaborator, sementara fokus saya ada pada penyelarasan "
        "kontrak API dan keseragaman tampilan 2-Tier Sidebar yang bisa Bapak dan Ibu lihat konsisten di "
        "keempat layar staging ini. Setelah seluruh fitur dan integrasi selesai dibangun, langkah "
        "berikutnya adalah membuktikan keandalannya lewat pengujian otomatis dan UAT pada slide selanjutnya.",
    )


# ==============================================================================
# SLIDE 12 — P10 (#F8FAFC): Pengujian Otomatis Fitur (PHPUnit) & Uji API (Postman)
# ==============================================================================
def build_slide_12(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])
    add_content_header(
        slide,
        "Pengujian & Penjaminan Mutu",
        "Pengujian Otomatis Fitur (PHPUnit) & Uji API (Postman)",
        12,
        total_slides,
    )

    # Tabel Uji Ringkas Native (y=1.38..3.74, w=12.00, h=2.36)
    rows_data = [
        ("Kategori Pengujian", "Skenario yang Diuji", "Hasil Pengujian", "Status"),
        (
            "Uji Otomatis Backend (PHPUnit)",
            "11 kelompok uji (Klaster 1, 2, 3, & 5)",
            "170 skenario & 1.149 pengecekan fungsi — seluruhnya lulus",
            "✓ Lulus",
        ),
        (
            "Uji Ambil Data Normal (200 OK)",
            "Ambil ringkasan dasbor (Postman)",
            "Data tampil lengkap dalam 336 ms",
            "✓ Lulus",
        ),
        (
            "Uji Input Salah (422)",
            "Kirim data rak kosong / tidak sesuai",
            "Ditolak dengan pesan peringatan yang jelas (422 ms)",
            "✓ Lulus",
        ),
        (
            "Uji Bentrok & Akses Ilegal (409 / 401)",
            "Hapus IP aktif, scan ulang QR, tanpa login",
            "Langsung diblokir sistem secara otomatis (336 ms)",
            "✓ Lulus",
        ),
    ]
    tbl_shape = slide.shapes.add_table(
        len(rows_data), 4, Inches(MARGIN_X), Inches(1.38), Inches(CONTENT_W), Inches(2.36)
    )
    tbl = tbl_shape.table
    col_widths = [3.15, 3.30, 4.40, 1.15]
    for ci, cw_in in enumerate(col_widths):
        tbl.columns[ci].width = Inches(cw_in)

    row_heights = [0.44, 0.48, 0.48, 0.48, 0.48]
    for ri, rh_in in enumerate(row_heights):
        tbl.rows[ri].height = Inches(rh_in)

    for ri, row in enumerate(rows_data):
        is_hdr = ri == 0
        row_bg = C["navy"] if is_hdr else (C["white"] if ri % 2 == 1 else C["soft_blue"])
        for ci, val in enumerate(row):
            cell = tbl.cell(ri, ci)
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.12)
            cell.margin_right = Inches(0.10)
            cell.margin_top = Inches(0.04)
            cell.margin_bottom = Inches(0.04)
            cell.fill.solid()
            if not is_hdr and ci == 3:
                cell.fill.fore_color.rgb = rgb(C["ok_bg"])
            else:
                cell.fill.fore_color.rgb = rgb(row_bg)

            tf = cell.text_frame
            tf.word_wrap = True
            p = tf.paragraphs[0]
            p.alignment = PP_ALIGN.CENTER if (ci == 3) else PP_ALIGN.LEFT
            r = p.add_run()
            r.text = val
            r.font.name = FONT_MAIN
            r.font.size = Pt(10.4 if is_hdr else 9.8)
            r.font.bold = is_hdr or (ci in (0, 3))
            if is_hdr:
                r.font.color.rgb = rgb(C["white"])
            elif ci == 3:
                r.font.color.rgb = rgb(C["ok_ink"])
            elif ci == 0:
                r.font.color.rgb = rgb(C["navy"])
            else:
                r.font.color.rgb = rgb(C["ink_body"])

    # 2 Bukti Bawah (y=3.92..6.94, h=3.02)
    cw, gap = 5.86, 0.28
    iy, ih = 3.92, 3.02
    shots = [
        (MARGIN_X, "PPT-TST-01", "Hasil Uji Otomatis PHPUnit: 170 Skenario Fitur Lulus"),
        (MARGIN_X + cw + gap, "PPT-TST-04", "Bukti Uji Postman: Sistem Menolak Aksi Bentrok (Status 409)"),
    ]
    for sx, aid, cap in shots:
        add_picture_fit(
            slide,
            asset_path(aid),
            sx,
            iy,
            cw,
            ih,
            pad=0.05,
            frame_fill=C["white"],
            border_color=C["img_border"],
            border_pt=1.0,
            rounded_frame=True,
            alt_text=cap,
        )
        add_textbox(
            slide,
            sx,
            iy + ih + 0.05,
            cw,
            0.22,
            [{"runs": [{"text": cap, "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Setelah seluruh fitur dan koneksi antar-modul selesai dibangun, saya melakukan pengujian "
        "berlapis untuk memastikan aplikasi berjalan stabil sebelum dipakai langsung. Pengujian "
        "pertama adalah uji otomatis di sisi backend menggunakan PHPUnit. Di sini saya menjalankan "
        "11 kelompok pengujian yang mencakup 170 skenario dan 1.149 pengecekan logika—mulai dari "
        "penguncian slot rak, keamanan link CCTV, hingga penolakan scan ulang QR—dan seluruhnya "
        "lulus tanpa error. Pengujian kedua dilakukan lewat Postman untuk mengecek langsung respons "
        "API: saat data benar sistem merespons sukses dalam 336 milidetik, saat input dikosongkan "
        "atau salah format sistem menolak dengan pesan peringatan yang jelas, dan saat ada "
        "percobaan menghapus IP yang masih aktif, scan ulang QR tamu, atau akses tanpa login, "
        "sistem langsung memblokirnya. Setelah lolos pengujian teknis ini, aplikasi langsung diuji "
        "oleh pengguna dari Unit IT JTV pada tahap UAT di slide berikutnya.",
    )


# ==============================================================================
# SLIDE 13 — P11-UAT (#FFFFFF): Validasi UAT Staging Bersama Unit IT PT JTV
# ==============================================================================
def build_slide_13(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Validasi Pengguna Akhir • UAT Staging",
        "Seluruh 8 Skenario UAT Staging Diterima Tanpa Cacat Kritis",
        13,
        total_slides,
    )

    lx, lw = MARGIN_X, 6.56
    gap = 0.28
    rx, rw = lx + lw + gap, CONTENT_W - lw - gap  # 5.16

    # --- KOLOM KIRI: Hero Strip Navy + Grid 2x4 (8 Skenario Eksplisit) ---
    add_rect(slide, lx, 1.38, lw, 1.02, fill=C["navy"], rounded=True, radius=0.12)
    add_rect(slide, lx + 3.44, 1.56, 0.015, 0.66, fill=C["navy_line"])

    # Hero KPI Kiri: 8 / 8
    add_textbox(
        slide,
        lx + 0.22,
        1.44,
        3.12,
        0.90,
        [
            {
                "runs": [
                    {"text": "8 / 8  ", "size": 27.0, "bold": True, "font": FONT_KPI, "color": C["orange"]},
                    {"text": "(100%)", "size": 14.0, "bold": True, "color": C["white"]},
                ],
                "space_after": 1,
            },
            {
                "runs": [
                    {"text": "Skenario End-to-End Staging Diterima", "size": 10.2, "color": C["ink_light_sub"]}
                ]
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    # Hero KPI Kanan: 93 (Predikat A)
    add_textbox(
        slide,
        lx + 3.64,
        1.44,
        2.74,
        0.90,
        [
            {
                "runs": [
                    {"text": "93  ", "size": 27.0, "bold": True, "font": FONT_KPI, "color": C["white"]},
                    {"text": "Predikat A", "size": 13.0, "bold": True, "color": C["orange"]},
                ],
                "space_after": 1,
            },
            {
                "runs": [
                    {"text": "Nilai Evaluasi Mitra PT JTV", "size": 10.2, "color": C["ink_light_sub"]}
                ]
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    add_textbox(
        slide,
        lx,
        2.54,
        lw,
        0.24,
        [{"runs": [{"text": "8 SKENARIO TERUJI DI SERVER STAGING JTV", "size": 10.0, "bold": True, "color": C["navy"]}]}],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    scenarios = [
        ("01", "Navigasi 2-Tier Sidebar & pembatasan hak akses RBAC lintas modul."),
        ("02", "Pemilih slot rak 42U & pengaman hapus kontrak (Delete Guard 409)."),
        ("03", "Pencatatan port MAC/IP, Cross-Connect, OTB, & IPAM Guard 409."),
        ("04", "Dasbor suhu dua arah ASHRAE & evaluasi batas Critical rak."),
        ("05", "Pemutar CCTV HLS lazy-load, URL tersamar, & proteksi Anti-SSRF."),
        ("06", "Tiket SLA, Work Order CRM, & sinkronisasi progres instalasi."),
        ("07", "Rekap Usage Billing ke Finance (409) & Surat DC ber-QR publik."),
        ("08", "Siklus Visitor Pass fail-closed & penolakan replay pos jaga 409."),
    ]
    col_w, col_gap = 3.21, 0.14
    row_h, row_gap = 0.96, 0.12
    for idx, (num, desc) in enumerate(scenarios):
        r_idx, c_idx = divmod(idx, 2)
        sx = lx + c_idx * (col_w + col_gap)
        sy = 2.86 + r_idx * (row_h + row_gap)
        add_rect(
            slide,
            sx,
            sy,
            col_w,
            row_h,
            fill=C["slate50"],
            line=C["border"],
            line_pt=0.8,
            rounded=True,
            radius=0.10,
        )
        add_icon_badge(slide, sx + 0.14, sy + 0.14, 0.28, num, C["navy"], font_size=8.8)
        add_textbox(
            slide,
            sx + col_w - 0.34,
            sy + 0.13,
            0.24,
            0.26,
            [{"runs": [{"text": "✓", "size": 11.5, "bold": True, "color": C["ok_ink"]}], "align": PP_ALIGN.RIGHT}],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            sx + 0.14,
            sy + 0.45,
            col_w - 0.28,
            0.46,
            [{"runs": [{"text": desc, "size": 9.3, "color": C["ink_body"]}], "line_spacing": 1.15}],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

    # --- KOLOM KANAN: Foto UAT Graha Pena + Kartu Catatan Penerimaan ---
    add_picture_fit(
        slide,
        asset_path("PPT-WFO-02"),
        rx,
        1.38,
        rw,
        3.04,
        pad=0.05,
        frame_fill=C["white"],
        border_color=C["img_border"],
        border_pt=1.0,
        rounded_frame=True,
        alt_text="Pengujian Langsung UAT Staging Bersama Pembimbing Lapangan di Graha Pena",
    )
    add_textbox(
        slide,
        rx,
        4.47,
        rw,
        0.34,
        [
            {
                "runs": [
                    {
                        "text": "Pengujian Langsung UAT Staging Bersama Pembimbing Lapangan di Graha Pena",
                        "size": 9.1,
                        "italic": True,
                        "color": C["ink_muted"],
                    }
                ],
                "align": PP_ALIGN.CENTER,
                "line_spacing": 1.15,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    # Kartu Evaluasi & Persetujuan Mitra (y=4.90..7.06, h=2.16)
    add_rect(
        slide,
        rx,
        4.90,
        rw,
        2.16,
        fill=C["warm_tint"],
        line="#FED7AA",
        line_pt=0.9,
        rounded=True,
        radius=0.10,
    )
    add_rect(slide, rx + 0.20, 4.90, rw - 0.40, 0.055, fill=C["orange"])
    add_textbox(
        slide,
        rx + 0.22,
        5.06,
        rw - 0.44,
        0.26,
        [{"runs": [{"text": "CATATAN PENERIMAAN MITRA PT JTV", "size": 9.8, "bold": True, "color": C["orange"]}]}],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        rx + 0.22,
        5.36,
        rw - 0.44,
        0.92,
        [
            {
                "runs": [
                    {
                        "text": "Seluruh fitur dinyatakan stabil, siap digunakan sebagai dasar operasional MSDC, dan diterima tanpa cacat kritis pada lingkungan staging.",
                        "size": 10.6,
                        "color": C["ink_dark"],
                    }
                ],
                "line_spacing": 1.24,
            }
        ],
        valign=MSO_ANCHOR.TOP,
        margin=(0, 0, 0, 0),
    )
    add_rect(slide, rx + 0.22, 6.32, rw - 0.44, 0.012, fill="#FED7AA")
    add_textbox(
        slide,
        rx + 0.22,
        6.40,
        rw - 0.44,
        0.56,
        [
            {
                "runs": [
                    {"text": "Disetujui: ", "size": 9.5, "color": C["ink_muted"]},
                    {"text": "M. Triman Prasodjo, S.T.", "size": 10.0, "bold": True, "color": C["navy"]},
                ],
                "space_after": 2,
            },
            {
                "runs": [
                    {
                        "text": "Pembimbing Lapangan • Direktur Teknik PT JTV",
                        "size": 9.2,
                        "color": C["ink_muted"],
                    }
                ]
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    add_speaker_notes(
        slide,
        "Setelah lulus pengujian otomatis, langkah pembuktian berikutnya adalah User Acceptance "
        "Testing langsung di server staging Graha Pena bersama Pembimbing Lapangan dan tim Unit IT "
        "JTV. Seluruh delapan skenario end-to-end—mulai dari navigasi lintas modul, penguncian rak "
        "42U, pemantauan suhu dan CCTV, alur tagihan, hingga pengujian penolakan scan ulang QR "
        "tamu—berhasil dijalankan dan dinyatakan diterima tanpa catatan cacat kritis, dengan nilai "
        "evaluasi mitra sebesar 93 atau predikat A. Lalu, bagaimana seluruh hasil implementasi dan "
        "validasi ini menjawab capaian akademik mata kuliah yang saya konversi? Mari kita lihat "
        "pemetaan rekognisinya pada slide berikutnya.",
    )


# ==============================================================================
# SLIDE 14 — P11-Rekognisi (#F8FAFC): Pembuktian Implementasi 3 MK Konversi Utama
# ==============================================================================
def build_slide_14(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])
    add_content_header(
        slide,
        "Rekognisi Mata Kuliah Konversi • Paket MG220 (20 SKS)",
        "Simpulan Implementasi Proyek pada Tiga Mata Kuliah Konversi Utama",
        14,
        total_slides,
    )

    add_textbox(
        slide,
        MARGIN_X,
        1.22,
        CONTENT_W,
        0.26,
        [
            {
                "runs": [
                    {
                        "text": "Seluruh praktik rekayasa MSDC ERP membuktikan pencapaian nyata ketiga mata kuliah inti konversi.",
                        "size": 10.5,
                        "color": C["ink_muted"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    pillars = [
        {
            "num": "01",
            "title": "Analisis Kebutuhan",
            "code": "IF261206",
            "accent": C["orange"],
            "tint": C["warm_tint"],
            "bukti": "Berhasil menerjemahkan 5 kendala manual ruang server JTV menjadi spesifikasi kebutuhan fungsional dan nonfungsional pada 5 klaster DC Ops.",
            "luaran": "Pemodelan standar industri (ANSI/TIA-942-C, ASHRAE TC 9.9, ISO/IEC 27001), DFD Konteks, skema 12 tabel MySQL, serta user flow & Design System Figma.",
            "simpulan": "Kompetensi analisis dan pemodelan sistem enterprise telah diterapkan menyeluruh dari nol.",
        },
        {
            "num": "02",
            "title": "Pemrograman Framework",
            "code": "IF261208",
            "accent": C["navy"],
            "tint": C["soft_blue"],
            "bukti": "Berhasil membangun aplikasi terpisah (decoupled) menggunakan Laravel 12 Modular (Controller–Service, multi-tenant, lockForUpdate) dan React 18 + TypeScript 5.6.",
            "luaran": "5 klaster DC Ops (18 sub-menu, 2-Tier Sidebar, RackVisualPicker 42U, HlsPlayer lazy-load) yang lulus 11 suite PHPUnit (170 skenario).",
            "simpulan": "Penguasaan arsitektur framework modern fullstack terbukti hingga lolos UAT staging.",
        },
        {
            "num": "03",
            "title": "Pemrograman API",
            "code": "IF261217",
            "accent": C["cyan"],
            "tint": "#ECFEFF",
            "bukti": "Berhasil merancang dan mengamankan kontrak RESTful API JSON (/api/v1/) dengan autentikasi berlapis (OAuth2 Passport, RBAC, X-Organization-Id, X-API-Key IoT).",
            "luaran": "Konsistensi kode status RFC 9110 (200, 422, 409, 401/403) terverifikasi Postman serta sinkronisasi kontrak aktif lintas 4 modul mitra (Core, CRM, Finance, HR).",
            "simpulan": "Kompetensi perancangan, keamanan, dan integrasi API lintas tim telah terimplementasi penuh.",
        },
    ]

    cy, ch, cw, gap = 1.62, 5.36, 3.84, 0.24
    for idx, p in enumerate(pillars):
        px = MARGIN_X + idx * (cw + gap)
        add_rect(
            slide,
            px,
            cy,
            cw,
            ch,
            fill=C["white"],
            line=C["border"],
            line_pt=0.85,
            rounded=True,
            radius=0.08,
        )
        add_rect(slide, px + 0.16, cy, cw - 0.32, 0.06, fill=p["accent"])
        add_icon_badge(slide, px + 0.22, cy + 0.20, 0.42, p["num"], p["accent"], font_size=12.5)
        add_textbox(
            slide,
            px + 0.74,
            cy + 0.16,
            cw - 0.92,
            0.52,
            [
                {
                    "runs": [{"text": p["title"], "size": 13.6, "bold": True, "color": C["navy"]}],
                    "space_after": 1,
                },
                {
                    "runs": [
                        {
                            "text": p["code"],
                            "size": 10.2,
                            "bold": True,
                            "font": FONT_MONO,
                            "color": p["accent"],
                        }
                    ]
                },
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_rect(slide, px + 0.22, cy + 0.80, cw - 0.44, 0.012, fill=C["border"])

        # Bukti Implementasi
        add_textbox(
            slide,
            px + 0.22,
            cy + 0.96,
            cw - 0.44,
            0.22,
            [{"runs": [{"text": "BUKTI IMPLEMENTASI", "size": 8.8, "bold": True, "color": p["accent"]}]}],
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            px + 0.22,
            cy + 1.22,
            cw - 0.44,
            1.36,
            [{"runs": [{"text": p["bukti"], "size": 10.4, "color": C["ink_body"]}], "line_spacing": 1.24}],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

        # Luaran Nyata
        add_textbox(
            slide,
            px + 0.22,
            cy + 2.66,
            cw - 0.44,
            0.22,
            [{"runs": [{"text": "LUARAN NYATA", "size": 8.8, "bold": True, "color": p["accent"]}]}],
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            px + 0.22,
            cy + 2.92,
            cw - 0.44,
            1.30,
            [{"runs": [{"text": p["luaran"], "size": 10.4, "color": C["ink_body"]}], "line_spacing": 1.24}],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

        # Kotak Simpulan Bawah
        add_rect(
            slide,
            px + 0.18,
            cy + 4.28,
            cw - 0.36,
            0.90,
            fill=p["tint"],
            line=C["border"],
            line_pt=0.65,
            rounded=True,
            radius=0.10,
        )
        add_textbox(
            slide,
            px + 0.30,
            cy + 4.35,
            cw - 0.60,
            0.76,
            [
                {
                    "runs": [
                        {"text": "Simpulan: ", "size": 10.0, "bold": True, "color": C["navy"]},
                        {"text": p["simpulan"], "size": 10.0, "color": C["ink_dark"]},
                    ],
                    "line_spacing": 1.20,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Sebagai bentuk pertanggungjawaban akademik dalam program PKL Konversi paket MG220 sebesar "
        "20 SKS, slide ini merangkum bagaimana proyek MSDC ERP membuktikan penguasaan tiga mata "
        "kuliah konversi utama secara nyata. Pertama, pada Analisis Kebutuhan, saya membuktikannya "
        "lewat observasi lima kendala lapangan hingga merumuskan kebutuhan lima klaster berstandar "
        "TIA-942, ASHRAE, dan ISO 27001 lengkap dengan DFD, skema 12 tabel, dan alur desain Figma. "
        "Kedua, pada Pemrograman Framework, saya membuktikannya lewat implementasi penuh arsitektur "
        "decoupled Laravel 12 modular di sisi server dan React 18 TypeScript di sisi antarmuka yang "
        "lulus 170 skenario PHPUnit. Ketiga, pada Pemrograman API, saya membuktikannya lewat "
        "penyusunan kontrak RESTful API berautentikasi OAuth2, RBAC, dan API-Key IoT yang lulus "
        "pengujian Postman serta terhubung langsung dengan empat modul mitra ERP. Berdasarkan seluruh "
        "capaian tersebut, mari kita tarik kesimpulan akhir dan saran pengembangan pada slide berikutnya.",
    )


# ==============================================================================
# SLIDE 15 — P12-Summary (#FFFFFF): Kesimpulan Utama & Saran Pengembangan
# ==============================================================================
def build_slide_15(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Penutup • Kesimpulan & Saran",
        "Kesimpulan Utama & Saran Pengembangan Lanjutan",
        15,
        total_slides,
    )

    cy, ch, cw, gap = 1.42, 5.64, 5.84, 0.32
    lx = MARGIN_X
    rx = lx + cw + gap

    # --- KOLOM KIRI (Navy): Kesimpulan Utama ---
    add_rect(slide, lx, cy, cw, ch, fill=C["navy"], rounded=True, radius=0.08)
    add_rect(slide, lx + 0.20, cy, cw - 0.40, 0.06, fill=C["orange"])
    add_textbox(
        slide,
        lx + 0.26,
        cy + 0.18,
        cw - 0.52,
        0.58,
        [
            {"runs": [{"text": "KESIMPULAN UTAMA", "size": 9.4, "bold": True, "color": C["orange"]}], "space_after": 2},
            {"runs": [{"text": "Menjawab 5 Kendala Awal Ruang Server JTV", "size": 14.0, "bold": True, "color": C["white"]}]},
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    conclusions = [
        (
            "01",
            "Tampilan Lintas Modul Seragam",
            "Design System Figma dan 2-Tier Sidebar membuat tampilan 6 modul ERP yang dikerjakan tim berbeda tetap konsisten dan mudah digunakan.",
        ),
        (
            "02",
            "Lima Klaster Operasional Berjalan Utuh",
            "Mulai dari peta rak 42U, kabel & IP, pemantauan suhu/CCTV, perintah kerja & tagihan, hingga izin tamu QR sekali pakai berjalan di satu sistem.",
        ),
        (
            "03",
            "Aman & Terhubung ke 4 Modul Mitra",
            "Proteksi bentrok rak, tolak hapus kontrak, Anti-SSRF, anti-replay QR, serta kontrak API ke Core, CRM, Finance, dan HR berjalan sinkron.",
        ),
        (
            "04",
            "Teruji & Diterima Mitra Industri",
            "Lulus 11 suite PHPUnit (100%), kontrak Postman, dan 8/8 skenario UAT staging (nilai mitra 93/A) sekaligus memenuhi 3 MK konversi utama.",
        ),
    ]
    for idx, (num, head, desc) in enumerate(conclusions):
        ry = cy + 0.90 + idx * 1.15
        rh = 1.02
        add_rect(slide, lx + 0.24, ry, cw - 0.48, rh, fill=C["navy_card"], line=C["navy_line"], line_pt=0.75, rounded=True, radius=0.10)
        add_icon_badge(slide, lx + 0.38, ry + 0.16, 0.32, num, C["orange"], font_size=9.5)
        add_textbox(
            slide,
            lx + 0.82,
            ry + 0.10,
            cw - 1.20,
            0.84,
            [
                {"runs": [{"text": head, "size": 11.2, "bold": True, "color": C["white"]}], "space_after": 2},
                {"runs": [{"text": desc, "size": 9.4, "color": C["ink_light_soft"]}], "line_spacing": 1.15},
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

    # --- KOLOM KANAN (Putih Aksen Oranye): 4 Saran Pengembangan ---
    add_rect(slide, rx, cy, cw, ch, fill=C["slate50"], line=C["border"], line_pt=0.9, rounded=True, radius=0.08)
    add_rect(slide, rx + 0.20, cy, cw - 0.40, 0.06, fill=C["orange"])
    add_textbox(
        slide,
        rx + 0.26,
        cy + 0.18,
        cw - 0.52,
        0.58,
        [
            {"runs": [{"text": "SARAN PENGEMBANGAN LANJUTAN", "size": 9.4, "bold": True, "color": C["orange"]}], "space_after": 2},
            {"runs": [{"text": "Rekomendasi Bertahap Menuju Produksi Penuh", "size": 13.6, "bold": True, "color": C["navy"]}]},
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    suggestions = [
        (
            "01",
            "Perluasan Sensor IoT ke Seluruh Rak",
            "Saat ini sensor suhu/kelembapan aktif terbaca di satu rak dan rak lain masih dicatat manual untuk pengujian; ke depan perlu dipasang merata di semua rak.",
        ),
        (
            "02",
            "Sambungkan QR ke Pintu Fisik & CCTV Produksi",
            "Hubungkan verifikasi QR pos jaga ke gerbang otomatis (turnstile/RFID) serta pindahkan sumber CCTV uji coba ke kamera operasional penuh.",
        ),
        (
            "03",
            "Pemantauan Daya Listrik Otomatis",
            "Lengkapi pembacaan suhu dengan pemantauan daya listrik (PDU) secara langsung agar perhitungan tagihan pemakaian daya pelanggan makin akurat.",
        ),
        (
            "04",
            "Uji Beban & Pemeliharaan Berkelanjutan",
            "Jalankan uji beban pengguna serentak (load test) sebelum go-live penuh serta tambahkan uji antarmuka otomatis agar pembaruan fitur tetap aman.",
        ),
    ]
    for idx, (num, head, desc) in enumerate(suggestions):
        ry = cy + 0.90 + idx * 1.15
        rh = 1.02
        add_rect(slide, rx + 0.24, ry, cw - 0.48, rh, fill=C["white"], line=C["border"], line_pt=0.8, rounded=True, radius=0.10)
        add_icon_badge(slide, rx + 0.38, ry + 0.16, 0.32, num, C["navy"], font_size=9.5)
        add_textbox(
            slide,
            rx + 0.82,
            ry + 0.10,
            cw - 1.20,
            0.84,
            [
                {"runs": [{"text": head, "size": 11.0, "bold": True, "color": C["navy"]}], "space_after": 2},
                {"runs": [{"text": desc, "size": 9.4, "color": C["ink_body"]}], "line_spacing": 1.15},
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Sebagai penutup dari seluruh pemaparan, ada empat kesimpulan utama yang menjawab kelima "
        "kendala awal di ruang server JTV. Pertama, tampilan lintas enam modul kini seragam lewat "
        "Design System dan 2-Tier Sidebar. Kedua, seluruh lima klaster Data Center Operations "
        "berjalan utuh dalam satu portal. Ketiga, pengaman transaksi, proteksi CCTV, anti-replay "
        "QR, dan integrasi API dengan empat modul mitra berjalan sinkron. Keempat, sistem telah "
        "lulus 100 persen pengujian PHPUnit, kontrak Postman, serta diterima penuh pada 8 dari 8 "
        "skenario UAT staging dengan nilai mitra 93 atau predikat A. Sementara untuk pengembangan ke "
        "depan menuju operasional penuh, ada empat saran membangun sesuai kondisi lapangan saat ini. "
        "Pertama, karena sensor suhu dan kelembapan IoT baru terpasang aktif di satu rak—sementara "
        "rak lain masih dicatat manual untuk pengujian—pemasangan sensor perlu diperluas ke seluruh "
        "rak agar pantauan otomatis merata. Kedua, verifikasi QR pos jaga dapat disambungkan ke "
        "gerbang turnstile atau RFID, serta aliran CCTV uji coba dialihkan ke kamera operasional "
        "penuh. Ketiga, pantauan dapat dilengkapi pembacaan daya listrik PDU otomatis untuk membantu "
        "akurasi tagihan. Keempat, sebelum go-live penuh perlu dilakukan uji beban pengguna serentak "
        "dan uji antarmuka otomatis agar sistem tetap stabil saat dikembangkan lebih lanjut.",
    )


# ==============================================================================
# SLIDE 16 — P12-Closing (#002655): Penutup Khusus "Terima Kasih" (Simetris Slide 01)
# ==============================================================================
def build_slide_16(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["navy"])

    # Kicker kiri atas sejajar sumbu tengah pill 5 logo (identik dengan Slide 01)
    add_textbox(
        slide,
        0.75,
        0.63,
        6.95,
        0.28,
        [
            {
                "runs": [
                    {
                        "text": "SEMINAR HASIL / SIDANG PKL KONVERSI  •  MSDC ENTERPRISE ERP",
                        "size": 10.2,
                        "bold": True,
                        "color": C["orange"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Pill putih 5 logo resmi di pojok kanan atas — koordinat identik Slide 01
    pill_w, pill_h = 4.62, 0.70
    pill_x = SLIDE_W - 0.75 - pill_w
    pill_y = 0.42
    add_rect(slide, pill_x, pill_y, pill_w, pill_h, fill=C["white"], rounded=True, radius=0.22)

    logo_slots = [
        ("PPT-ID-01", 0.48, 0.48, "Logo resmi UPN Veteran Jawa Timur"),
        ("PPT-ID-04", 0.46, 0.48, "Logo resmi Tut Wuri Handayani"),
        ("PPT-ID-05", 0.46, 0.46, "Logo resmi BLU Speed"),
        ("PPT-ID-06", 1.48, 0.44, "Logo resmi Diktisaintek Berdampak"),
    ]
    cur_x = pill_x + 0.18
    for aid, sw, sh, alt in logo_slots:
        ly = pill_y + (pill_h - sh) / 2.0
        add_picture_fit(slide, asset_path(aid), cur_x, ly, sw, sh, alt_text=alt)
        cur_x += sw + 0.15

    add_rect(slide, cur_x + 0.01, pill_y + 0.15, 0.015, pill_h - 0.30, fill=C["img_border"])
    cur_x += 0.17
    jtv_w, jtv_h = 0.56, 0.48
    add_picture_fit(
        slide,
        asset_path("PPT-ID-02"),
        cur_x,
        pill_y + (pill_h - jtv_h) / 2.0,
        jtv_w,
        jtv_h,
        alt_text="Logo resmi PT Jawa Pos Media Televisi (JTV)",
    )

    # Garis aksen oranye & Tajuk Utama "Terima Kasih"
    add_rect(slide, 0.75, 2.15, 0.80, 0.065, fill=C["orange"])
    add_textbox(
        slide,
        0.75,
        2.38,
        11.83,
        1.15,
        [
            {
                "runs": [
                    {
                        "text": "Terima Kasih",
                        "size": 52.0,
                        "bold": True,
                        "color": C["white"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Subjudul hangat
    add_textbox(
        slide,
        0.75,
        3.62,
        10.50,
        0.90,
        [
            {
                "runs": [
                    {
                        "text": "Mohon masukan dan arahan dari Bapak/Ibu Dosen Penguji & Pembimbing.\nSiap untuk sesi tanya jawab dan demonstrasi langsung sistem.",
                        "size": 16.5,
                        "color": C["ink_light_sub"],
                    }
                ],
                "line_spacing": 1.38,
            }
        ],
        valign=MSO_ANCHOR.TOP,
        margin=(0, 0, 0, 0),
    )

    # Garis pemisah horizontal halus
    add_rect(slide, 0.75, 5.42, 11.833, 0.015, fill=C["navy_line"])

    # Kartu Identitas Rapi Bawah (#0A366C)
    add_rect(
        slide,
        0.75,
        5.68,
        11.833,
        1.14,
        fill=C["navy_card"],
        line=C["navy_line"],
        line_pt=0.85,
        rounded=True,
        radius=0.14,
    )
    add_textbox(
        slide,
        1.05,
        5.82,
        7.40,
        0.86,
        [
            {
                "runs": [
                    {"text": "Muhammad Akmal Firmansyah  ", "size": 16.0, "bold": True, "color": C["white"]},
                    {"text": "(24081010291)", "size": 13.0, "bold": True, "font": FONT_MONO, "color": C["orange"]},
                ],
                "space_after": 4,
            },
            {
                "runs": [
                    {
                        "text": 'Program Studi Informatika • Fakultas Ilmu Komputer • UPN "Veteran" Jawa Timur',
                        "size": 11.0,
                        "color": C["ink_light_sub"],
                    }
                ]
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        8.60,
        5.82,
        3.68,
        0.86,
        [
            {
                "runs": [{"text": "Unit IT Direktorat Teknik", "size": 11.5, "bold": True, "color": C["white"]}],
                "align": PP_ALIGN.RIGHT,
                "space_after": 4,
            },
            {
                "runs": [
                    {
                        "text": "PT Jawa Pos Media Televisi (JTV)",
                        "size": 11.0,
                        "color": C["ink_light_sub"],
                    }
                ],
                "align": PP_ALIGN.RIGHT,
            },
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    add_speaker_notes(
        slide,
        "Demikian pemaparan hasil Praktik Kerja Lapangan Konversi saya di PT Jawa Pos Media Televisi "
        "(JTV). Terima kasih banyak atas perhatian Bapak dan Ibu Dosen Penguji serta Pembimbing. "
        "Saya siap menjawab pertanyaan teknis maupun menjalankan demonstrasi langsung aplikasi MSDC "
        "ERP pada lingkungan staging apabila diperlukan. Terima kasih.",
    )


# ==============================================================================
# REGISTRY SLIDE MODULAR (Gelombang 1: 01-06; Gelombang 2A: 07-11; 2B: 12-16)
# ==============================================================================
SLIDE_BUILDERS = [
    build_slide_01,
    build_slide_02,
    build_slide_03,
    build_slide_04,
    build_slide_05,
    build_slide_06,
    build_slide_07,
    build_slide_08,
    build_slide_09,
    build_slide_10,
    build_slide_11,
    build_slide_12,
    build_slide_13,
    build_slide_14,
    build_slide_15,
    build_slide_16,
]


def build_deck(output_path: Path) -> Path:
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    prs.core_properties.title = (
        "Rekayasa Modul Data Center Operations Terintegrasi Berbasis Modular Architecture dan RESTful API pada Sistem ERP MSDC — PT JTV"
    )
    prs.core_properties.author = "Muhammad Akmal Firmansyah (24081010291)"
    prs.core_properties.subject = "Sidang PKL Konversi — Informatika UPN Veteran Jawa Timur"

    total = len(SLIDE_BUILDERS)
    for builder in SLIDE_BUILDERS:
        builder(prs, total)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(output_path))
    print(
        f"[OK] Generated {output_path} | Slides: {len(prs.slides)} | "
        f"Canvas: {SLIDE_W}x{SLIDE_H} in | Style: Minimalist Corporate-Academic"
    )
    return output_path


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Build Presentasi Sidang MSDC Enterprise ERP (Gaya Minimalis)"
    )
    parser.add_argument(
        "--output",
        default="Presentasi-Sidang-MSDC-Akmal.pptx",
        help="Nama/jalur file output .pptx relatif terhadap 06-pptx/",
    )
    args = parser.parse_args()
    out_file = (BASE_DIR / args.output).resolve()
    build_deck(out_file)


if __name__ == "__main__":
    main()
