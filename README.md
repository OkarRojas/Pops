# POPS

POPS es un motor de juegos escrito en Python y pygame. El motor interpreta
archivos descriptivos `.dnm`, genera un AST y ejecuta las reglas de Snake o
Tetris.

## Requisitos

- Python 3.10 o superior
- pygame 2.5 o superior

## Instalacion

Desde la raiz del repositorio:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e .
```

## Ejecutar

Snake:

```powershell
pops games\snake.dnm
```

Tetris:

```powershell
pops games\tetris.dnm
```

Sin instalar el paquete:

```powershell
$env:PYTHONPATH="src"
python -m pops.runtime games\snake.dnm
```

En Windows puede utilizarse el menu interactivo:

```powershell
scripts\run_game.bat
```

## Pruebas

Instale las herramientas de desarrollo y ejecute:

```powershell
python -m pip install pytest
python -m pytest
```

## Estructura

```text
src/pops/       Codigo fuente y paquetes del motor
games/          Recursos .dnm y AST de Snake y Tetris
tests/          Pruebas automaticas
docs/           Documentacion, gramatica y notas del proyecto
scripts/        Comandos de ejecucion para Windows
archive/        Entregas historicas conservadas como referencia
```

## Formato DNM

La gramática se encuentra en [docs/grammar.bnf](docs/grammar.bnf). El formato
de escenas y integración se documenta en [docs/DNM_FORMAT.md](docs/DNM_FORMAT.md).

## Compatibilidad

El proyecto conserva notas historicas para Windows XP en
[docs/windows_xp.md](docs/windows_xp.md). Las entregas anteriores no forman parte
del paquete ejecutable actual y permanecen bajo `archive/`.
