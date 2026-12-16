@echo off
set PYTHONPATH=%~dp0src;%PYTHONPATH%
if "%1"=="assemble" (
    shift
    python -m main assemble %*
) else if "%1"=="interpret" (
    shift
    python -m main interpret %*
) else if "%1"=="test" (
    shift
    python -m unittest discover -s tests -v
) else (
    echo Usage: run.bat {assemble^|interpret^|test} [args]
    exit /b 1
)
