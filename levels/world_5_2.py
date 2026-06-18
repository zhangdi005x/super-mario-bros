"""
Super Mario Bros - World 5-2
高空变化关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 5-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 30), (33, 60), (63, 90), (93, 120)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 复杂高空平台 ====================
    platforms = [
        (5, 8, 4), (12, 6, 5), (18, 7, 4), (24, 5, 5),
        (35, 8, 4), (42, 6, 5), (48, 7, 4), (54, 5, 5),
        (65, 8, 4), (72, 6, 5), (78, 7, 4), (84, 5, 5),
        (95, 8, 4), (102, 6, 5), (108, 7, 4), (114, 5, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 4, ITEM_MUSHROOM),
        (22, 3, ITEM_COIN),
        (38, 4, ITEM_FIRE_FLOWER),
        (50, 3, ITEM_COIN),
        (68, 4, ITEM_STAR),
        (80, 3, ITEM_COIN),
        (98, 4, ITEM_MUSHROOM),
        (110, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 4), (11, 4),
        (21, 3), (23, 3),
        (37, 4), (39, 4),
        (49, 3), (51, 3),
        (67, 4), (69, 4),
        (79, 3), (81, 3),
        (97, 4), (99, 4),
        (109, 3), (111, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(115, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 7, ENEMY_GOOMBA),
        (15, 5, ENEMY_GOOMBA),
        (22, 6, ENEMY_GOOMBA),
        (32, 7, ENEMY_GOOMBA),
        (40, 5, ENEMY_GOOMBA),
        (48, 6, ENEMY_GOOMBA),
        (60, 7, ENEMY_GOOMBA),
        (68, 5, ENEMY_GOOMBA),
        (76, 6, ENEMY_GOOMBA),
        (88, 7, ENEMY_GOOMBA),
        (96, 5, ENEMY_GOOMBA),
        (104, 6, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(20, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(50, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(80, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(110, 11, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (5, 6), (6, 6), (7, 6),
        (18, 5), (19, 5), (20, 5),
        (35, 6), (36, 6), (37, 6),
        (48, 5), (49, 5), (50, 5),
        (65, 6), (66, 6), (67, 6),
        (78, 5), (79, 5), (80, 5),
        (95, 6), (96, 6), (97, 6),
        (108, 5), (109, 5), (110, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 5-2',
        'time': 400,
        'background': 'athletic',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (122, 3),
    }
