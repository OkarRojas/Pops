# Contribuir

## Preparar el entorno

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -e .
python -m pip install pytest
```

## Convenciones

- Mantenga el código activo dentro de `src/pops/`.
- Coloque los recursos jugables dentro de `games/`.
- Agregue pruebas bajo `tests/`.
- No agregue archivos generados, entornos virtuales ni cachés al repositorio.
- Conserve las entregas anteriores únicamente bajo `archive/`.
