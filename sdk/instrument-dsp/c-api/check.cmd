@echo off
setlocal
rem This directory only needs the copied C sources, C header, DLL and import library.
cl /nologo /O2 /W4 /std:c11 /TC /Iinclude test.c /link lib\ostf_keys.lib /OUT:bin\test.exe || exit /b 1
cl /nologo /O2 /W4 /std:c11 /TC /Iinclude host.c /link lib\ostf_keys.lib ole32.lib uuid.lib ksuser.lib /OUT:bin\host.exe || exit /b 1
bin\test.exe || exit /b 1
bin\host.exe || exit /b 1
exit /b 0
