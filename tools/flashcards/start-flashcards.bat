@echo off
rem Double-click to start the glossary flashcards. Close this window to stop.
python "%~dp0flashcards.py" %*
if errorlevel 1 pause
