# Abre una presentación con PowerPoint (solo Windows con PowerPoint instalado),
# confirma que abre y exporta algunas diapositivas a PNG para revisarlas.
#   powershell -File export_slides.ps1 SALIDA.pptx CARPETA 1,2,3
param([Parameter(Mandatory)][string]$Pptx, [Parameter(Mandatory)][string]$OutDir, [string]$Slides = "1,2,3")
$Pptx = (Resolve-Path $Pptx).Path
New-Item -ItemType Directory -Force $OutDir | Out-Null
try { $app = New-Object -ComObject PowerPoint.Application -ErrorAction Stop }
catch { Write-Output "PowerPoint no está disponible: no se puede hacer la verificación visual."; exit 2 }
$p = $app.Presentations.Open($Pptx, $true, $false, $false)
Write-Output ("PowerPoint abre: {0} diapositivas" -f $p.Slides.Count)
foreach ($s in $Slides.Split(",")) {
    $i = [int]$s
    if ($i -ge 1 -and $i -le $p.Slides.Count) {
        $f = Join-Path (Resolve-Path $OutDir).Path ("diapositiva_{0}.png" -f $i)
        $p.Slides.Item($i).Export($f, "PNG", 1600, 900)
        Write-Output $f
    }
}
$p.Close(); $app.Quit()
