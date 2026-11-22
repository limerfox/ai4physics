@echo off
setlocal
set PYTHONIOENCODING=utf-8
set LANG=ru_RU.UTF-8
set LC_ALL=ru_RU.UTF-8
"C:\texlive\2026\bin\windows\pdftotext.exe" %* 2>nul
if errorlevel 1 (
    "C:\texlive\2026\bin\windows\pdftotext.exe" %*
)