"""
Super Mario Bros - World 6-3
高空混合关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 6-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面（稀疏） ====================
    ground_sections = [(0, 18), (22, 38), (42, 58), (62, 78), (82, 98), (102, 120)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 高空平台网络 ====================
    platforms = [
        (5, 8, 4), (12, 6, 5), (18, 7, 4), (24, 5, 5),
        (30, 8, 4), (36, 6, 5), (42, 7, 4), (48, 5, 5),
        (54, 8, 4), (60, 6, 5), (66, 7, 4), (72, 5, 5),
        (78, 8, 4), (84, 6, 5), (90, 7, 4), (96, 5, 5),
        (102, 8, 4), (108, 6, 5), (114, 7, 4),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 4, ITEM_MUSHROOM),
        (22, 3, ITEM_COIN),
        (36, 4, ITEM_FIRE_FLOWER),
        (50, 3, ITEM_COIN),
        (66, 4, ITEM_STAR),
        (80, 3, ITEM_COIN),
        (96, 4, ITEM_MUSHROOM),
        (110, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 4), (11, 4), (21, 3), (23, 3),
        (35, 4), (37, 4), (49, 3), (51, 3),
        (65, 4), (67, 4), (79, 3), (81, 3),
        (95, 4), (97, 4), (109, 3), (111, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(115, 6, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 7, ENEMY_GOOMBA), (15, 5, ENEMY_GOOMBA),
        (25, 6, ENEMY_GOOMBA), (35, 7, ENEMY_GOOMBA),
        (45, 5, ENEMY_GOOMBA), (55, 6, ENEMY_GOOMBA),
        (65, 7, ENEMY_GOOMBA), (75, 5, ENEMY_GOOMBA),
        (85, 6, ENEMY_GOOMBA), (95, 7, ENEMY_GOOMBA),
        (105, 5, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(20, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(50, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(80, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(110, 11, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (5, 6), (6, 6), (7, 6), (8, 6),
        (30, 6), (31, 6), (32, 6), (33, 6),
        (54, 6), (55, 6), (56, 6), (57, 6),
        (78, 6), (79, 6), (80, 6), (81, 6),
        (102, 6), (103, 6), (104, 6), (105, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 6-3',
        'time': 400,
        'background': 'athletic',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (120, 3),
    }
