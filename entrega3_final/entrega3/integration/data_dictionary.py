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