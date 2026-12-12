@echo off
rem Serves the DSA Study Hub on http://localhost:8000 so embedded YouTube videos can play.
cd /d "%~dp0"
start "" http://localhost:8000/index.html
python -m http.server 8000 --bind 127.0.0.1 || py -m http.server 8000 --bind 127.0.0.1
