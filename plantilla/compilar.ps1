$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    foreach ($doc in @('informe.tex', 'caratula_sga.tex')) {
        1..2 | ForEach-Object {
            & pdflatex -interaction=nonstopmode -halt-on-error $doc
            if ($LASTEXITCODE -ne 0) { throw "Error al compilar $doc" }
        }
    }
} finally { Pop-Location }
