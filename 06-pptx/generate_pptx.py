#!/usr/bin/env python3
"""
Minimalist Corporate-Academic PowerPoint Builder — Presentasi Sidang PKL Konversi
MSDC Enterprise ERP — PT Jawa Pos Media Televisi (JTV) Surabaya
Pemilik: Muhammad Akmal Firmansyah (NPM 24081010291)

Gaya visual: Minimalis bersih mengacu TEMPLATE-ANALYSIS.md (tanpa ornamen setengah lingkaran/kubah).
Gelombang 1: Slide 01 s.d. Slide 05 (modular, siap ditambah Slide 06-13 pada Gelombang 2).
Kanvas: 13.333 x 7.500 in (16:9 standar).
"""

from __future__ import annotations

import argparse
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
    "PPT-FIG-02": "../01-laporan-magang/gambar/02-uiux-figma/FIG-02.png",
    "PPT-FIG-03": "../01-laporan-magang/gambar/02-uiux-figma/FIG-03.png",
    "PPT-FIG-04": "../01-laporan-magang/gambar/02-uiux-figma/FIG-04.png",
    "PPT-SYS-01": "../01-laporan-magang/gambar/03-dc-ops/00-dfd-konteks-dc-ops.png",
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
    pic = slide.shapes.add_picture(str(img_path), Inches(dx), Inches(dy), Inches(dw), Inches(dh))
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

    # Kicker oranye kiri atas
    add_textbox(
        slide,
        0.75,
        0.58,
        9.20,
        0.28,
        [
            {
                "runs": [
                    {
                        "text": 'SEMINAR HASIL / SIDANG PKL KONVERSI  •  INFORMATIKA UPN "VETERAN" JAWA TIMUR',
                        "size": 11.0,
                        "bold": True,
                        "color": C["orange"],
                    }
                ]
            }
        ],
        valign=MSO_ANCHOR.MIDDLE,
        margin=(0, 0, 0, 0),
    )

    # Lencana putih minimalis kanan atas untuk Logo UPN & Logo JTV (tanpa lingkaran raksasa)
    logo_box_x, logo_box_y, logo_box_w, logo_box_h = 10.68, 0.44, 1.90, 0.72
    add_rect(
        slide,
        logo_box_x,
        logo_box_y,
        logo_box_w,
        logo_box_h,
        fill=C["white"],
        rounded=True,
        radius=0.16,
    )
    add_picture_fit(
        slide,
        asset_path("PPT-ID-01"),
        logo_box_x + 0.14,
        logo_box_y + 0.08,
        0.72,
        0.56,
        alt_text="Logo resmi UPN Veteran Jawa Timur",
    )
    add_rect(
        slide,
        logo_box_x + 0.94,
        logo_box_y + 0.14,
        0.015,
        0.44,
        fill=C["border"],
    )
    add_picture_fit(
        slide,
        asset_path("PPT-ID-02"),
        logo_box_x + 1.04,
        logo_box_y + 0.08,
        0.74,
        0.56,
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
                        "text": "Rancang Bangun Ekosistem Enterprise ERP\nData Center (MSDC) Berbasis Arsitektur Modular\nLaravel dan React",
                        "size": 31.0,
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

    # Subjudul institusi mitra & PKS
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
                        "text": "Pada PT Jawa Pos Media Televisi (JTV) Surabaya   •   ",
                        "size": 15.0,
                        "color": C["ink_light_sub"],
                    },
                    {
                        "text": "No. PKS: 015/UN63.7/PKS/2024",
                        "size": 14.0,
                        "font": FONT_MONO,
                        "color": C["ink_light_soft"],
                    },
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
                        "text": "Fullstack Developer  •  Unit IT Direktorat Teknik JTV  •  Senin, 14 Desember 2026",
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
        "dengan judul Rancang Bangun Ekosistem Enterprise ERP Data Center (MSDC) Berbasis Arsitektur "
        "Modular Laravel dan React.",
    )


