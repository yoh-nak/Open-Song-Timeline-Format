@echo off
setlocal
rem Run from an empty directory in a Visual Studio x64 developer prompt.
set "SRC=%~dp0.."
call "%~dp0build.cmd" || exit /b 1
cl /nologo /O2 /EHsc /std:c++17 "%SRC%\save_host.cpp" || exit /b 1
save_host.exe || exit /b 1
fc /b keys.state "%SRC%\handoff\keys.state" || exit /b 1
fc /b keys.events "%SRC%\handoff\keys.events" || exit /b 1
copy /y "%~dp0host.c" . >nul || exit /b 1
copy /y "%~dp0test.c" . >nul || exit /b 1
copy /y "%~dp0matrix.c" . >nul || exit /b 1
call "%~dp0check.cmd" || exit /b 1
cl /nologo /O2 /W4 /std:c11 /TC /Iinclude matrix.c /link lib\ostf_keys.lib /OUT:bin\matrix.exe || exit /b 1
bin\matrix.exe || exit /b 1
cl /nologo /O2 /EHsc /std:c++17 "%SRC%\state_tests.cpp" || exit /b 1
state_tests.exe || exit /b 1
cl /nologo /O2 /EHsc /std:c++17 "%SRC%\tests.cpp" || exit /b 1
tests.exe || exit /b 1
exit /b 0
