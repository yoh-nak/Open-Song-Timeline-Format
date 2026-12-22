@echo off
setlocal
rem Run in a separate folder containing include, lib, bin and the three writer files.
set "EX=%~dp0"
cl /nologo /O2 /W4 /std:c11 /Iinclude "%EX%test.c" /link lib\ostf_keys.lib /OUT:bin\test_slices.exe || exit /b 1
cl /nologo /O2 /W4 /std:c11 /Iinclude "%EX%sustain.c" /link lib\ostf_keys.lib ole32.lib uuid.lib ksuser.lib avrt.lib /OUT:bin\sustain.exe || exit /b 1
bin\test_slices.exe || exit /b 1
bin\sustain.exe || exit /b 1
exit /b 0
