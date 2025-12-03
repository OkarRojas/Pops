# -*- coding: utf-8 -*-
from __future__ import unicode_literals
from entrega2.config import BLACK, WHITE, KEY_ESCAPE

class GameEngine(object):
    def __init__(self, window_manager, renderer, input_handler, clock, scene=None):
        self.window = window_manager
        self.renderer = renderer
        self.input = input_handler
        self.clock = clock
        self.scene = scene or {"bricks": [], "texts": [], "entities": []}
        self.running = True
        self.on_start = None
        self.on_shutdown = None
        self.r_key_was_pressed = False  # Control para evitar reinicio múltiple

    def run(self):
        if callable(self.on_start):
            self.on_start()
        while self.window.is_running() and self.running:
            dt = self.clock.tick()
            self.process_events()
            # If the window was closed during event processing, stop before
            # attempting update/render to avoid drawing on a quit Surface.
            if not self.window.is_running() or not self.running:
                break
            self.update(dt)
            self.render()
        if callable(self.on_shutdown):
            self.on_shutdown()
        self.window.close()

    def process_events(self):
        # Delegar a InputHandler el consumo de eventos; pasar la ventana
        self.input.update(self.window)
        if self.input.is_key_pressed(KEY_ESCAPE):
            self.running = False
        
        # Detectar tecla R para reiniciar si hay game over
        if hasattr(self, 'gamelogic') and self.gamelogic is not None:
            if self.gamelogic.is_game_over():
                # Importar pygame para detectar la tecla R
                import pygame
                r_is_pressed = self.input.keys and self.input.keys[pygame.K_r]
                
                # Solo reiniciar si R está presionada Y no estaba presionada antes
                if r_is_pressed and not self.r_key_was_pressed:
                    # Reiniciar el estado del juego
                    self.gamelogic.game_state = self.gamelogic.rules_engine.initial_state()
                    # IMPORTANTE: Resetear el flag de game over en GameLogic
                    self.gamelogic._is_game_over = False
                
                # Actualizar el estado de la tecla R
                self.r_key_was_pressed = r_is_pressed
            else:
                # Si el juego no está en game over, resetear el flag
                self.r_key_was_pressed = False

    def update(self, delta_time):
        # Actualizar entidades de la escena
        for e in self.scene.get("entities", []):
            upd = getattr(e, "update", None)
            if callable(upd):
                upd(delta_time, self.input)
        
        # Actualizar lógica del juego si existe
        if hasattr(self, 'gamelogic') and self.gamelogic is not None:
            self.gamelogic.update(delta_time, self.input)
            if self.gamelogic.is_game_over():
                # El juego terminó, podrías mostrar mensaje o cerrar
                pass

    def render(self):
        self.renderer.clear(BLACK)
        
        # Dibujar bricks (bloques estáticos)
        for b in self.scene.get("bricks", []):
            self.renderer.draw_rect(b["x"], b["y"], b["w"], b["h"], b["color"])
        
        # Dibujar entidades
        for e in self.scene.get("entities", []):
            dr = getattr(e, "draw", None)
            if callable(dr):
                dr(self.renderer)
        
        # Renderizar estado del juego si existe gamelogic
        if hasattr(self, 'gamelogic') and self.gamelogic is not None:
            self._render_game_state()
        
        # Dibujar textos de la escena
        for t in self.scene.get("texts", []):
            self.renderer.draw_text(t["text"], t["x"], t["y"], t.get("size", 16), t.get("color", WHITE))
        
        self.renderer.present()
    
    def _render_game_state(self):
        """Renderiza el estado específico del juego (Snake o Tetris)."""
        game_state = self.gamelogic.get_game_state()
        
        # Detectar tipo de juego basado en las claves del estado
        if "snake" in game_state:
            self._render_snake(game_state)
        elif "board" in game_state:
            self._render_tetris(game_state)
    
    def _render_snake(self, game_state):
        """Renderiza el juego Snake."""
        # Obtener dimensiones del juego
        width = game_state.get("width", 20)
        height = game_state.get("height", 20)
        
        # Calcular tamaño de celda
        try:
            from entrega2.config import WINDOW_WIDTH, WINDOW_HEIGHT
        except:
            WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600
        
        cell_width = WINDOW_WIDTH // width
        cell_height = WINDOW_HEIGHT // height
        
        # Dibujar serpiente
        snake = game_state.get("snake", [])
        for i, (x, y) in enumerate(snake):
            # Cabeza en verde brillante, cuerpo en verde
            if i == 0:
                color = (0, 255, 0)  # Verde brillante
            else:
                color = (0, 200, 0)  # Verde
            
            self.renderer.draw_rect(
                x * cell_width,
                y * cell_height,
                cell_width - 1,
                cell_height - 1,
                color
            )
        
        # Dibujar comida
        food = game_state.get("food")
        if food:
            fx, fy = food
            self.renderer.draw_rect(
                fx * cell_width,
                fy * cell_height,
                cell_width - 1,
                cell_height - 1,
                (255, 0, 0)  # Rojo
            )
        
        # Dibujar obstáculos
        obstacles = game_state.get("obstacles", [])
        for ox, oy in obstacles:
            self.renderer.draw_rect(
                ox * cell_width,
                oy * cell_height,
                cell_width - 1,
                cell_height - 1,
                (128, 128, 128)  # Gris
            )
        
        # Dibujar puntuación
        score = game_state.get("score", 0)
        try:
            from entrega2.config import WINDOW_WIDTH
        except:
            WINDOW_WIDTH = 800
        self.renderer.draw_text(
            "Score: {}".format(score),
            WINDOW_WIDTH - 150,
            10,
            24,
            WHITE
        )
        
        # Mensaje de game over
        if game_state.get("is_game_over", False):
            try:
                from entrega2.config import WINDOW_WIDTH, WINDOW_HEIGHT
            except:
                WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600
            self.renderer.draw_text(
                "GAME OVER",
                WINDOW_WIDTH // 2 - 100,
                WINDOW_HEIGHT // 2 - 40,
                36,
                (255, 0, 0)
            )
            # Botón de reinicio
            self.renderer.draw_rect(
                WINDOW_WIDTH // 2 - 100,
                WINDOW_HEIGHT // 2 + 20,
                200,
                50,
                (60, 160, 60)
            )
            self.renderer.draw_text(
                "Presiona R para reiniciar",
                WINDOW_WIDTH // 2 - 95,
                WINDOW_HEIGHT // 2 + 35,
                18,
                (255, 255, 255)
            )
    
    def _render_tetris(self, game_state):
        """Renderiza el juego Tetris."""
        board = game_state.get("board", [])
        current_piece = game_state.get("current_piece")
        piece_pos = game_state.get("piece_pos", [0, 0])
        rotation = game_state.get("rotation", 0)
        
        # Obtener dimensiones
        if not board:
            return
        
        height = len(board)
        width = len(board[0]) if height > 0 else 10
        
        # Calcular tamaño de celda
        try:
            from entrega2.config import WINDOW_WIDTH, WINDOW_HEIGHT
        except:
            WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600
        
        cell_width = WINDOW_WIDTH // width
        cell_height = WINDOW_HEIGHT // height
        
        # Dibujar tablero
        for y in range(height):
            for x in range(width):
                if board[y][x] != 0:
                    self.renderer.draw_rect(
                        x * cell_width,
                        y * cell_height,
                        cell_width - 1,
                        cell_height - 1,
                        (100, 100, 200)  # Azul
                    )
        
        # Dibujar pieza actual
        if current_piece and hasattr(self.gamelogic, 'rules_engine'):
            rules = self.gamelogic.rules_engine
            if hasattr(rules, '_get_piece_coords'):
                coords = rules._get_piece_coords(
                    {"current_piece": current_piece, "piece_pos": piece_pos, "rotation": rotation}
                )
                for x, y in coords:
                    if 0 <= y < height:
                        self.renderer.draw_rect(
                            x * cell_width,
                            y * cell_height,
                            cell_width - 1,
                            cell_height - 1,
                            (255, 255, 0)  # Amarillo
                        )
        
        # Dibujar puntuación
        score = game_state.get("score", 0)
        lines = game_state.get("lines_cleared", 0)
        try:
            from entrega2.config import WINDOW_WIDTH
        except:
            WINDOW_WIDTH = 800
        self.renderer.draw_text(
            "Score: {}".format(score),
            WINDOW_WIDTH - 150,
            10,
            24,
            WHITE
        )
        self.renderer.draw_text(
            "Lines: {}".format(lines),
            WINDOW_WIDTH - 150,
            40,
            24,
            WHITE
        )
        
        # Mensaje de game over
        if game_state.get("is_game_over", False):
            try:
                from entrega2.config import WINDOW_WIDTH, WINDOW_HEIGHT
            except:
                WINDOW_WIDTH, WINDOW_HEIGHT = 800, 600
            self.renderer.draw_text(
                "GAME OVER",
                WINDOW_WIDTH // 2 - 100,
                WINDOW_HEIGHT // 2 - 40,
                36,
                (255, 0, 0)
            )
            # Botón de reinicio
            self.renderer.draw_rect(
                WINDOW_WIDTH // 2 - 100,
                WINDOW_HEIGHT // 2 + 20,
                200,
                50,
                (60, 160, 60)
            )
            self.renderer.draw_text(
                "Presiona R para reiniciar",
                WINDOW_WIDTH // 2 - 95,
                WINDOW_HEIGHT // 2 + 35,
                18,
                (255, 255, 255)
            )
