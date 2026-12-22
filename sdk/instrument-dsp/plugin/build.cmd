@echo off
setlocal
set "EX=%~dp0"
cl /nologo /O2 /std:c11 /W4 /LD "%EX%synth.c" /Fe:ostf_synth.dll || exit /b 1
cl /nologo /O2 /std:c11 /W4 "%EX%host.c" ostf_synth.lib avrt.lib /Fe:host.exe || exit /b 1
host.exe || exit /b 1
