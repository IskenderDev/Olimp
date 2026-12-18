# Поиск работ олимпиады на этом компьютере: все аккаунты + корзины всех пользователей.
# Ищет не по имени папки, а по содержимому: папка, где лежит A.py (или 0_pamyatka.png / *_zadacha.png).
# Поэтому находит и переименованные папки. Ничего не удаляет и не меняет, только копирует на флешку.

$ErrorActionPreference = 'SilentlyContinue'
$here  = Split-Path -Parent $MyInvocation.MyCommand.Path
$pc    = $env:COMPUTERNAME
$out   = Join-Path $here ("found\" + $pc)
New-Item -ItemType Directory -Force -Path $out | Out-Null
$usbRoot = ([System.IO.Path]::GetPathRoot($here)).TrimEnd('\')
$template = '# Фамилия Имя, класс:'

function Get-OwnerName([string]$path) {
    if ($path -match '^[A-Z]:\\Users\\([^\\]+)\\') { return $Matches[1] }
    if ($path -match '\\\$Recycle\.Bin\\(S-[^\\]+)\\') {
        try { return (New-Object System.Security.Principal.SecurityIdentifier($Matches[1])).Translate([System.Security.Principal.NTAccount]).Value + ' (корзина)' }
        catch { return $Matches[1] + ' (корзина)' }
    }
    return '-'
}

function Get-RecycleOriginal([string]$path) {
    # $Rxxxx -> соседний $Ixxxx хранит исходный путь удалённого
    if ($path -notmatch '^(.*\\\$Recycle\.Bin\\S-[^\\]+)\\\$R([^\\]+)') { return '' }
    $i = Join-Path $Matches[1] ('$I' + $Matches[2])
    try {
        $b = [System.IO.File]::ReadAllBytes($i)
        if ($b[0] -eq 2) { $len = [BitConverter]::ToInt32($b, 24); return [System.Text.Encoding]::Unicode.GetString($b, 28, ($len - 1) * 2) }
        return [System.Text.Encoding]::Unicode.GetString($b, 24, $b.Length - 24).TrimEnd([char]0)
    } catch { return '' }
}

$drives = [System.IO.DriveInfo]::GetDrives() | Where-Object { $_.DriveType -eq 'Fixed' -and $_.IsReady -and $_.Name.TrimEnd('\') -ne $usbRoot }
$dirs = @{}
foreach ($d in $drives) {
    Write-Host "Ищу на диске $($d.Name) (на старом ноутбуке до 10-15 минут)..."
    Get-ChildItem -LiteralPath $d.Name -Filter 'A.py' -Recurse -Force -File -ErrorAction SilentlyContinue |
        ForEach-Object { $dirs[$_.DirectoryName] = $true }
    foreach ($sub in @('Users', '$Recycle.Bin')) {
        $root = Join-Path $d.Name $sub
        if (-not (Test-Path -LiteralPath $root)) { continue }
        foreach ($pat in @('0_pamyatka.png', '*_zadacha.png')) {
            Get-ChildItem -LiteralPath $root -Filter $pat -Recurse -Force -File -ErrorAction SilentlyContinue |
                ForEach-Object { $dirs[$_.DirectoryName] = $true }
        }
    }
}
Write-Host "Найдено папок-кандидатов: $($dirs.Count). Проверяю содержимое..."

$rows = @(); $n = 0
foreach ($dir in ($dirs.Keys | Sort-Object)) {
    if ($dir -like '*\site-packages*' -or $dir -like '*\node_modules*') { continue }
    $py = @(Get-ChildItem -LiteralPath $dir -Filter '*.py' -File -Force)
    $heads = @(); $hasWork = $false
    foreach ($f in ($py | Sort-Object Name)) {
        $text = ''
        try { $text = [System.IO.File]::ReadAllText($f.FullName, [System.Text.Encoding]::UTF8) } catch {}
        $lines = @($text -split "`r?`n" | Where-Object { $_.Trim() -ne '' })
        if ($lines.Count -gt 0) { $heads += ($f.Name + ': ' + $lines[0].Trim()) }
        if ($lines.Count -gt 1 -or ($lines.Count -eq 1 -and $lines[0].Trim() -ne $template)) { $hasWork = $true }
    }
    $last = (@($py) + @(Get-Item -LiteralPath $dir) | Sort-Object LastWriteTime -Descending | Select-Object -First 1).LastWriteTime
    $status = if ($hasWork) { 'ЕСТЬ РАБОТА' } else { 'пустой шаблон' }
    $copied = ''
    if ($hasWork) {
        $n++
        $owner = (Get-OwnerName $dir) -replace '[\\/:*?"<>|() ]', '_'
        $leaf = Split-Path $dir -Leaf
        $orig = Get-RecycleOriginal $dir
        if ($orig) { $leaf = 'КОРЗИНА_' + (Split-Path $orig -Leaf) }
        $leaf = $leaf -replace '[\\/:*?"<>|]', '_'
        $copied = Join-Path $out ('{0:D2}_{1}_{2}' -f $n, $owner, $leaf)
        Copy-Item -LiteralPath $dir -Destination $copied -Recurse -Force
    }
    $rows += [pscustomobject]@{
        'Статус'         = $status
        'Аккаунт'        = (Get-OwnerName $dir)
        'Папка'          = $dir
        'Было до удаления' = (Get-RecycleOriginal $dir)
        'Изменено'       = $(if ($last) { $last.ToString('dd.MM.yyyy HH:mm') } else { '' })
        'Первые строки'  = ($heads -join ' | ')
        'Скопировано в'  = $copied
    }
}

$csv = Join-Path $out 'отчёт.csv'
$rows | Export-Csv -LiteralPath $csv -NoTypeInformation -Encoding UTF8 -Delimiter ';'
Write-Host ''
Write-Host "Компьютер: $pc. Найдено папок: $($rows.Count), с работой: $n."
$rows | Where-Object { $_.'Статус' -eq 'ЕСТЬ РАБОТА' } | ForEach-Object { Write-Host (' + ' + $_.'Аккаунт' + ' | ' + $_.'Первые строки') }
Write-Host "Отчёт и копии: $out"
Read-Host 'Нажми Enter, чтобы закрыть'
