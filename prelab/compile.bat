@echo off
setlocal
cd /d "%~dp0"
xelatex -interaction=nonstopmode -halt-on-error Lab4_PreReport_Shamsaei.tex
if errorlevel 1 exit /b 1
xelatex -interaction=nonstopmode -halt-on-error Lab4_PreReport_Shamsaei.tex
if errorlevel 1 exit /b 1
endlocal
