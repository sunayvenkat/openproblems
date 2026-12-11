@echo off
rem build.bat [output.exe]   (default ks.exe)
call "C:\Program Files\Microsoft Visual Studio\18\Community\VC\Auxiliary\Build\vcvars64.bat" >nul
set OUT=%1
if "%OUT%"=="" set OUT=ks.exe
cl /nologo /O2 /EHsc /std:c++17 /W3 ks.cpp /Fe:%OUT%
