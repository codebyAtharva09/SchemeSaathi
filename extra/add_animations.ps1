# Animates extra/SchemeSaathi_deck.pptx the same way as the LogiSEAL reference deck:
#  - Morph transition (1.2 s) on every slide after the title, so the "!!saathi" marker sails along the track;
#  - the title slide builds itself (after previous); other slides reveal one block per click, the block's
#    shapes together (with previous): cards and pictures fly in, text wipes in, big numbers zoom in;
#  - a closing caption fades in after the last block; the main buttons pulse.
$path = Join-Path $PSScriptRoot "SchemeSaathi_deck.pptx"
$IN = 72
$pp = New-Object -ComObject PowerPoint.Application
$pres = $pp.Presentations.Open($path, $false, $false, $false)
function Get-Container($sh, $cards) {
    $cx = $sh.Left + $sh.Width / 2; $cy = $sh.Top + $sh.Height / 2
    foreach ($c in $cards) { if ($c.Name -ne $sh.Name -and $cx -gt $c.Left -and $cx -lt ($c.Left + $c.Width) -and $cy -gt $c.Top -and $cy -lt ($c.Top + $c.Height)) { return $c.Name } }
    return $null
}
foreach ($s in $pres.Slides) {
    $title = $s.SlideIndex -eq 1
    if ($title) { $s.SlideShowTransition.EntryEffect = 0 } else { $s.SlideShowTransition.EntryEffect = 3954; $s.SlideShowTransition.Duration = 1.2 }
    $content = @($s.Shapes | Where-Object { $_.Top -gt (2.1 * $IN) -and $_.Top -lt (6.45 * $IN) -and $_.Name -notlike "trk_*" -and $_.Name -notlike "!!*" -and $_.Name -ne "Background" })
    if ($content.Count -eq 0) { continue }
    # big boxes (cards, pills rows excluded) act as containers: everything inside them is one block
    $cards = @($content | Where-Object { $_.Type -eq 1 -and $_.Width -gt (2 * $IN) -and $_.Height -gt (0.6 * $IN) } | Sort-Object { $_.Width * $_.Height } -Descending)
    # a short box (one row of a table-like layout) shares its block with the rest of its row
    $ckey = @{}
    foreach ($c in $cards) { $ckey[$c.Name] = if ($c.Height -lt (1.0 * $IN)) { "row-" + [math]::Floor($c.Top / (0.62 * $IN)) } else { $c.Name } }
    # a card's navy header bar sits just above its cream body: same block as the body
    $headers = @($content | Where-Object { $_.Type -eq 1 -and $_.Width -gt (2 * $IN) -and $_.Height -le (0.6 * $IN) })
    foreach ($h in $headers) {
        $body = $cards | Where-Object { [math]::Abs($_.Left - $h.Left) -lt 3 -and [math]::Abs($_.Top - ($h.Top + $h.Height)) -lt 3 } | Select-Object -First 1
        if ($body) { $ckey[$h.Name] = $ckey[$body.Name]; $cards += $h }
    }
    $blocks = [ordered]@{}
    foreach ($sh in ($content | Sort-Object Top, Left)) {
        $cn = Get-Container $sh $cards
        if ($cn) { $key = $ckey[$cn] }
        elseif ($ckey.ContainsKey($sh.Name)) { $key = $ckey[$sh.Name] }
        else { $col = if ($sh.Left -lt (6.6 * $IN)) { "L" } else { "R" }; $key = "$col-" + [math]::Floor($sh.Top / (0.62 * $IN)) }
        if (-not $blocks.Contains($key)) { $blocks[$key] = New-Object System.Collections.ArrayList }
        [void]$blocks[$key].Add($sh)
    }
    $keys = @($blocks.Keys)
    for ($b = 0; $b -lt $keys.Count; $b++) {
        $grp = $blocks[$keys[$b]]
        $hasPic = @($grp | Where-Object { $_.Type -eq 13 }).Count -gt 0
        $hasBox = @($grp | Where-Object { $_.Type -eq 1 }).Count -gt 0
        $big = @($grp | Where-Object { $_.HasTextFrame -and $_.TextFrame.TextRange.Font.Size -ge 40 }).Count -gt 0
        $fx = if ($big) { 23 } elseif ($hasPic -or $hasBox) { 2 } else { 22 }
        $last = ($b -eq $keys.Count - 1) -and -not $hasBox -and -not $hasPic -and ($grp[0].Top -gt (5.7 * $IN))
        if ($last) { $fx = 10 }
        $first = $true
        foreach ($sh in $grp) {
            $trig = if (-not $first) { 2 } elseif ($title -or $last) { 3 } else { 1 }
            $e = $s.TimeLine.MainSequence.AddEffect($sh, $fx, 0, $trig)
            $e.Timing.Duration = 0.5
            $first = $false
        }
    }
    foreach ($sh in $s.Shapes) {
        if ($sh.Name -like "btn_*" -and $sh.Type -eq 1 -and ($sh.Name -like "*Start*" -or ($sh.Name -like "*GitHub*" -and $s.SlideIndex -eq $pres.Slides.Count))) {
            $e = $s.TimeLine.MainSequence.AddEffect($sh, 59, 0, 3)   # pulse, like the reference's demo button
            $e.Timing.Duration = 0.8; $e.Timing.RepeatCount = 3
        }
    }
}
$pres.Save(); $pres.Close(); $pp.Quit()
"animated"
