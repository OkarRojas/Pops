# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import json
import sys
import os
import codecs

# Asegurar que el directorio actual esté en sys.path
if os.path.dirname(__file__) not in sys.path:
    sys.path.insert(0, os.path.dirname(__file__))

# Importar el analizador
from analizadordnm import Tokenizer, Parser

# Importar componentes de entrega 2
from entrega2.integration.dnm_loader import load_scene_from_ast_file, ast_to_scene
from entrega2.core.engine import GameEngine
from entrega2.rendering.windows_manager import windows_manager as WindowManager
from entrega2.rendering.renderer import Renderer
from entrega2.input.input_handler import InputHandler
from entrega2.core.clock import Clock
from entrega2.config import WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE

# Importar componentes de entrega 3
from entrega3.integration.data_dictionary import DataDictionary
from entrega3.logic.game_logic import GameLogic
from entrega3.logic.snake_rules import SnakeRules
from entrega3.logic.tetris_rules import TetrisRules


def analyze_dnm(dnm_path):
    """
    Lee un archivo .dnm y lo convierte a AST.
    Retorna el AST como diccionario.
    """
    print("[1/7] Leyendo archivo .dnm: {}".format(dnm_path))
    
    try:
        with codecs.open(dnm_path, 'r', 'utf-8') as f:
            codigo_dnm = f.read()
    except IOError as e:
        print("ERROR: No se pudo leer el archivo .dnm")
        print("  Razón: {}".format(str(e)))
        sys.exit(1)
    
    print("[2/7] Tokenizando...")
    try:
        tokenizer = Tokenizer(codigo_dnm)
        tokens = tokenizer.tokenize()
    except Exception as e:
        print("ERROR: Fallo en tokenización")
        print("  Razón: {}".format(str(e)))
        sys.exit(1)
    
    print("[3/7] Parseando...")
    try:
        parser = Parser(tokens)
        ast = parser.parse()
    except Exception as e:
        print("ERROR: Fallo en parseo")
        print("  Razón: {}".format(str(e)))
        sys.exit(1)
    
    return ast


def save_ast_as_json(ast, output_path):
    """
    Guarda el AST como archivo JSON.
    """
    print("[4/7] Guardando AST como JSON: {}".format(output_path))
    try:
        with codecs.open(output_path, 'w', 'utf-8') as f:
            json.dump(ast, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print("ERROR: No se pudo guardar el AST")
        print("  Razón: {}".format(str(e)))
        sys.exit(1)


def load_and_validate_scene(ast_json_path):
    """
    Carga la escena desde el AST JSON usando DNMLoader.
    """
    print("[5/7] Cargando escena desde AST...")
    try:
        scene = load_scene_from_ast_file(ast_json_path)
        print("  Escena cargada: {} bricks, {} textos, {} entidades".format(
            len(scene.get('bricks', [])),
            len(scene.get('texts', [])),
            len(scene.get('entities', []))
        ))
        return scene
    except Exception as e:
        print("ERROR: No se pudo cargar la escena")
        print("  Razón: {}".format(str(e)))
        sys.exit(1)


def create_game_engine(ast, scene):
    """
    Crea todos los componentes necesarios para el GameEngine.
    Retorna la instancia de GameEngine lista para ejecutar.
    """
    print("[6/7] Inicializando componentes...")
    
    try:
        # Crear DataDictionary para interpretar reglas
        print("  - DataDictionary...")
        data_dict = DataDictionary(ast)
        
        # Crear componentes gráficos
        print("  - WindowManager...")
        window_manager = WindowManager(WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_TITLE)
        surface = window_manager.get_surface()
        
        print("  - Renderer...")
        renderer = Renderer(surface)
        
        print("  - InputHandler...")
        input_handler = InputHandler()
        
        print("  - Clock...")
        clock = Clock()
        
        # Crear GameLogic con las reglas apropiadas
        print("  - GameLogic...")
        game_type = data_dict.get_game_type()
        
        if game_type and game_type.lower() == "snake":
            rules_engine = SnakeRules(data_dict.rules.get('config', {}))
        elif game_type and game_type.lower() == "tetris":
            rules_engine = TetrisRules(data_dict.rules.get('config', {}))
        else:
            # Si no se reconoce el tipo, usar SnakeRules como default
            print("ADVERTENCIA: Tipo de juego no especificado o no reconocido: '{}'. Usando Snake por defecto.".format(game_type))
            rules_engine = SnakeRules(data_dict.rules.get('config', {}))
        
        game_logic = GameLogic(rules_engine)
        
        # Crear GameEngine
        print("  - GameEngine...")
        engine = GameEngine(
            window_manager=window_manager,
            renderer=renderer,
            input_handler=input_handler,
            clock=clock,
            scene=scene
        )
        
        # Asignar GameLogic al engine
        engine.gamelogic = game_logic
        
        return engine
        
    except Exception as e:
        print("ERROR: Fallo al inicializar componentes")
        print("  Razón: {}".format(str(e)))
        import traceback
        traceback.print_exc()
        sys.exit(1)


def main(dnm_file=None):
    """
    Función principal que orquesta todo.
    """
    # Determinar archivo .dnm
    if dnm_file is None:
        if len(sys.argv) > 1:
            dnm_file = sys.argv[1]
        else:
            # Usar ruta relativa al directorio del script
            script_dir = os.path.dirname(os.path.abspath(__file__))
            dnm_file = os.path.join(script_dir, "games", "snake.dnm")
    
    # Verificar que el archivo existe
    if not os.path.exists(dnm_file):
        print("ERROR: Archivo no encontrado: {}".format(dnm_file))
        sys.exit(1)
    
    print("=" * 60)
    print("POPS - Motor de Juegos v3.0")
    print("=" * 60)
    print("")
    
    # 1. Analizar .dnm
    ast = analyze_dnm(dnm_file)
    
    # 2. Guardar AST como JSON
    ast_json_path = dnm_file.replace(".dnm", "_ast.json")
    save_ast_as_json(ast, ast_json_path)
    
    # 3. Cargar escena
    scene = load_and_validate_scene(ast_json_path)
    
    # 4. Crear y configurar GameEngine
    engine = create_game_engine(ast, scene)
    
    print("[7/7] Iniciando juego...")
    print("")
    print("Controles:")
    print("  Snake:   Flechas (arriba, abajo, izquierda, derecha)")
    print("  Tetris:  Flechas + ESPACIO para rotar")
    print("  Cerrar:  ESC")
    print("")
    
    try:
        engine.run()
    except KeyboardInterrupt:
        print("\nJuego interrumpido por el usuario")
    except Exception as e:
        print("ERROR durante la ejecución del juego")
        print("  Razón: {}".format(str(e)))
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    print("Gracias por jugar!")


if __name__ == "__main__":
    main()
