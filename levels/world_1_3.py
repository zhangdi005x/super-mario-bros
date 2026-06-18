"""
Super Mario Bros - World 1-3
高空关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 1-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面（有限） ====================
    ground_sections = [(0, 20), (25, 35), (40, 55), (60, 80), (85, 110)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 高空平台 ====================
    high_platforms = [
        (10, 8, 6), (22, 7, 5), (30, 6, 4),
        (38, 8, 5), (45, 7, 6), (52, 6, 4),
        (60, 8, 5), (68, 7, 6), (75, 6, 4),
        (82, 8, 5), (90, 7, 6), (95, 6, 5),
        (102, 8, 4),
    ]
    for px, py, plen in high_platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (15, 5, ITEM_MUSHROOM),
        (28, 4, ITEM_COIN),
        (42, 5, ITEM_COIN),
        (55, 4, ITEM_FIRE_FLOWER),
        (70, 5, ITEM_COIN),
        (88, 4, ITEM_MUSHROOM),
        (100, 5, ITEM_STAR),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (14, 5), (16, 5), (17, 5),
        (27, 4), (29, 4),
        (41, 5), (43, 5),
        (54, 4), (56, 4),
        (69, 5), (71, 5),
        (87, 4), (89, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(18, 2), (48, 2), (78, 2), (105, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(108, 6, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (12, 7, ENEMY_GOOMBA),
        (24, 6, ENEMY_GOOMBA),
        (32, 5, ENEMY_GOOMBA),
        (44, 7, ENEMY_GOOMBA),
        (50, 6, ENEMY_GOOMBA),
        (65, 7, ENEMY_GOOMBA),
        (72, 6, ENEMY_GOOMBA),
        (85, 7, ENEMY_GOOMBA),
        (92, 6, ENEMY_GOOMBA),
        (98, 5, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(35, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(68, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(95, 11, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (12, 6), (13, 6), (14, 6),
        (25, 5), (26, 5),
        (45, 5), (46, 5), (47, 5),
        (65, 5), (66, 5), (67, 5),
        (90, 5), (91, 5), (92, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 1-3',
        'time': 400,
        'background': 'athletic',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (115, 3),
    }
