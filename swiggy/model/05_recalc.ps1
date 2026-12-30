# Optional. Opens the workbook in its own hidden Excel, recalculates, saves values, reports the Checks sheet. Skipped if Excel is missing.
param([string]$Path, [string]$OutCsv)
try { $x = New-Object -ComObject Excel.Application } catch { Write-Output 'Excel not found: workbook formulas will calculate when you open the file.'; exit 0 }
$x.Visible = $false; $x.DisplayAlerts = $false
try {
  $b = $x.Workbooks.Open($Path); $x.CalculateFull()
  $s = $b.Sheets.Item('Checks'); $n = $s.UsedRange.Rows.Count; $p = 0; $f = 0; $rows = @('check,difference,result')
  for ($i = 2; $i -le $n; $i++) { $r = $s.Cells.Item($i, 3).Text; if ($r -eq '') { continue }; if ($r -eq 'pass') { $p++ } else { $f++ }
    $rows += '"' + $s.Cells.Item($i, 1).Text + '",' + $s.Cells.Item($i, 2).Value2 + ',' + $r }
  $b.RemovePersonalInformation = $true   # keeps the Office user name out of a public file
  $err = 0; foreach ($sh in $b.Sheets) { foreach ($c in $sh.UsedRange.Value2) { if ($c -is [int] -and $c -lt -2146826200) { $err++ } } }
  [IO.File]::WriteAllLines($OutCsv, $rows); $b.Save(); $b.Close($false)
  Write-Output "Excel checks: $p pass, $f fail, $err error cells"
} finally { $x.Quit(); [void][Runtime.InteropServices.Marshal]::ReleaseComObject($x) }