# ==============================================================================
# SLIDE 02 — Grid 2x2: Profil Mitra & Batas Peran Proyek (bg: #FFFFFF)
# ==============================================================================
def build_slide_02(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Konteks Penempatan & Ruang Lingkup",
        "Profil Mitra & Batas Peran Proyek",
        2,
        total_slides,
    )

    cards = [
        {
            "x": 0.667,
            "y": 1.88,
            "fill": C["slate50"],
            "badge": "JTV",
            "badge_fill": C["orange"],
            "title": "Mitra JTV & Pembangunan Sistem Baru",
            "title_color": C["navy"],
            "paragraphs": [
                {
                    "runs": [
                        {
                            "text": "Unit IT Direktorat Teknik PT JTV (Graha Pena) — ",
                            "size": 12.6,
                            "color": C["ink_body"],
                        },
                        {
                            "text": "membangun sistem baru terpadu (ERP MSDC)",
                            "size": 12.6,
                            "bold": True,
                            "color": C["ink_dark"],
                        },
                        {
                            "text": " dari nol untuk menggantikan pencatatan manual ruang peladen yang terpisah.",
                            "size": 12.6,
                            "color": C["ink_body"],
                        },
                    ],
                    "line_spacing": 1.24,
                }
            ],
        },
        {
            "x": 6.854,
            "y": 1.88,
            "fill": C["soft_blue"],
            "badge": "3MK",
            "badge_fill": C["navy"],
            "title": "Fokus Utama (Konversi 3 MK Teknis)",
            "title_color": C["navy"],
            "paragraphs": [
                {
                    "runs": [
                        {"text": "▪ Analisis Kebutuhan: ", "size": 12.0, "bold": True, "color": C["navy"]},
                        {"text": "5 klaster DC Ops, DFD Konteks, & 12 tabel.", "size": 12.0, "color": C["ink_dark"]},
                    ],
                    "space_after": 3,
                    "line_spacing": 1.15,
                },
                {
                    "runs": [
                        {"text": "▪ Pemrograman Framework: ", "size": 12.0, "bold": True, "color": C["navy"]},
                        {"text": "Laravel 12 modular, React 18/TS 5.6, & Figma.", "size": 12.0, "color": C["ink_dark"]},
                    ],
                    "space_after": 3,
                    "line_spacing": 1.15,
                },
                {
                    "runs": [
                        {"text": "▪ Pemrograman API: ", "size": 12.0, "bold": True, "color": C["navy"]},
                        {"text": "Kontrak RESTful JSON, OAuth2, & testing API.", "size": 12.0, "color": C["ink_dark"]},
                    ],
                    "line_spacing": 1.15,
                },
            ],
        },
        {
            "x": 0.667,
            "y": 4.24,
            "fill": C["slate50"],
            "badge": "HYB",
            "badge_fill": C["orange"],
            "title": "Skema Hibrida (Senin – Jumat)",
            "title_color": C["navy"],
            "paragraphs": [
                {
                    "runs": [
                        {"text": "Pelaksanaan hingga ", "size": 12.6, "color": C["ink_body"]},
                        {"text": "Senin, 14 Desember 2026", "size": 12.6, "bold": True, "color": C["navy"]},
                        {
                            "text": " dengan hari kerja Senin–Jumat secara hibrida (kombinasi WFO di Graha Pena Surabaya dan WFA).",
                            "size": 12.6,
                            "color": C["ink_body"],
                        },
                    ],
                    "line_spacing": 1.24,
                }
            ],
        },
        {
            "x": 6.854,
            "y": 4.24,
            "fill": C["warm_tint"],
            "badge": "API",
            "badge_fill": C["orange"],
            "title": "Lingkup Fullstack & Batas Kolaborasi",
            "title_color": C["warm_ink"],
            "paragraphs": [
                {
                    "runs": [
                        {
                            "text": "Membangun penuh modul DC Ops (Laravel 12 + React 18), kontrak & testing API (PHPUnit 11 suite, Postman 200/422/409), serta integrasi 4 modul mitra; modul tim lain di luar cakupan.",
                            "size": 12.4,
                            "color": C["ink_body"],
                        }
                    ],
                    "line_spacing": 1.22,
                }
            ],
        },
    ]

    cw, ch = 5.812, 2.08
    for c in cards:
        add_rect(slide, c["x"], c["y"], cw, ch, fill=c["fill"], rounded=True, radius=0.09)
        add_icon_badge(
            slide, c["x"] + 0.28, c["y"] + 0.26, 0.36, c["badge"], c["badge_fill"], font_size=9.2
        )
        add_textbox(
            slide,
            c["x"] + 0.76,
            c["y"] + 0.25,
            cw - 1.02,
            0.38,
            [
                {
                    "runs": [
                        {
                            "text": c["title"],
                            "size": 15.2,
                            "bold": True,
                            "color": c["title_color"],
                        }
                    ]
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            c["x"] + 0.28,
            c["y"] + 0.74,
            cw - 0.54,
            1.22,
            c["paragraphs"],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Saya ditempatkan di Unit IT Direktorat Teknik PT JTV Graha Pena Surabaya hingga Senin, "
        "14 Desember 2026 dengan hari kerja Senin sampai Jumat secara hibrida, bergantian antara WFO "
        "di kantor dan WFA. Kebutuhan proyek di sini adalah membangun sistem ERP MSDC baru dari awal "
        "guna menggantikan pencatatan manual ruang peladen yang terpisah. Peran fullstack saya selaras "
        "dengan tiga mata kuliah teknis konversi: Analisis Kebutuhan pada 5 klaster DC Ops, Pemrograman "
        "Framework menggunakan Laravel 12 modular dan React 18 TypeScript beserta Design System Figma, "
        "serta Pemrograman API mencakup perancangan kontrak RESTful JSON, pengujian PHPUnit dan Postman, "
        "serta integrasi lintas 4 modul mitra.",
    )


# ==============================================================================
# SLIDE 03 — Grid 3-Atas + 2-Bawah Terpusat: 5 Persoalan Eksisting -> Solusi
# ==============================================================================
def build_slide_03(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])

    # Header minimalis konsisten (judul aksi 21.5 pt agar tegas 1 baris + subjudul 1 baris)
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
                        "text": "LATAR BELAKANG & AKAR MASALAH",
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
                        "text": "5 Persoalan Operasional Eksisting yang Mendorong Pembangunan MSDC ERP dari Awal",
                        "size": 21.0,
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
                        "text": "Menggantikan pencatatan manual terpisah menuju sistem terintegrasi yang efisien, akurat, dan siap audit.",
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
    top_w, top_gap, card_h = 3.82, 0.27, 2.58
    top_y = 1.66
    bot_w, bot_gap = 4.95, 0.36
    bot_start_x = MARGIN_X + (CONTENT_W - (2 * bot_w + bot_gap)) / 2.0
    bot_y = 4.48

    cards = [
        {
            "x": MARGIN_X,
            "y": top_y,
            "w": top_w,
            "num": "01",
            "title": "Konflik Kapasitas Rak 42U",
            "problem": "Lembar kerja lepas rawan double-booking slot U1–U42 & hapus aset terikat kontrak.",
            "solution": "Peta elevasi 42U, kunci atomik lockForUpdate(), & Delete Guard HTTP 409.",
        },
        {
            "x": MARGIN_X + (top_w + top_gap),
            "y": top_y,
            "w": top_w,
            "num": "02",
            "title": "Fragmentasi Kabel & IPAM",
            "problem": "Catatan perangkat, Cross-Connect, OTB, & IP terpisah memicu ghost cables.",
            "solution": "Katalog 5 entitas terpadu, validasi MAC/IP, & Allocation Guard HTTP 409.",
        },
        {
            "x": MARGIN_X + 2 * (top_w + top_gap),
            "y": top_y,
            "w": top_w,
            "num": "03",
            "title": "Blind Spot Termal & CCTV",
            "problem": "Cek suhu manual tanpa batas bawah & tayangan CCTV terpisah dari NOC.",
            "solution": "Dasbor dual-bounds ASHRAE TC 9.9 & pemutar CCTV HLS Anti-SSRF.",
        },
        {
            "x": bot_start_x,
            "y": bot_y,
            "w": bot_w,
            "num": "04",
            "title": "Selisih Tagihan & Administrasi",
            "problem": "Durasi Remote Hands luput tercatat & berita acara kertas rawan tercecer.",
            "solution": "Tiket SLA, Work Order terhubung CRM, Usage Billing ke Finance, & Surat DC QR.",
        },
        {
            "x": bot_start_x + bot_w + bot_gap,
            "y": bot_y,
            "w": bot_w,
            "num": "05",
            "title": "Celah Akses Fisik & UI Tak Seragam",
            "problem": "Buku tamu/QR statis rentan replay attack & 6 modul ERP belum seragam.",
            "solution": "Visitor Pass ISO 27001 6 lapis anti-replay, Design System, & 2-Tier Sidebar.",
        },
    ]

    for c in cards:
        cx, cy, cw = c["x"], c["y"], c["w"]
        # Kartu putih bersih berbingkai halus #E2E8F0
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
        # Lencana nomor oranye + judul masalah Navy
        add_icon_badge(slide, cx + 0.22, cy + 0.20, 0.34, c["num"], C["orange"], font_size=10.5)
        add_textbox(
            slide,
            cx + 0.66,
            cy + 0.17,
            cw - 0.84,
            0.40,
            [
                {
                    "runs": [
                        {
                            "text": c["title"],
                            "size": 13.8,
                            "bold": True,
                            "color": C["navy"],
                        }
                    ]
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

        # Kondisi awal (masalah sebelum sistem dibangun)
        add_textbox(
            slide,
            cx + 0.22,
            cy + 0.66,
            cw - 0.44,
            0.76,
            [
                {
                    "runs": [
                        {
                            "text": c["problem"],
                            "size": 11.8,
                            "color": C["ink_body"],
                        }
                    ],
                    "line_spacing": 1.18,
                }
            ],
            valign=MSO_ANCHOR.TOP,
            margin=(0, 0, 0, 0),
        )

        # Pemisah tipis + strip solusi lembut #F0F4F8
        add_rect(slide, cx + 0.22, cy + 1.48, cw - 0.44, 0.015, fill=C["border"])
        add_rect(
            slide,
            cx + 0.20,
            cy + 1.58,
            cw - 0.40,
            0.84,
            fill=C["soft_blue"],
            rounded=True,
            radius=0.14,
        )
        add_textbox(
            slide,
            cx + 0.32,
            cy + 1.63,
            cw - 0.64,
            0.74,
            [
                {
                    "runs": [
                        {
                            "text": "→ Solusi: ",
                            "size": 11.6,
                            "bold": True,
                            "color": C["orange"],
                        },
                        {
                            "text": c["solution"],
                            "size": 11.6,
                            "bold": True,
                            "color": C["navy"],
                        },
                    ],
                    "line_spacing": 1.18,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

    add_speaker_notes(
        slide,
        "Sebelum proyek PKL ini berjalan, operasional ruang peladen MSDC JTV belum memiliki DCIM maupun "
        "ERP terintegrasi—aktivitas harian masih bertumpu pada lembar kerja lepas, pesan instan, dan buku "
        "tamu kertas. Kondisi tersebut memunculkan lima persoalan struktural: konflik slot rak 42U, "
        "fragmentasi kabel dan IPAM, blind spot pemantauan suhu ASHRAE serta CCTV, selisih tagihan Remote "
        "Hands dan berita acara kertas, hingga celah replay attack pada QR statis dan ketidakselarasan "
        "antarmuka lintas tim. Karena itulah sistem ini dibangun dari awal (greenfield) agar setiap celah "
        "terjawab tuntas secara efisien, akurat, dan siap audit melalui lima klaster Data Center Operations "
        "serta Design System bersama.",
    )


# ==============================================================================
# SLIDE 04 — Kiri 3 Blok Ringkas + Kanan Galeri 3 Gambar: Fondasi UI/UX Figma
# ==============================================================================
def build_slide_04(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["white"])
    add_content_header(
        slide,
        "Fondasi UI/UX Figma",
        "Design System & Navigasi Global 2-Tier Sidebar",
        4,
        total_slides,
    )

    # --- KOLOM KIRI: 3 Kartu Pilar Ringkas (x=0.667, w=4.35, y=1.44..6.98) ---
    lx, lw, lh, lgap = 0.667, 4.35, 1.72, 0.20

    # Kartu 1: Token Warna Korporat JTV (dengan 3 swatch warna ala Slide 4 template baru)
    y1 = 1.44
    add_rect(slide, lx, y1, lw, lh, fill=C["slate50"], rounded=True, radius=0.09)
    add_rect(slide, lx + 0.24, y1 + 0.22, 0.34, 0.34, fill=C["navy"], rounded=True, radius=0.22)
    add_rect(slide, lx + 0.66, y1 + 0.22, 0.34, 0.34, fill=C["orange"], rounded=True, radius=0.22)
    add_rect(slide, lx + 1.08, y1 + 0.22, 0.34, 0.34, fill=C["cyan"], rounded=True, radius=0.22)
    add_textbox(
        slide,
        lx + 0.24,
        y1 + 0.66,
        lw - 0.48,
        0.30,
        [{"runs": [{"text": "Token Warna Korporat JTV", "size": 15.0, "bold": True, "color": C["navy"]}]}],
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        lx + 0.24,
        y1 + 0.98,
        lw - 0.48,
        0.64,
        [
            {
                "runs": [
                    {
                        "text": "Palet inti JTV (#002655, #FF6C00) plus 7 gradasi pembeda modul ERP dan token status semantik.",
                        "size": 12.2,
                        "color": C["ink_body"],
                    }
                ],
                "line_spacing": 1.20,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    # Kartu 2: Tipografi Inter & Poppins + Pustaka Komponen (ikon "Aa")
    y2 = y1 + lh + lgap
    add_rect(slide, lx, y2, lw, lh, fill=C["slate50"], rounded=True, radius=0.09)
    add_icon_badge(slide, lx + 0.24, y2 + 0.22, 0.38, "Aa", C["navy"], font_size=12.5, font_name=FONT_MAIN)
    add_textbox(
        slide,
        lx + 0.24,
        y2 + 0.66,
        lw - 0.48,
        0.30,
        [{"runs": [{"text": "Tipografi & Pustaka Komponen", "size": 15.0, "bold": True, "color": C["navy"]}]}],
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        lx + 0.24,
        y2 + 0.98,
        lw - 0.48,
        0.64,
        [
            {
                "runs": [
                    {
                        "text": "Inter untuk judul/angka KPI, Poppins untuk tabel & formulir, plus kartu, tabel berpaginasi, dan modal standar.",
                        "size": 12.2,
                        "color": C["ink_body"],
                    }
                ],
                "line_spacing": 1.20,
            }
        ],
        margin=(0, 0, 0, 0),
    )

    # Kartu 3: Navigasi 2-Tier Sidebar RBAC (ikon garis menu oranye)
    y3 = y2 + lh + lgap
    add_rect(slide, lx, y3, lw, lh, fill=C["slate50"], rounded=True, radius=0.09)
    add_icon_badge(slide, lx + 0.24, y3 + 0.22, 0.38, "≡", C["orange"], font_size=15.0, font_name=FONT_MAIN)
    add_textbox(
        slide,
        lx + 0.24,
        y3 + 0.66,
        lw - 0.48,
        0.30,
        [{"runs": [{"text": "Navigasi 2-Tier Sidebar RBAC", "size": 15.0, "bold": True, "color": C["navy"]}]}],
        margin=(0, 0, 0, 0),
    )
    add_textbox(
        slide,
        lx + 0.24,
        y3 + 0.98,
        lw - 0.48,
        0.64,
        [
            {
                "runs": [
                    {
                        "text": "Tier 1 memuat 6 modul ERP (visible_sections); Tier 2 memuat 18 menu DC Ops tersaring hasPermission().",
                        "size": 12.2,
                        "color": C["ink_body"],
                    }
                ],
                "line_spacing": 1.20,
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
        [{"runs": [{"text": "FIG-02 — Palet JTV & Tipografi", "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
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
        [{"runs": [{"text": "FIG-03 — Pustaka Komponen Standar Pakai Ulang", "size": 9.5, "color": C["ink_muted"]}], "align": PP_ALIGN.CENTER}],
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
                        "text": "FIG-04 — 13 Varian Status Aktif Navigasi Global 2-Tier Sidebar (src/app/Sidebar.tsx)",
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
        "Sebelum penulisan kode, saya menyusun Design System berbasis pendekatan Design-First di Figma. "
        "Palet warna korporat JTV dipadukan dengan tipografi Inter dan Poppins serta pustaka komponen "
        "standar pakai ulang. Untuk mencegah sidebar penuh pada portal bermodul banyak, saya merancang "
        "pola 2-Tier Sidebar yang memisahkan 6 modul di Tier 1 dari 18 sub-menu DC Ops di Tier 2 dengan "
        "penyaringan hak akses RBAC otomatis.",
    )


# ==============================================================================
# SLIDE 05 — KPI Strip + 3 Lapisan + DFD Konteks: Arsitektur Fullstack Decoupled
# ==============================================================================
def build_slide_05(prs: Presentation, total_slides: int) -> None:
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, C["slate50"])
    add_content_header(
        slide,
        "Arsitektur Perangkat Lunak",
        "Arsitektur Fullstack Decoupled Laravel 12 & React 18",
        5,
        total_slides,
    )

    # Strip KPI Navy Penuh (ala Slide 5 template baru: 12.0 x 0.96 in)
    strip_y, strip_h = 1.38, 0.96
    add_rect(slide, MARGIN_X, strip_y, CONTENT_W, strip_h, fill=C["navy"], rounded=True, radius=0.14)

    kpis = [
        ("5", "Klaster DC Ops", C["orange"]),
        ("12", "Tabel Inti dc_*", C["white"]),
        ("18", "Sub-Menu Tier 2", C["white"]),
        ("4", "Modul Mitra Aktif", C["orange"]),
    ]
    col_w = CONTENT_W / 4.0
    for idx, (val, lbl, clr) in enumerate(kpis):
        kx = MARGIN_X + idx * col_w
        add_textbox(
            slide,
            kx,
            strip_y + 0.08,
            col_w,
            0.52,
            [
                {
                    "runs": [
                        {
                            "text": val,
                            "size": 30.0,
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
            strip_y + 0.60,
            col_w,
            0.26,
            [
                {
                    "runs": [
                        {
                            "text": lbl,
                            "size": 11.0,
                            "color": C["ink_light_soft"],
                        }
                    ],
                    "align": PP_ALIGN.CENTER,
                }
            ],
            valign=MSO_ANCHOR.MIDDLE,
            margin=(0, 0, 0, 0),
        )

    # 3 Kartu Lapisan Arsitektur Sejajar (y=2.50..4.02, h=1.52)
    layers = [
        {
            "title": "Lapisan 1: Frontend SPA",
            "tech": "React 18.3 · TypeScript 5.6 · Vite 5.4",
            "desc": "Tailwind CSS, TanStack Query v5, & Axios terpusat (injeksi otomatis Bearer + X-Organization-Id).",
        },
        {
            "title": "Lapisan 2: Backend Modular",
            "tech": "Laravel 12 (v12.64) · PHP 8.4",
            "desc": "nwidart/laravel-modules pada Modules/DataCenterOps/, Controller tipis–Service Layer, & kontrak RFC 9110.",
        },
        {
            "title": "Lapisan 3: Data & Keamanan",
            "tech": "MySQL · OAuth2 · lockForUpdate()",
            "desc": "12 tabel inti dc_*, isolasi ScopesOrganization, proteksi Anti-SSRF CCTV, & pipa 6 lapis Anti-Replay.",
        },
    ]

    ly, lh = 2.50, 1.50
    lw, lgap = 3.82, 0.27
    for idx, lay in enumerate(layers):
        lx = MARGIN_X + idx * (lw + lgap)
        add_rect(
            slide,
            lx,
            ly,
            lw,
            lh,
            fill=C["white"],
            line=C["border"],
            line_pt=0.75,
            rounded=True,
            radius=0.09,
        )
        add_textbox(
            slide,
            lx + 0.22,
            ly + 0.16,
            lw - 0.44,
            0.30,
            [{"runs": [{"text": lay["title"], "size": 14.5, "bold": True, "color": C["navy"]}]}],
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            lx + 0.22,
            ly + 0.48,
            lw - 0.44,
            0.24,
            [
                {
                    "runs": [
                        {
                            "text": lay["tech"],
                            "size": 10.2,
                            "bold": True,
                            "font": FONT_MONO,
                            "color": C["orange"],
                        }
                    ]
                }
            ],
            margin=(0, 0, 0, 0),
        )
        add_textbox(
            slide,
            lx + 0.22,
            ly + 0.76,
            lw - 0.44,
            0.66,
            [
                {
                    "runs": [
                        {
                            "text": lay["desc"],
                            "size": 11.6,
                            "color": C["ink_body"],
                        }
                    ],
                    "line_spacing": 1.18,
                }
            ],
            margin=(0, 0, 0, 0),
        )

    # Diagram DFD Konteks Besar & Tajam di Bawah (y=4.16..6.96, w=12.0)
    dfd_y, dfd_h = 4.16, 2.80
    add_picture_fit(
        slide,
        asset_path("PPT-SYS-01"),
        MARGIN_X,
        dfd_y,
        CONTENT_W,
        dfd_h,
        pad=0.08,
        frame_fill=C["white"],
        border_color=C["img_border"],
        border_pt=1.0,
        rounded_frame=True,
        alt_text="Diagram Alir Data Konteks (DFD Level 0) Modul Data Center Operations",
    )
    add_textbox(
        slide,
        MARGIN_X,
        dfd_y + dfd_h + 0.05,
        CONTENT_W,
        0.22,
        [
            {
                "runs": [
                    {
                        "text": "Gambar 3.2 — Diagram Alir Data Konteks (DFD Level 0): Interaksi 3 Aktor Internal & 3 Subsistem Eksternal",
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
        "Sistem dibangun secara decoupled pada dua repositori terpisah: frontend SPA React 18 "
        "TypeScript 5.6 dan backend Laravel 12 modular di atas PHP 8.4 dengan 12 tabel inti MySQL. "
        "Seperti terlihat pada DFD Konteks di bawah, seluruh komunikasi antaraktor internal—Satpam, "
        "Teknisi NOC, dan Manajer—maupun entitas eksternal seperti pengunjung, CRM, Finance, sensor IoT, "
        "dan MediaMTX berjalan melalui kontrak API terautentikasi dan terkunci secara transaksional.",
    )


# ==============================================================================
# REGISTRY SLIDE MODULAR (Gelombang 1: 01-05; Gelombang 2: 06-13 menyusul)
# ==============================================================================
SLIDE_BUILDERS = [
    build_slide_01,
    build_slide_02,
    build_slide_03,
    build_slide_04,
    build_slide_05,
]


def build_deck(output_path: Path) -> Path:
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    prs.core_properties.title = (
        "Rancang Bangun Ekosistem Enterprise ERP Data Center (MSDC) — PT JTV"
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
