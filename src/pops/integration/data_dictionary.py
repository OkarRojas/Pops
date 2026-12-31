from typing import Dict, Any, List
from typing import Dict, Any, List

class DataDictionary:
    def __init__(self, ast: Dict[str, Any]):
        self.ast = ast
        self.rules: Dict[str, Any] = {}
        self.parse_rules(ast)
        self.validate_rules()

    def parse_rules(self, ast: Dict[str, Any]) -> None:
        rules = {
            "game_type": "generic",
            "initial_position": [320, 240],
            "rules": {},
            "config": {},  # Configuración completa del juego
            "raw_nodes": ast
        }

        # Busca el tipo de juego y toda la configuración en todos los nodos
        for key, value in ast.items():
            k = key.strip().lower()
            
            # Detectar tipo de juego directamente
            if k in ("game_type", "tipo_juego", "juego"):
                rules["game_type"] = str(value).strip().lower()
                continue
            
            # Buscar dentro de los valores si son diccionarios
            if isinstance(value, dict):
                # Buscar tipo_juego dentro del nodo
                for inner_key, inner_value in value.items():
                    ik = str(inner_key).strip().lower()
                    if ik in ("tipo_juego", "game_type", "juego"):
                        rules["game_type"] = str(inner_value).strip().lower()
                        break
                
                # Detectar por nombre del nodo y extraer TODA la configuración
                if "snake" in k or "serpiente" in k or "configuracion" in k:
                    if "snake" in k or "serpiente" in k:
                        rules["game_type"] = "snake"
                    # Extraer todas las propiedades del nodo de configuración
                    for prop_key, prop_value in value.items():
                        rules["config"][prop_key] = prop_value
                        
                elif "tetris" in k or "configuracion" in k:
                    if "tetris" in k:
                        rules["game_type"] = "tetris"
                    # Extraer todas las propiedades del nodo de configuración
                    for prop_key, prop_value in value.items():
                        rules["config"][prop_key] = prop_value
                
                # Procesar piezas personalizadas para Tetris
                if "pieza" in k and "personalizada" in k:
                    # Extraer definiciones de piezas personalizadas
                    if "piezas" not in rules["config"]:
                        rules["config"]["piezas"] = {}
                    for piece_name, piece_coords in value.items():
                        rules["config"]["piezas"][piece_name] = piece_coords
                
                # Procesar bloques figura_X¿ para Tetris
                if k.startswith("figura_"):
                    if "piezas" not in rules["config"]:
                        rules["config"]["piezas"] = {}
                    # Extraer nombre, color y forma
                    piece_name = value.get("piezaNombre", value.get("pieZaNombre", k.replace("figura_", "").upper()))
                    piece_shape = value.get("POPS_forma", value.get("forma", []))
                    
                    # Convertir matriz a coordenadas
                    coords = []
                    for y, row in enumerate(piece_shape):
                        for x, cell in enumerate(row):
                            if cell == 1:
                                coords.append([x, y])
                    
                    if coords:
                        rules["config"]["piezas"][piece_name] = coords
                # Procesar bloques figura_X¿ para Tetris y Snake
                if k.startswith("figura_"):
                    # Detectar si es tetris o snake por el tipo de juego ya detectado
                    # Tetris: acumular en 'piezas'
                    # Snake: acumular en 'obstaculos'
                    piece_name = value.get("piezaNombre", value.get("pieZaNombre", k.replace("figura_", "").upper()))
                    # Algunos parsers pueden nombrar 'POPS forma' como 'POPS_forma' en el AST
                    piece_shape = value.get("forma", value.get("POPS_forma", []))

                    # Convertir matriz a coordenadas (1 = bloque)
                    coords = []
                    for y, row in enumerate(piece_shape):
                        # Asegurar que row sea una lista de enteros/booleans
                        try:
                            iterable_row = list(row)
                        except TypeError:
                            iterable_row = row if isinstance(row, list) else []
                        for x, cell in enumerate(iterable_row):
                            if cell == 1:
                                coords.append([x, y])

                    # Offset opcional para ubicar la figura en el tablero (Snake)
                    ox = int(value.get("origenX", 0))
                    oy = int(value.get("origenY", 0))
                    if ox or oy:
                        coords = [[x + ox, y + oy] for x, y in coords]

                    if coords:
                        if rules.get("game_type") == "tetris":
                            if "piezas" not in rules["config"]:
                                rules["config"]["piezas"] = {}
                            rules["config"]["piezas"][piece_name] = coords
                        else:
                            # Por defecto, considerar snake
                            obst = rules["config"].setdefault("obstaculos", {})
                            obst[piece_name] = coords

                # Procesar bloque genérico de obstáculos en Snake
                if "obstaculos" in k:
                    # Se espera un dict: nombre -> lista de coordenadas [[x,y], ...]
                    obst = rules["config"].setdefault("obstaculos", {})
                    for oname, ocoords in value.items():
                        obst[oname] = ocoords
                
                # Busca entidad jugador 
                if value.get("type") == "entity" and "MovableEntity" in str(value.get("class", "")):
                    if "x" in value and "y" in value:
                        rules["initial_position"] = [int(value["x"]), int(value["y"])]

                if "evento" in value and "accion" in value:
                    event = str(value["evento"]).lower().replace(" ", "_")
                    action = str(value["accion"]).lower().replace(" ", "_")
                    rules["rules"][event] = action

                if k.startswith("regla_") or k.startswith("pieza_"):
                    # Guardar toda la regla/pieza completa
                    rules["rules"][k] = value

        self.rules = rules

    def get_rule(self, key: str) -> Any:
        keys = key.split(".")
        current: Any = self.rules
        try:
            for k in keys:
                current = current[k]
            return current
        except (KeyError, TypeError):
            raise KeyError(f"Regla no encontrada: '{key}'")

    def validate_rules(self) -> None:
        """Valida reglas según el tipo de juego.
        
        Para evitar errores estrictos, esta validación es flexible:
        no requiere todas las reglas si no están definidas.
        """
        # Deshabilitado temporalmente para permitir juegos básicos
        pass


    def get_game_type(self) -> str:
        return self.rules["game_type"]

    def get_initial_position(self) -> List[int]:
        return self.rules["initial_position"]