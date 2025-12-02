============================================================
POPS - MOTOR DE JUEGOS v3.0
Sistema de Juegos Snake y Tetris
============================================================

DESCRIPCIÓN
-----------
POPS es un motor de juegos completo que integra:
- Analizador DNM (Domain Notation Markup) para definir juegos
- Motor gráfico basado en pygame
- Sistema de lógica de juego con reglas configurables
- Implementaciones completas de Snake y Tetris

ESTRUCTURA DEL PROYECTO
------------------------
entrega3_final/
├── runtime.py                    # Punto de entrada principal
├── analizadordnm.py             # Parser DNM (Entrega 1)
├── entrega2/                    # Motor gráfico (Entrega 2)
│   ├── core/
│   │   ├── engine.py           # GameEngine principal
│   │   ├── clock.py            # Sistema de tiempo
│   │   └── windows_manager.py  # Gestor de ventana
│   ├── rendering/
│   │   ├── renderer.py         # API de renderizado
│   │   └── windows_manager.py  # Implementación ventana
│   ├── input/
│   │   └── input_handler.py    # Sistema de entrada
│   ├── integration/
│   │   └── dnm_loader.py       # Carga escenas desde AST
│   └── config.py               # Configuración global
├── entrega3/                    # Sistema de lógica (Entrega 3)
│   ├── logic/
│   │   ├── game_logic.py       # GameLogic principal
│   │   ├── snake_rules.py      # Reglas de Snake
│   │   └── tetris_rules.py     # Reglas de Tetris
│   └── integration/
│       └── data_dictionary.py  # Interpretación de AST
└── games/                       # Archivos .dnm de juegos
    ├── snake.dnm               # Configuración Snake
    └── tetris.dnm              # Configuración Tetris

CARACTERÍSTICAS
---------------
✓ Parser DNM completo con tokenizer y análisis sintáctico
✓ Motor gráfico con renderizado de sprites, texto y formas
✓ Sistema de entrada centralizado (teclado)
✓ Motor de física y lógica de juego
✓ Implementación completa de Snake con:
  - Serpiente móvil con crecimiento
  - Sistema de comida
  - Detección de colisiones
  - Puntuación
✓ Implementación completa de Tetris con:
  - 7 piezas diferentes (I, O, T, L, J, S, Z)
  - Rotación de piezas
  - Gravedad configurable
  - Eliminación de líneas
  - Puntuación por líneas

CONTROLES
---------
Snake:
  W / ↑  : Arriba
  S / ↓  : Abajo
  A / ←  : Izquierda
  D / →  : Derecha
  ESC    : Salir

Tetris:
  A / ←     : Mover izquierda
  D / →     : Mover derecha
  S / ↓     : Caída rápida
  ESPACIO   : Rotar pieza
  ESC       : Salir

EJECUCIÓN
---------
Para jugar Snake:
  python runtime.py games\snake.dnm

Para jugar Tetris:
  python runtime.py games\tetris.dnm

O usar el script batch:
  jugar.bat snake
  jugar.bat tetris

CONFIGURACIÓN DE JUEGOS
------------------------
Los archivos .dnm permiten configurar los juegos:

Snake (games/snake.dnm):
  - tipo_juego: "snake"
  - ancho: Ancho del tablero (default: 20)
  - alto: Alto del tablero (default: 20)
  - velocidad: Velocidad de movimiento (default: 5.0)
  - puntos_por_manzana: Puntos al comer (default: 10)
  - largo_inicial: Largo inicial serpiente (default: 3)

Tetris (games/tetris.dnm):
  - tipo_juego: "tetris"
  - ancho: Ancho del tablero (default: 10)
  - alto: Alto del tablero (default: 20)
  - gravedad: Velocidad de caída (default: 1.0)
  - puntos_por_linea: Puntos por línea (default: 100)

ARQUITECTURA
------------
El sistema POPS integra 3 entregas:

1. ENTREGA 1 - Analizador DNM:
   - Tokenizer: Convierte texto .dnm en tokens
   - Parser: Genera árbol sintáctico (AST)
   - Salida: Estructura JSON del juego

2. ENTREGA 2 - Motor Gráfico:
   - GameEngine: Loop principal del juego
   - Renderer: Renderizado de primitivas
   - InputHandler: Sistema de entrada
   - WindowManager: Gestión de ventana pygame
   - Clock: Control de tiempo y FPS

3. ENTREGA 3 - Lógica de Juego:
   - DataDictionary: Interpreta el AST
   - GameLogic: Coordina reglas y estado
   - SnakeRules: Implementación de Snake
   - TetrisRules: Implementación de Tetris

FLUJO DE EJECUCIÓN
------------------
1. runtime.py lee el archivo .dnm
2. El Tokenizer divide el texto en tokens
3. El Parser genera el AST (árbol sintáctico)
4. El AST se guarda como JSON
5. DataDictionary interpreta el AST
6. Se detecta el tipo de juego (Snake o Tetris)
7. Se crean las reglas correspondientes
8. Se inicializan los componentes gráficos
9. GameEngine ejecuta el loop principal:
   - Procesar entrada
   - Actualizar lógica (GameLogic)
   - Renderizar estado del juego
   - Control de FPS

FORMATO DNM
-----------
El lenguaje DNM permite definir juegos con sintaxis simple:

Ejemplo básico:
  dpop configuracion_snake <
      tipo_juego : "snake",
      ancho : 20,
      alto : 20,
      velocidad : 5.0
  >

Elementos soportados:
  - dpop: Define un nodo (bloque, configuración, regla)
  - <...>: Delimitadores de nodo
  - clave : valor: Par clave-valor
  - ...: Comentarios

REQUISITOS DEL SISTEMA
----------------------
- Python 2.7+ o Python 3.x
- pygame 1.9.2+ (recomendado: 2.x)
- Sistema operativo: Windows, Linux, macOS
- RAM: 256 MB mínimo
- Espacio en disco: 50 MB

COMPATIBILIDAD
--------------
✓ Python 2.7, 3.x
✓ Windows XP / Vista / 7 / 8 / 10 / 11
✓ Linux (Ubuntu, Debian, Fedora, etc.)
✓ macOS 10.6+
✓ Arquitecturas: x86, x64, ARM

SOLUCIÓN DE PROBLEMAS
----------------------
Error: "ModuleNotFoundError: No module named 'pygame'"
  Solución: Instalar pygame
    pip install pygame

Error: "No se puede importar entrega2"
  Solución: Ejecutar desde la carpeta entrega3_final
    cd entrega3_final
    python runtime.py games\snake.dnm

El juego va muy rápido/lento:
  Solución: Ajustar velocidad en el archivo .dnm
    Snake: modificar "velocidad"
    Tetris: modificar "gravedad"

La ventana no se cierra:
  Solución: Presionar ESC o cerrar desde el botón X

LICENCIA Y CRÉDITOS
-------------------
Proyecto POPS - Motor de Juegos
Desarrollado para el curso de Lenguajes de Programación

Componentes:
- Analizador DNM: Parser y Tokenizer personalizado
- Motor gráfico: pygame
- Lógica de juego: Implementación original

CONTACTO Y SOPORTE
------------------
Para reportar bugs o sugerencias, crear un issue en el
repositorio del proyecto.

Versión: 3.0
Fecha: Diciembre 2025

============================================================
¡Gracias por usar POPS!
============================================================
