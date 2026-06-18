"""
Super Mario Bros - World 5-1
高空世界
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 5-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 25), (28, 50), (53, 75), (78, 100), (103, 125), (128, 155)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 高空平台 ====================
    high_platforms = [
        (8, 7, 5), (15, 5, 4), (22, 8, 5),
        (32, 7, 5), (39, 5, 4), (46, 8, 5),
        (56, 7, 5), (63, 5, 4), (70, 8, 5),
        (82, 7, 5), (89, 5, 4), (96, 8, 5),
        (106, 7, 5), (113, 5, 4), (120, 8, 5),
        (132, 7, 5), (139, 5, 4), (146, 8, 5),
    ]
    for px, py, plen in high_platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 4, ITEM_MUSHROOM),
        (25, 3, ITEM_COIN),
        (40, 4, ITEM_FIRE_FLOWER),
        (55, 3, ITEM_COIN),
        (70, 4, ITEM_STAR),
        (85, 3, ITEM_COIN),
        (100, 4, ITEM_MUSHROOM),
        (115, 3, ITEM_COIN),
        (130, 4, ITEM_FIRE_FLOWER),
        (145, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (11, 4), (13, 4),
        (24, 3), (26, 3),
        (39, 4), (41, 4),
        (54, 3), (56, 3),
        (69, 4), (71, 4),
        (84, 3), (86, 3),
        (99, 4), (101, 4),
        (114, 3), (116, 3),
        (129, 4), (131, 4),
        (144, 3), (146, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(148, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (10, 6, ENEMY_GOOMBA),
        (18, 4, ENEMY_GOOMBA),
        (28, 7, ENEMY_GOOMBA),
        (38, 6, ENEMY_GOOMBA),
        (48, 4, ENEMY_GOOMBA),
        (58, 7, ENEMY_GOOMBA),
        (68, 6, ENEMY_GOOMBA),
        (78, 4, ENEMY_GOOMBA),
        (88, 7, ENEMY_GOOMBA),
        (98, 6, ENEMY_GOOMBA),
        (108, 4, ENEMY_GOOMBA),
        (118, 7, ENEMY_GOOMBA),
        (128, 6, ENEMY_GOOMBA),
        (138, 4, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(25, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(55, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(85, 11, ENEMY_KOOPA))
    enemies.append(create_enemy(115, 11, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (8, 5), (9, 5), (10, 5),
        (32, 5), (33, 5), (34, 5),
        (56, 5), (57, 5), (58, 5),
        (82, 5), (83, 5), (84, 5),
        (106, 5), (107, 5), (108, 5),
        (132, 5), (133, 5), (134, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 5-1',
        'time': 400,
        'background': 'athletic',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (155, 3),
    }
