@echo off
setlocal
set "ROOT=%~dp0.."
set "PYTHONPATH=%ROOT%\src;%PYTHONPATH%"
REM ============================================================
REM POPS - Motor de Juegos v3.0
REM Script de ejecución para Windows
REM ============================================================

echo.
echo ============================================================
echo POPS - Motor de Juegos v3.0
echo ============================================================
echo.

REM Cambiar a la carpeta del script
cd /d "%ROOT%"

REM Verificar Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en el PATH
    echo.
    echo Por favor, instale Python desde: https://www.python.org/
    echo.
    pause
    exit /b 1
)

REM Verificar pygame
python -c "import pygame" >nul 2>&1
if errorlevel 1 (
    echo ADVERTENCIA: pygame no esta instalado
    echo.
    echo Instalando pygame...
    pip install pygame
    echo.
    if errorlevel 1 (
        echo ERROR: No se pudo instalar pygame
        echo.
        echo Intente manualmente: pip install pygame
        echo.
        pause
        exit /b 1
    )
)

REM Si se proporciona un argumento, usarlo como nombre del juego
if not "%1"=="" (
    set JUEGO=%1
    goto :ejecutar
)

REM Menú de selección
:menu
echo.
echo Seleccione un juego:
echo.
echo   1. Snake
echo   2. Tetris
echo   3. Salir
echo.
set /p OPCION="Ingrese opcion (1-3): "

if "%OPCION%"=="1" (
    set JUEGO=snake
    goto :ejecutar
)

if "%OPCION%"=="2" (
    set JUEGO=tetris
    goto :ejecutar
)

if "%OPCION%"=="3" (
    echo.
    echo Hasta luego!
    echo.
    exit /b 0
)

echo.
echo Opcion invalida. Intente nuevamente.
goto :menu

:ejecutar
REM Verificar que existe el archivo .dnm
if not exist "games\%JUEGO%.dnm" (
    echo.
    echo ERROR: No se encuentra el archivo games\%JUEGO%.dnm
    echo.
    pause
    exit /b 1
)

REM Ejecutar el juego
echo.
echo Iniciando %JUEGO%...
echo.
echo Controles:
echo   WASD o Flechas : Movimiento
if "%JUEGO%"=="tetris" (
    echo   ESPACIO        : Rotar pieza
)
echo   ESC            : Salir
echo.
echo Presione cualquier tecla para comenzar...
pause >nul

python -m pops.runtime games\%JUEGO%.dnm

REM Verificar si hubo error
if errorlevel 1 (
    echo.
    echo El juego termino con errores.
    echo.
    pause
    exit /b 1
)

echo.
echo Gracias por jugar!
echo.

REM Preguntar si desea jugar nuevamente
set /p OTRA="Desea jugar otro juego? (S/N): "
if /i "%OTRA%"=="S" goto :menu

echo.
echo Hasta luego!
echo.
exit /b 0

python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no esta instalado o no esta en el PATH
    echo.
    echo Por favor, instale Python desde: https://www.python.org/
    echo.
    pause
    exit /b 1
)

REM Verificar pygame
python -c "import pygame" >nul 2>&1
if errorlevel 1 (
    echo ADVERTENCIA: pygame no esta instalado
    echo.
    echo Instalando pygame...
    pip install pygame
    echo.
    if errorlevel 1 (
        echo ERROR: No se pudo instalar pygame
        echo.
        echo Intente manualmente: pip install pygame
        echo.
        pause
        exit /b 1
    )
)

REM Si se proporciona un argumento, usarlo como nombre del juego
if not "%1"=="" (
    set JUEGO=%1
    goto :ejecutar
)

REM Menú de selección
:menu
echo.
echo Seleccione un juego:
echo.
echo   1. Snake
echo   2. Tetris
echo   3. Salir
echo.
set /p OPCION="Ingrese opcion (1-3): "

if "%OPCION%"=="1" (
    set JUEGO=snake
    goto :ejecutar
)

if "%OPCION%"=="2" (
    set JUEGO=tetris
    goto :ejecutar
)

if "%OPCION%"=="3" (
    echo.
    echo Hasta luego!
    echo.
    exit /b 0
)

echo.
echo Opcion invalida. Intente nuevamente.
goto :menu

:ejecutar
REM Verificar que existe el archivo .dnm
if not exist "games\%JUEGO%.dnm" (
    echo.
    echo ERROR: No se encuentra el archivo games\%JUEGO%.dnm
    echo.
    pause
    exit /b 1
)

REM Ejecutar el juego
echo.
echo Iniciando %JUEGO%...
echo.
echo Controles:
echo   WASD o Flechas : Movimiento
if "%JUEGO%"=="tetris" (
    echo   ESPACIO        : Rotar pieza
)
echo   ESC            : Salir
echo.
echo Presione cualquier tecla para comenzar...
pause >nul

python runtime.py games\%JUEGO%.dnm

REM Verificar si hubo error
if errorlevel 1 (
    echo.
    echo El juego termino con errores.
    echo.
    pause
    exit /b 1
)

echo.
echo Gracias por jugar!
echo.

REM Preguntar si desea jugar nuevamente
set /p OTRA="Desea jugar otro juego? (S/N): "
if /i "%OTRA%"=="S" goto :menu

echo.
echo Hasta luego!
echo.
exit /b 0
