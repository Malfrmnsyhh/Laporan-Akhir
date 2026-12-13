<#
.SYNOPSIS
    Build & Visual QA Orchestrator untuk Presentasi Sidang MSDC Enterprise ERP (06-pptx).
.DESCRIPTION
    Kerangka siap pakai (Stage 1 Scaffold). Skrip generator utama (scripts/build_deck.py)
    dan ekspor QA visual (scripts/render_qa.py) akan diimplementasikan pada Tahap 2-3
    setelah storyboard slide disetujui oleh pengguna.
.EXAMPLE
    .\build.ps1 -Mode check
    .\build.ps1 -Mode build
    .\build.ps1 -Mode qa
    .\build.ps1 -Mode all
#>
[CmdletBinding()]
param(
    [ValidateSet("check", "build", "qa", "all")]
    [string]$Mode = "check"
)

$ErrorActionPreference = "Stop"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$BuilderScript = Join-Path $ScriptDir "scripts\build_deck.py"
$OutputPptx = Join-Path $ScriptDir "output\Presentasi-Sidang-MSDC-Akmal.pptx"
$QaDir = Join-Path $ScriptDir "qa"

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
        $pp.Quit()
        [System.Runtime.Interopservices.Marshal]::ReleaseComObject($pp) | Out-Null
        Write-Host "OK -> Microsoft PowerPoint COM Version $ver" -ForegroundColor Green
    }
    catch {
        Write-Warning "PowerPoint COM tidak tersedia: $($_.Exception.Message)"
    }
}

switch ($Mode) {
    "check" {
        Test-Toolchain
    }
    "build" {
        if (-not (Test-Path $BuilderScript)) {
            Write-Warning "Stage 1 Scaffold aktif: '$BuilderScript' belum dibuat. Lanjutkan ke Tahap 2 untuk menyetujui storyboard dan membangun skrip generator."
            exit 0
        }
        python $BuilderScript
    }
    "qa" {
        if (-not (Test-Path $OutputPptx)) {
            Write-Warning "Berkas PPTX belum tersedia di '$OutputPptx'. Jalankan build pada Tahap 2 terlebih dahulu."
            exit 0
        }
        Write-Host "Menyiapkan ekspor QA visual (PPTX -> PDF -> PNG) di '$QaDir' (diaktifkan pada Tahap 2)..." -ForegroundColor Yellow
    }
    "all" {
        Test-Toolchain
        if (-not (Test-Path $BuilderScript)) {
            Write-Warning "Stage 1 Scaffold aktif: belum ada skrip generator PPTX. Tidak ada berkas .pptx yang dibuat."
            exit 0
        }
        python $BuilderScript
    }
}
