# Adds Morph transitions (the tracker card glides between slides) and staggered fade-in animations
# to extra/SchemeSaathi_slides.pptx, using PowerPoint itself. Run after make_slides.py.
$path = Join-Path $PSScriptRoot "SchemeSaathi_slides.pptx"
$pp = New-Object -ComObject PowerPoint.Application
$pres = $pp.Presentations.Open($path, $false, $false, $false)
foreach ($s in $pres.Slides) {
    $s.SlideShowTransition.EntryEffect = 3953          # ppEffectMorphByObject
    $s.SlideShowTransition.Duration = 0.9
    $first = $true
    $shapes = @($s.Shapes | Where-Object { $_.Top -gt 150 -and $_.Top -lt 460 -and $_.Name -notlike "trk_*" -and $_.Name -notlike "!!*" -and $_.Width -lt 900 })
    $shapes = $shapes | Sort-Object { [math]::Round($_.Top / 40) }, Left
    $row = -1
    foreach ($sh in $shapes) {
        $r = [math]::Round($sh.Top / 40)
        # a new row fades in after the previous one; shapes in the same row fade in together
        $trigger = if ($r -ne $row) { 3 } else { 2 }    # 3 = after previous, 2 = with previous
        $row = $r
        $e = $s.TimeLine.MainSequence.AddEffect($sh, 10, 0, $trigger)   # msoAnimEffectFade
        $e.Timing.Duration = 0.4
    }
}
$pres.Save(); $pres.Close(); $pp.Quit()
"animated $($pres.Slides.Count) slides"
