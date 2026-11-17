param([string]$Port = "61194", [string]$QueryFile)
Add-Type -Path "C:\Program Files\Microsoft Power BI Desktop\bin\Microsoft.PowerBI.AdomdClient.dll"
$cn = New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:$Port")
$cn.Open()
$text = [IO.File]::ReadAllText($QueryFile, [Text.Encoding]::UTF8)
foreach ($q in ($text -split "(?m)^-- ?---+\s*$")) {
  if ($q.Trim().Length -eq 0) { continue }
  $cmd = $cn.CreateCommand(); $cmd.CommandText = $q
  $r = $cmd.ExecuteReader()
  $cols = @(); for ($i=0; $i -lt $r.FieldCount; $i++) { $cols += $r.GetName($i) -replace '^.*\[|\]$','' }
  Write-Output ($cols -join " | ")
  while ($r.Read()) { $vals = @(); for ($i=0; $i -lt $r.FieldCount; $i++) { $vals += [string]$r.GetValue($i) }; Write-Output ($vals -join " | ") }
  $r.Close(); Write-Output "----"
}
$cn.Close()
