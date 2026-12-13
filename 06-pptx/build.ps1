<#
.SYNOPSIS
    Build & Visual QA Orchestrator untuk Presentasi Sidang MSDC Enterprise ERP (06-pptx).
.DESCRIPTION
    Menjalankan generate_pptx.py -> ekspor PDF via Microsoft PowerPoint COM
    (aman tanpa menutup jendela PowerPoint pengguna yang sedang terbuka; fallback LibreOffice)
    -> render slide-01.png .. slide-NN.png via PyMuPDF di preview/.
.EXAMPLE
    .\build.ps1
    .\build.ps1 -Mode check
    .\build.ps1 -Mode build
    .\build.ps1 -Mode qa
#>
[CmdletBinding()]
param(
    [ValidateSet("all", "build", "qa", "check")]
    [string]$Mode = "all",
    [string]$OutputName = "Presentasi-Sidang-MSDC-Akmal.pptx",
    [int]$Dpi = 180
)

$ErrorActionPreference = "Stop"
$env:PYTHONUTF8 = "1"

$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$GeneratorPy = Join-Path $ScriptDir "generate_pptx.py"
$OutputPptx = Join-Path $ScriptDir $OutputName
$PreviewDir = Join-Path $ScriptDir "preview"
$BaseStem = [System.IO.Path]::GetFileNameWithoutExtension($OutputName)
$PreviewPdf = Join-Path $PreviewDir "$BaseStem.pdf"

function Test-Toolchain {
    Write-Host "=== Audit Toolchain 06-pptx ===" -ForegroundColor Cyan
    python --version
    python -c "import pptx, PIL, pymupdf; print('OK -> python-pptx:', pptx.__version__, '| Pillow:', PIL.__version__, '| PyMuPDF:', pymupdf.__version__)"
    if ($LASTEXITCODE -ne 0) {
        throw "Dependensi Python (python-pptx / Pillow / pymupdf) belum siap."
    }

    try {
        $pp = New-Object -ComObject PowerPoint.Application
        $ver = $pp.Version
        if ($pp.Presentations.Count -eq 0) { $pp.Quit() }
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($pp) | Out-Null
        Write-Host "OK -> Microsoft PowerPoint COM Version $ver" -ForegroundColor Green
    }
    catch {
        Write-Warning "PowerPoint COM tidak tersedia: $($_.Exception.Message)"
    }
}

function Invoke-BuildPptx {
    Write-Host "[1/3] Membangun PPTX ($OutputName)..." -ForegroundColor Blue
    python $GeneratorPy --output $OutputName
    if ($LASTEXITCODE -ne 0) {
        throw "Eksekusi generate_pptx.py gagal (exit code $LASTEXITCODE)."
    }
    if (-not (Test-Path $OutputPptx)) {
        throw "Berkas output PPTX tidak terbentuk di $OutputPptx"
    }
}

function Invoke-ExportPreview {
    if (-not (Test-Path $OutputPptx)) {
        throw "Berkas PPTX tidak ditemukan: $OutputPptx"
    }
    if (-not (Test-Path $PreviewDir)) {
        New-Item -ItemType Directory -Path $PreviewDir -Force | Out-Null
    }

    Get-ChildItem -Path $PreviewDir -Filter "slide-*.png" -ErrorAction SilentlyContinue | Remove-Item -Force

    Write-Host "[2/3] Mengekspor PPTX -> PDF ($PreviewPdf)..." -ForegroundColor Blue
    $exported = $false
    try {
        $pp = New-Object -ComObject PowerPoint.Application
        $hadOpen = ($pp.Presentations.Count -gt 0)
        try {
            $pres = $pp.Presentations.Open($OutputPptx, $true, $true, $false)
            # 32 = ppSaveAsPDF
            $pres.SaveAs($PreviewPdf, 32)
            $pres.Close()
            $exported = $true
            Write-Host "      [OK] Ekspor PDF via PowerPoint COM berhasil." -ForegroundColor Green
        }
        finally {
            if (-not $hadOpen -and $pp.Presentations.Count -eq 0) {
                $pp.Quit()
            }
            [System.Runtime.Interopservices.Marshal]::ReleaseComObject($pp) | Out-Null
            [System.GC]::Collect()
            [System.GC]::WaitForPendingFinalizers()
        }
    }
    catch {
        Write-Warning "PowerPoint COM gagal ($($_.Exception.Message)); mencoba fallback LibreOffice..."
        $soffice = Get-Command "soffice" -ErrorAction SilentlyContinue
        if (-not $soffice) {
            throw "PowerPoint COM gagal dan LibreOffice (soffice) tidak tersedia."
        }
        & $soffice.Source --headless --convert-to pdf --outdir $PreviewDir $OutputPptx
        if ($LASTEXITCODE -ne 0) {
            throw "Konversi LibreOffice PDF gagal."
        }
        $exported = $true
    }

    if (-not $exported -or -not (Test-Path $PreviewPdf)) {
        throw "Ekspor PDF pratinjau gagal menghasilkan $PreviewPdf"
    }

    Write-Host "[3/3] Merender PDF -> PNG ($Dpi DPI) di $PreviewDir..." -ForegroundColor Blue
    $pyRender = @"
import os, sys, pymupdf
pdf_path, out_dir, dpi = sys.argv[1], sys.argv[2], int(sys.argv[3])
doc = pymupdf.open(pdf_path)
for i, page in enumerate(doc, 1):
    pix = page.get_pixmap(dpi=dpi)
    out_png = os.path.join(out_dir, f"slide-{i:02d}.png")
    pix.save(out_png)
    print(f"      [PNG] {out_png} ({pix.width}x{pix.height})")
print(f"[OK] Total slide dirender: {len(doc)}")
doc.close()
"@
    $pyRender | python - $PreviewPdf $PreviewDir $Dpi
    if ($LASTEXITCODE -ne 0) {
        throw "Render PNG via PyMuPDF gagal."
    }
}

switch ($Mode) {
    "check" { Test-Toolchain }
    "build" { Invoke-BuildPptx }
    "qa"    { Invoke-ExportPreview }
    "all" {
        Invoke-BuildPptx
        Invoke-ExportPreview
        Write-Host "`n=== BUILD & PREVIEW SELESAI ===" -ForegroundColor Green
        Write-Host "PPTX : $OutputPptx" -ForegroundColor Cyan
        Write-Host "PDF  : $PreviewPdf" -ForegroundColor Cyan
        Write-Host "PNGs : $PreviewDir\slide-01.png .." -ForegroundColor Cyan
    }
}
