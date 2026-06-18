"""
Super Mario Bros - World 3-3
高空关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 3-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面（稀疏） ====================
    ground_sections = [(0, 15), (20, 30), (35, 50), (55, 70), (75, 90), (95, 110)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 高空平台网络 ====================
    high_platforms = [
        (5, 8, 4), (12, 6, 5), (18, 7, 4),
        (22, 5, 5), (28, 8, 4), (33, 6, 5),
        (38, 7, 4), (42, 5, 5), (48, 8, 4),
        (53, 6, 5), (58, 7, 4), (62, 5, 5),
        (68, 8, 4), (73, 6, 5), (78, 7, 4),
        (82, 5, 5), (88, 8, 4), (93, 6, 5),
        (98, 7, 4), (102, 5, 5), (108, 8, 4),
    ]
    for px, py, plen in high_platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 4, ITEM_MUSHROOM),
        (25, 3, ITEM_COIN),
        (40, 4, ITEM_FIRE_FLOWER),
        (55, 3, ITEM_COIN),
        (70, 4, ITEM_STAR),
        (85, 3, ITEM_COIN),
        (100, 4, ITEM_MUSHROOM),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 4), (11, 4),
        (24, 3), (26, 3),
        (39, 4), (41, 4),
        (54, 3), (56, 3),
        (69, 4), (71, 4),
        (84, 3), (86, 3),
        (99, 4), (101, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(105, 6, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 7, ENEMY_GOOMBA),
        (15, 5, ENEMY_GOOMBA),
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
        (5, 6), (6, 6), (7, 6),
        (22, 4), (23, 4), (24, 4),
        (38, 5), (39, 5), (40, 5),
        (53, 4), (54, 4), (55, 4),
        (68, 5), (69, 5), (70, 5),
        (82, 4), (83, 4), (84, 4),
        (98, 5), (99, 5), (100, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 3-3',
        'time': 400,
        'background': 'athletic',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (112, 3),
    }
