@echo off
echo ==================================================
echo Booting up the Local AI Team...
echo ==================================================

echo Starting Paperclip Orchestrator (Office Server)...
start "Paperclip Orchestrator" cmd /k "paperclipai run -d .paperclip"

echo Waiting 10 seconds for the server to initialize...
timeout /t 10 /nobreak >nul

echo Starting Agent Workers...
:: Adjust these commands if your agents use different start scripts (e.g., python main.py or npm start)
start "OpenClaw Agent" cmd /k "openclaw run"
start "Codex Agent" cmd /k "codex run"
:: start "Hermes Agent" cmd /k "hermes run"  (Commented out: hermes cli not installed)

echo ==================================================
echo Local team is booting up in separate windows!
echo Once they connect, they will appear in your Paperclip Dashboard.
echo ==================================================
pause
