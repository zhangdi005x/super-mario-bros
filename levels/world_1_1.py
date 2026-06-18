"""
Super Mario Bros - World 1-1
经典教学关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 1-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 69), (71, 86), (89, 153), (155, 210)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (16, 9, ITEM_COIN),
        (20, 9, ITEM_MUSHROOM),
        (21, 5, ITEM_COIN),
        (22, 9, ITEM_COIN),
        (23, 9, ITEM_FIRE_FLOWER),
        (24, 9, ITEM_COIN),
        (78, 9, ITEM_MUSHROOM),
        (94, 9, ITEM_COIN),
        (106, 9, ITEM_COIN),
        (109, 9, ITEM_COIN),
        (109, 5, ITEM_MUSHROOM),
        (112, 9, ITEM_COIN),
        (129, 9, ITEM_COIN),
        (130, 9, ITEM_COIN),
        (170, 9, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (20, 9), (22, 9), (24, 9),
        (77, 9), (79, 9),
        (80, 5), (81, 5), (82, 5), (83, 5), (84, 5), (85, 5), (86, 5), (87, 5),
        (91, 5), (92, 5), (93, 5), (94, 5),
        (100, 9), (101, 9),
        (118, 9), (121, 9), (122, 9), (123, 9),
        (128, 5), (129, 5), (130, 5), (131, 5),
        (168, 9), (169, 9), (171, 9),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(28, 2), (38, 3), (46, 4), (57, 4), (163, 2), (179, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(134, 8, 'right'))
    tiles.extend(create_stairs(148, 8, 'right'))
    tiles.extend(create_stairs(155, 8, 'left'))
    tiles.extend(create_stairs(181, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (22, 11, ENEMY_GOOMBA),
        (40, 11, ENEMY_GOOMBA),
        (51, 11, ENEMY_GOOMBA),
        (52, 11, ENEMY_GOOMBA),
        (80, 11, ENEMY_GOOMBA),
        (82, 11, ENEMY_GOOMBA),
        (97, 11, ENEMY_GOOMBA),
        (98, 11, ENEMY_GOOMBA),
        (107, 11, ENEMY_GOOMBA),
        (114, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA),
        (124, 11, ENEMY_GOOMBA),
        (125, 11, ENEMY_GOOMBA),
        (128, 11, ENEMY_GOOMBA),
        (129, 11, ENEMY_GOOMBA),
        (174, 11, ENEMY_GOOMBA),
        (175, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(107, 10, ENEMY_KOOPA))

    # ==================== 食人花 ====================
    piranha_pipes = [(28, 2), (38, 3), (46, 4), (57, 4)]
    for pipe_x, pipe_height in piranha_pipes:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (14, 7), (15, 7), (16, 7),
        (34, 7), (35, 7), (36, 7),
        (91, 7), (92, 7), (93, 7), (94, 7),
        (128, 7), (129, 7), (130, 7), (131, 7),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 1-1',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 11),
        'flagpole_pos': (198, 3),
    }
