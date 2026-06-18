"""
Super Mario Bros - World 4-3
水上跳跃关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 4-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面（稀疏，模拟水面平台） ====================
    ground_sections = [(0, 12), (15, 25), (28, 38), (42, 52), (56, 66), (70, 80), (84, 94), (98, 110)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 浮动平台 ====================
    float_platforms = [
        (8, 8, 4), (14, 6, 5), (20, 7, 4), (26, 5, 5),
        (32, 8, 4), (38, 6, 5), (44, 7, 4), (50, 5, 5),
        (56, 8, 4), (62, 6, 5), (68, 7, 4), (74, 5, 5),
        (80, 8, 4), (86, 6, 5), (92, 7, 4), (98, 5, 5),
        (104, 8, 4),
    ]
    for px, py, plen in float_platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 4, ITEM_MUSHROOM),
        (25, 3, ITEM_COIN),
        (38, 4, ITEM_FIRE_FLOWER),
        (50, 3, ITEM_COIN),
        (62, 4, ITEM_STAR),
        (75, 3, ITEM_COIN),
        (88, 4, ITEM_MUSHROOM),
        (100, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (11, 4), (13, 4),
        (24, 3), (26, 3),
        (37, 4), (39, 4),
        (49, 3), (51, 3),
        (61, 4), (63, 4),
        (74, 3), (76, 3),
        (87, 4), (89, 4),
        (99, 3), (101, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(105, 6, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (10, 7, ENEMY_GOOMBA),
        (18, 5, ENEMY_GOOMBA),
        (25, 6, ENEMY_GOOMBA),
        (35, 7, ENEMY_GOOMBA),
        (45, 5, ENEMY_GOOMBA),
        (55, 6, ENEMY_GOOMBA),
        (65, 7, ENEMY_GOOMBA),
        (75, 5, ENEMY_GOOMBA),
        (85, 6, ENEMY_GOOMBA),
        (95, 7, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(30, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(60, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(90, 11, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (8, 6), (9, 6), (10, 6),
        (20, 5), (21, 5), (22, 5),
        (32, 6), (33, 6), (34, 6),
        (44, 5), (45, 5), (46, 5),
        (56, 6), (57, 6), (58, 6),
        (68, 5), (69, 5), (70, 5),
        (80, 6), (81, 6), (82, 6),
        (92, 5), (93, 5), (94, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 4-3',
        'time': 400,
        'background': 'athletic',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (112, 3),
    }
