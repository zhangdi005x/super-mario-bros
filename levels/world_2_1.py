"""
Super Mario Bros - World 2-1
引入新敌人
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 2-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 50), (52, 90), (92, 140), (142, 190)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 9, ITEM_COIN),
        (15, 9, ITEM_MUSHROOM),
        (20, 9, ITEM_COIN),
        (30, 9, ITEM_COIN),
        (45, 9, ITEM_FIRE_FLOWER),
        (60, 9, ITEM_COIN),
        (70, 9, ITEM_MUSHROOM),
        (85, 9, ITEM_COIN),
        (100, 9, ITEM_COIN),
        (110, 9, ITEM_STAR),
        (125, 9, ITEM_COIN),
        (135, 9, ITEM_MUSHROOM),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 9), (11, 9), (14, 9), (16, 9),
        (29, 9), (31, 9),
        (44, 9), (46, 9),
        (59, 9), (61, 9),
        (69, 9), (71, 9),
        (84, 9), (86, 9),
        (99, 9), (101, 9),
        (109, 9), (111, 9),
        (124, 9), (126, 9),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 平台 ====================
    platforms = [(25, 7, 6), (55, 8, 5), (80, 7, 6), (115, 8, 5), (150, 7, 6)]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 管道 ====================
    pipes = [(18, 2), (35, 3), (50, 2), (75, 3), (100, 2), (120, 3), (145, 2), (165, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(180, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (12, 11, ENEMY_GOOMBA),
        (22, 11, ENEMY_GOOMBA),
        (23, 11, ENEMY_GOOMBA),
        (38, 11, ENEMY_GOOMBA),
        (42, 11, ENEMY_GOOMBA),
        (55, 11, ENEMY_GOOMBA),
        (56, 11, ENEMY_GOOMBA),
        (68, 11, ENEMY_GOOMBA),
        (82, 11, ENEMY_GOOMBA),
        (83, 11, ENEMY_GOOMBA),
        (95, 11, ENEMY_GOOMBA),
        (96, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA),
        (125, 11, ENEMY_GOOMBA),
        (126, 11, ENEMY_GOOMBA),
        (140, 11, ENEMY_GOOMBA),
        (155, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    # 乌龟敌人
    enemies.append(create_enemy(30, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(70, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(110, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(150, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(18, 2), (35, 3), (75, 3), (120, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (25, 5), (26, 5), (27, 5), (28, 5), (29, 5),
        (55, 6), (56, 6), (57, 6), (58, 6), (59, 6),
        (80, 5), (81, 5), (82, 5), (83, 5), (84, 5),
        (115, 6), (116, 6), (117, 6), (118, 6), (119, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 2-1',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (188, 3),
    }
