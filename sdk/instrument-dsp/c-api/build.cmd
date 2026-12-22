@echo off
setlocal
rem Run in an empty output directory from an x64 MSVC developer prompt.
set "SRC=%~dp0"
if exist include exit /b 2
if exist lib exit /b 2
if exist bin exit /b 2
mkdir include || exit /b 1
mkdir lib || exit /b 1
mkdir bin || exit /b 1
copy /y "%SRC%ostf_keys.h" include\ >nul || exit /b 1
cl /nologo /O2 /W4 /EHsc /std:c++17 /LD "%SRC%ostf_keys.cpp" /link /OUT:bin\ostf_keys.dll /IMPLIB:lib\ostf_keys.lib || exit /b 1
exit /b 0
