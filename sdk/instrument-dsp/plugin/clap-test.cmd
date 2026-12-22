@echo off
setlocal
cl /nologo /O2 /MT /W4 /std:c++17 /EHsc /I"%CLAP_SDK%\include" "%~dp0clap_host.cpp" /Fe:clap_host.exe || exit /b 1
clap_host.exe || exit /b 1
