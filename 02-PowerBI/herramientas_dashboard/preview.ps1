<#
  Vista previa local de las medidas HTML del dashboard.
  Lee una especificación JSON con los elementos de una página (medidas HTML y cajas de marcador para visuales nativos),
  evalúa cada medida en el modelo abierto en Power BI Desktop (ADOMD) con el filtro indicado,
  arma una página de 1280 x 720 con las coordenadas del plan y la captura con Edge headless.

  Uso: powershell -File preview.ps1 -Port 53204 -Spec spec.json -Out salida.png
  spec.json: { "filtro": "Dim_Calendario[periodo_selector] = \"Último semestre\"",
               "fondo": "#F4F7F5",
               "items": [ { "medida": "HTML KPI Resumen", "x":188, "y":130, "w":1080, "h":104 },
                          { "nativo": "Columnas apiladas", "x":188, "y":242, "w":534, "h":229 } ] }
#>
param(
    [Parameter(Mandatory = $true)][int]$Port,
    [Parameter(Mandatory = $true)][string]$Spec,
    [Parameter(Mandatory = $true)][string]$Out,
    [int]$Width = 1280,
    [int]$Height = 720,
    [string]$DefineFile = ''
)
$ErrorActionPreference = 'Stop'
Add-Type -Path 'C:\Program Files\Microsoft Power BI Desktop\bin\Microsoft.PowerBI.AdomdClient.dll'

$cfg = Get-Content -Raw -Encoding UTF8 $Spec | ConvertFrom-Json
$conn = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:$Port")
$conn.Open()
$define = ''
if ($DefineFile) { $define = 'DEFINE ' + [IO.File]::ReadAllText($DefineFile, [Text.Encoding]::UTF8) + "`n" }

function Eval-Measure([string]$medida, [string]$filtro) {
    $expr = "[" + $medida + "]"
    if ($filtro) { $dax = "EVALUATE CALCULATETABLE ( ROW ( ""v"", $expr ), $filtro )" }
    else { $dax = "EVALUATE ROW ( ""v"", $expr )" }
    $cmd = $conn.CreateCommand()
    $cmd.CommandText = $define + $dax
    $r = $cmd.ExecuteReader()
    $val = ''
    if ($r.Read()) { if (-not $r.IsDBNull(0)) { $val = [string]$r.GetValue(0) } }
    $r.Close()
    return $val
}

$sb = New-Object System.Text.StringBuilder
[void]$sb.Append("<!doctype html><html><head><meta charset='utf-8'><style>body{margin:0;font-family:Segoe UI,Arial,sans-serif} .k{position:absolute;box-sizing:border-box;background:#FFFFFF;border:1px solid #E1E8E4;border-radius:12px;box-shadow:0 2px 5px rgba(14,77,44,.07);overflow:hidden} .c{position:absolute;overflow:hidden} .n{position:absolute;box-sizing:border-box;background:#FFFFFF;border:1px dashed #9FB3A8;border-radius:8px;color:#8A9A90;font-size:12px;display:flex;align-items:center;justify-content:center;text-align:center;padding:6px}</style></head>")
$fondo = if ($cfg.fondo) { $cfg.fondo } else { '#F4F7F5' }
[void]$sb.Append("<body><div style='position:relative;width:${Width}px;height:${Height}px;background:$fondo'>")
foreach ($it in $cfg.items) {
    $style = "left:$($it.x)px;top:$($it.y)px;width:$($it.w)px;height:$($it.h)px"
    if ($it.medida) {
        $f = if ($it.filtro) { $it.filtro } else { $cfg.filtro }
        $html = Eval-Measure $it.medida $f
        $cls = if ($it.card) { 'k' } else { 'c' }
        [void]$sb.Append("<div class='$cls' style='$style'>$html</div>")
    } elseif ($it.html) {
        [void]$sb.Append("<div class='c' style='$style'>$($it.html)</div>")
    } else {
        $bg = if ($it.color) { "background:$($it.color);border:none;color:#FFFFFF" } else { '' }
        [void]$sb.Append("<div class='n' style='$style;$bg'>$($it.nativo)</div>")
    }
}
[void]$sb.Append("</div></body></html>")
$conn.Close()

$htmlPath = [System.IO.Path]::ChangeExtension($Out, '.html')
[System.IO.File]::WriteAllText($htmlPath, $sb.ToString(), (New-Object System.Text.UTF8Encoding($false)))

$edge = 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
$profile = Join-Path (Split-Path $Out) 'edge_profile'
$uri = 'file:///' + ($htmlPath -replace '\\', '/')
$args = @('--headless=new', '--disable-gpu', '--hide-scrollbars', "--user-data-dir=$profile", "--window-size=$Width,$Height", "--screenshot=$Out", $uri)
$p = Start-Process -FilePath $edge -ArgumentList $args -Wait -PassThru -WindowStyle Hidden
"Captura: $Out (codigo $($p.ExitCode))"
