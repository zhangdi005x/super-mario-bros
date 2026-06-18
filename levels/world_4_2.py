"""
Super Mario Bros - World 4-2
水下变化关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 4-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 35), (37, 70), (72, 105), (107, 140)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 天花板 ====================
    for x in range(0, 140):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 1})

    # ==================== 水下迷宫 ====================
    maze_platforms = [
        (8, 7, 4), (15, 5, 5), (22, 8, 4), (28, 6, 5),
        (42, 7, 4), (49, 5, 5), (56, 8, 4), (62, 6, 5),
        (77, 7, 4), (84, 5, 5), (91, 8, 4), (97, 6, 5),
        (112, 7, 4), (119, 5, 5), (126, 8, 4), (132, 6, 5),
    ]
    for px, py, plen in maze_platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 砖块墙 ====================
    wall_sections = [
        (12, 4, 3), (25, 3, 4), (45, 4, 3), (58, 3, 4),
        (80, 4, 3), (93, 3, 4), (115, 4, 3), (128, 3, 4),
    ]
    for wx, wy, wlen in wall_sections:
        for i in range(wlen):
            tiles.append({'type': TILE_BRICK, 'x': wx, 'y': wy + i})

    # ==================== 问号砖块 ====================
    question_blocks = [
        (18, 4, ITEM_MUSHROOM),
        (35, 5, ITEM_COIN),
        (52, 4, ITEM_FIRE_FLOWER),
        (68, 5, ITEM_COIN),
        (88, 4, ITEM_MUSHROOM),
        (105, 5, ITEM_COIN),
        (122, 4, ITEM_STAR),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (10, 6, ENEMY_GOOMBA),
        (20, 4, ENEMY_GOOMBA),
        (30, 7, ENEMY_GOOMBA),
        (45, 6, ENEMY_GOOMBA),
        (55, 4, ENEMY_GOOMBA),
        (65, 7, ENEMY_GOOMBA),
        (80, 6, ENEMY_GOOMBA),
        (90, 4, ENEMY_GOOMBA),
        (100, 7, ENEMY_GOOMBA),
        (115, 6, ENEMY_GOOMBA),
        (125, 4, ENEMY_GOOMBA),
        (135, 7, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    # ==================== 金币 ====================
    coin_positions = [
        (15, 5), (16, 5), (17, 5),
        (42, 5), (43, 5), (44, 5),
        (77, 5), (78, 5), (79, 5),
        (112, 5), (113, 5), (114, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 4-2',
        'time': 400,
        'background': 'underwater',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (138, 3),
    }
