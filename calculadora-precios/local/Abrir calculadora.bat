@echo off
rem Abre la calculadora SANFON con Microsoft Edge (Edge y Chrome son los que pueden guardar en la carpeta "datos").
start "" msedge "%~dp0index.html"
if errorlevel 1 start "" "%~dp0index.html"
