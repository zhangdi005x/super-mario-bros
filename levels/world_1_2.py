"""
Super Mario Bros - World 1-2
教学关卡变化版
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 1-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 55), (57, 90), (92, 150)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 9, ITEM_COIN),
        (18, 9, ITEM_MUSHROOM),
        (25, 9, ITEM_COIN),
        (35, 9, ITEM_COIN),
        (36, 9, ITEM_COIN),
        (48, 9, ITEM_FIRE_FLOWER),
        (65, 9, ITEM_COIN),
        (78, 9, ITEM_MUSHROOM),
        (85, 9, ITEM_COIN),
        (100, 9, ITEM_COIN),
        (110, 9, ITEM_STAR),
        (120, 9, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (11, 9), (13, 9), (14, 9),
        (24, 9), (26, 9),
        (34, 9), (37, 9),
        (47, 9), (49, 9),
        (64, 9), (66, 9),
        (77, 9), (79, 9),
        (84, 9), (86, 9),
        (99, 9), (101, 9),
        (109, 9), (111, 9),
        (119, 9), (121, 9),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 平台 ====================
    platforms = [(30, 7, 5), (55, 8, 4), (75, 7, 6), (100, 8, 5), (125, 7, 4)]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 管道 ====================
    pipes = [(20, 2), (40, 3), (60, 2), (80, 3), (105, 2), (130, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(140, 6, 'right'))
    tiles.extend(create_stairs(148, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (15, 11, ENEMY_GOOMBA),
        (28, 11, ENEMY_GOOMBA),
        (38, 11, ENEMY_GOOMBA),
        (50, 11, ENEMY_GOOMBA),
        (51, 11, ENEMY_GOOMBA),
        (70, 11, ENEMY_GOOMBA),
        (72, 11, ENEMY_GOOMBA),
        (85, 11, ENEMY_GOOMBA),
        (86, 11, ENEMY_GOOMBA),
        (95, 11, ENEMY_GOOMBA),
        (96, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA),
        (116, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(35, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(88, 10, ENEMY_KOOPA))

    # ==================== 食人花 ====================
    for pipe_x, pipe_height in [(20, 2), (40, 3), (60, 2)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (10, 7), (11, 7), (12, 7),
        (30, 5), (31, 5), (32, 5), (33, 5), (34, 5),
        (65, 7), (66, 7), (67, 7),
        (90, 7), (91, 7), (92, 7),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 1-2',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (155, 3),
    }
