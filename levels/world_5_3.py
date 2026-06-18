"""
Super Mario Bros - World 5-3
地下高空混合关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 5-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 20), (23, 40), (43, 60), (63, 80), (83, 100), (103, 120)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 天花板 ====================
    for x in range(0, 120):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    # ==================== 平台网络 ====================
    platforms = [
        (5, 8, 4), (12, 6, 5), (18, 7, 4),
        (25, 8, 4), (32, 6, 5), (38, 7, 4),
        (45, 8, 4), (52, 6, 5), (58, 7, 4),
        (65, 8, 4), (72, 6, 5), (78, 7, 4),
        (85, 8, 4), (92, 6, 5), (98, 7, 4),
        (105, 8, 4), (112, 6, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 4, ITEM_MUSHROOM),
        (20, 3, ITEM_COIN),
        (35, 4, ITEM_FIRE_FLOWER),
        (50, 3, ITEM_COIN),
        (65, 4, ITEM_STAR),
        (80, 3, ITEM_COIN),
        (95, 4, ITEM_MUSHROOM),
        (110, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 4), (11, 4),
        (19, 3), (21, 3),
        (34, 4), (36, 4),
        (49, 3), (51, 3),
        (64, 4), (66, 4),
        (79, 3), (81, 3),
        (94, 4), (96, 4),
        (109, 3), (111, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(113, 7, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 7, ENEMY_GOOMBA),
        (15, 5, ENEMY_GOOMBA),
        (22, 6, ENEMY_GOOMBA),
        (30, 7, ENEMY_GOOMBA),
        (38, 5, ENEMY_GOOMBA),
        (45, 6, ENEMY_GOOMBA),
        (55, 7, ENEMY_GOOMBA),
        (62, 5, ENEMY_GOOMBA),
        (70, 6, ENEMY_GOOMBA),
        (80, 7, ENEMY_GOOMBA),
        (88, 5, ENEMY_GOOMBA),
        (95, 6, ENEMY_GOOMBA),
        (105, 7, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(25, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(55, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(85, 11, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (5, 6), (6, 6), (7, 6),
        (25, 6), (26, 6), (27, 6),
        (45, 6), (46, 6), (47, 6),
        (65, 6), (66, 6), (67, 6),
        (85, 6), (86, 6), (87, 6),
        (105, 6), (106, 6), (107, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 5-3',
        'time': 400,
        'background': 'underground',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (118, 3),
    }
