@echo off
setlocal
if not exist "%CLAP_SDK%\include\clap\clap.h" exit /b 1
set "EX=%~dp0"
cl /nologo /O2 /MT /W4 /std:c11 /DOSTF_SYNTH_STATIC /DOSTF_SYNTH_CLAP /c "%EX%synth.c" || exit /b 1
cl /nologo /O2 /MT /W4 /std:c++17 /EHsc /DOSTF_SYNTH_STATIC /I"%CLAP_SDK%\include" /LD "%EX%instrument.cpp" synth.obj /link /OUT:OSTFSynth.clap || exit /b 1
copy /y "%CLAP_SDK%\LICENSE" CLAP-LICENSE.txt >nul || exit /b 1
copy /y "%EX%..\LICENSE" Instrument-LICENSE.txt >nul || exit /b 1
