# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import json, codecs

def _pick_color(dct_or_val, default=(200, 60, 60)):
    """Normalize color from several formats."""
    names = {
        'rojo': (255, 0, 0), 'red': (255, 0, 0),
        'verde': (0, 255, 0), 'green': (0, 255, 0),
        'azul': (0, 0, 255), 'blue': (0, 0, 255),
        'blanco': (255, 255, 255), 'white': (255, 255, 255),
        'negro': (0, 0, 0), 'black': (0, 0, 0),
        'amarillo': (255, 255, 0), 'yellow': (255, 255, 0),
        'gris': (128, 128, 128), 'gray': (128,128,128)
    }

    if isinstance(dct_or_val, dict):
        d = dct_or_val
        if isinstance(d.get('color'), (list, tuple)):
            c = d['color']; return (int(c[0]), int(c[1]), int(c[2]))
        if isinstance(d.get('color_lpop'), (list, tuple)):
            c = d['color_lpop']; return (int(c[0]), int(c[1]), int(c[2]))
        if all(k in d for k in ('r', 'g', 'b')):
            return (int(d['r']), int(d['g']), int(d['b']))
        if isinstance(d.get('color'), str):
            name = d.get('color').lower()
            return names.get(name, default)

    if isinstance(dct_or_val, (list, tuple)) and len(dct_or_val) >= 3:
        return (int(dct_or_val[0]), int(dct_or_val[1]), int(dct_or_val[2]))

    if isinstance(dct_or_val, str):
        s = dct_or_val.strip().lower()
        if s in names:
            return names[s]
        if s.startswith('#') and len(s) in (7, 4):
            try:
                if len(s) == 7:
                    r = int(s[1:3], 16)
                    g = int(s[3:5], 16)
                    b = int(s[5:7], 16)
                    return (r, g, b)
            except ValueError:
                pass
    return default


def ast_to_scene(ast_dict):
    """Convert a parsed AST (dict) into a visual scene.
    
    Para juegos (snake, tetris), solo procesa entidades explícitas,
    NO genera bricks/textos automáticos.
    """
    scene = {"bricks": [], "texts": [], "entities": []}
    window = None

    # If AST has explicit window info, apply it
    for name, val in ast_dict.items():
        if isinstance(val, dict) and (
            name.lower() in ('ventana', 'window') or
            set(['width', 'height']).issubset(set([k.lower() for k in val.keys()])) or
            set(['ancho', 'alto']).issubset(set([k.lower() for k in val.keys()]))):
            w = int(val.get('width', val.get('ancho', 640)))
            h = int(val.get('height', val.get('alto', 480)))
            title = val.get('title', val.get('titulo', 'Pops Game'))
            window = {"width": w, "height": h, "title": title}
            break

    # Solo procesar entidades y bricks explícitos, NO auto-generar
    for name, val in ast_dict.items():
        # skip explicit window node
        if name.lower() in ('ventana', 'window'):
            continue
            
        # If the node declares an entity, try to instantiate it
        if isinstance(val, dict) and (
            val.get('type') == 'entity' or 'class' in val or 'entity_class' in val):
            class_name = val.get('class') or val.get('entity_class')
            try:
                if class_name == 'MovableEntity' or class_name == 'movableentity':
                    try:
                        from entrega2.entities.movable_entity import MovableEntity
                    except Exception:
                        from entities.movable_entity import MovableEntity

                    ent_x = int(val.get('x', 0))
                    ent_y = int(val.get('y', 0))
                    ent_color = _pick_color(val.get('color', (255, 255, 255)))
                    instance = MovableEntity(ent_x, ent_y, ent_color)
                    scene['entities'].append(instance)
                    continue
            except Exception:
                pass

        # Solo añadir bricks si tienen coordenadas explícitas
        if isinstance(val, dict) and all(k in val for k in ('x', 'y')) and (
            ('w' in val and 'h' in val) or ('width' in val and 'height' in val)):
            w = int(val.get('w', val.get('width', 16)))
            h = int(val.get('h', val.get('height', 16)))
            color = _pick_color(val)
            scene['bricks'].append({"x": int(val['x']), "y": int(val['y']), "w": w, "h": h, "color": color})

    if window:
        scene['window'] = window
    return scene


def load_scene_from_ast_file(ast_path):
    with codecs.open(ast_path, 'r', 'utf-8') as f:
        ast_dict = json.load(f)
    return ast_to_scene(ast_dict)
