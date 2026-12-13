# Start the work HUD (local only). Called by the Claude Code SessionStart hook.
# - If the local server (127.0.0.1:8790) is not running, start it and the data loop in the background, then open the browser.
# - If they are already running, do nothing (no extra browser tabs).
# Never fail the session: all errors are ignored.
$ErrorActionPreference = 'SilentlyContinue'
$dir = Split-Path -Parent $MyInvocation.MyCommand.Path
$py = (Get-Command python -ErrorAction SilentlyContinue).Source
if (-not $py) { exit 0 }

$listening = Get-NetTCPConnection -LocalAddress 127.0.0.1 -LocalPort 8790 -State Listen -ErrorAction SilentlyContinue
$loop = Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'progress\.py\s+--loop' }

if (-not $loop) {
  Start-Process -FilePath $py -ArgumentList '-I', 'progress.py', '--loop' -WorkingDirectory $dir -WindowStyle Hidden
}
if (-not $listening) {
  Start-Process -FilePath $py -ArgumentList '-m', 'http.server', '8790', '--bind', '127.0.0.1' -WorkingDirectory $dir -WindowStyle Hidden
  Start-Sleep -Seconds 2
  Start-Process 'http://127.0.0.1:8790/hud.html'
}
exit 0
