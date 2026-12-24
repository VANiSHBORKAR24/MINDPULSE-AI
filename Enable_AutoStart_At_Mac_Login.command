#!/bin/zsh
# Optional 1-time click: Registers MindPulse AI localhost server (port 8765) to start automatically when you log into your Mac.
PLIST="$HOME/Library/LaunchAgents/com.mindpulse.ai.server.plist"
PY="/Library/Frameworks/Python.framework/Versions/3.15/bin/python3"
[ ! -x "$PY" ] && PY="/usr/bin/python3"

mkdir -p "$HOME/Library/LaunchAgents"
cat > "$PLIST" <<EOF
<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>Label</key><string>com.mindpulse.ai.server</string>
  <key>ProgramArguments</key>
  <array>
    <string>$PY</string>
    <string>/Users/vanishborkar/.gemini/antigravity/scratch/TalkGraph_AI/server.py</string>
    <string>8765</string>
  </array>
  <key>RunAtLoad</key><true/>
  <key>KeepAlive</key><true/>
  <key>StandardOutPath</key><string>/tmp/mindpulse_server.log</string>
  <key>StandardErrorPath</key><string>/tmp/mindpulse_server.log</string>
</dict>
</plist>
EOF

launchctl unload "$PLIST" 2>/dev/null || true
launchctl load "$PLIST"
open "http://localhost:8765"
echo "MindPulse AI localhost background server enabled and opened at http://localhost:8765!"
