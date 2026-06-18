"""
Super Mario Bros - World 7-3
困难高空关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 7-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面（稀疏） ====================
    ground_sections = [(0, 15), (18, 30), (33, 45), (48, 60), (63, 75), (78, 90), (93, 110)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 高空平台网络 ====================
    platforms = [
        (5, 8, 3), (10, 6, 4), (15, 7, 3), (20, 5, 4),
        (25, 8, 3), (30, 6, 4), (35, 7, 3), (40, 5, 4),
        (45, 8, 3), (50, 6, 4), (55, 7, 3), (60, 5, 4),
        (65, 8, 3), (70, 6, 4), (75, 7, 3), (80, 5, 4),
        (85, 8, 3), (90, 6, 4), (95, 7, 3), (100, 5, 4),
        (105, 8, 3),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (8, 4, ITEM_MUSHROOM),
        (18, 3, ITEM_COIN),
        (30, 4, ITEM_FIRE_FLOWER),
        (42, 3, ITEM_COIN),
        (55, 4, ITEM_STAR),
        (68, 3, ITEM_COIN),
        (80, 4, ITEM_MUSHROOM),
        (92, 3, ITEM_COIN),
        (105, 4, ITEM_FIRE_FLOWER),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (7, 4), (9, 4), (17, 3), (19, 3),
        (29, 4), (31, 4), (41, 3), (43, 3),
        (54, 4), (56, 4), (67, 3), (69, 3),
        (79, 4), (81, 4), (91, 3), (93, 3),
        (104, 4), (106, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(105, 6, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (7, 7, ENEMY_GOOMBA), (12, 5, ENEMY_GOOMBA),
        (18, 6, ENEMY_GOOMBA), (25, 7, ENEMY_GOOMBA),
        (32, 5, ENEMY_GOOMBA), (38, 6, ENEMY_GOOMBA),
        (45, 7, ENEMY_GOOMBA), (52, 5, ENEMY_GOOMBA),
        (58, 6, ENEMY_GOOMBA), (65, 7, ENEMY_GOOMBA),
        (72, 5, ENEMY_GOOMBA), (78, 6, ENEMY_GOOMBA),
        (85, 7, ENEMY_GOOMBA), (92, 5, ENEMY_GOOMBA),
        (98, 6, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(15, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(40, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(65, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(90, 11, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (5, 6), (6, 6), (7, 6), (8, 6), (9, 6),
        (25, 6), (26, 6), (27, 6), (28, 6), (29, 6),
        (45, 6), (46, 6), (47, 6), (48, 6), (49, 6),
        (65, 6), (66, 6), (67, 6), (68, 6), (69, 6),
        (85, 6), (86, 6), (87, 6), (88, 6), (89, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 7-3',
        'time': 400,
        'background': 'athletic',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (110, 3),
    }
