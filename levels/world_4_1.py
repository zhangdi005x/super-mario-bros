"""
Super Mario Bros - World 4-1
水下世界
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 4-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 40), (42, 80), (82, 120), (122, 160)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 天花板 ====================
    for x in range(0, 160):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 1})

    # ==================== 水下地形 ====================
    platforms = [
        (10, 8, 6), (22, 6, 5), (32, 9, 4),
        (50, 8, 6), (62, 6, 5), (72, 9, 4),
        (90, 8, 6), (102, 6, 5), (112, 9, 4),
        (130, 8, 6), (142, 6, 5), (152, 9, 4),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 珊瑚/岩石 ====================
    rock_positions = [
        (15, 5), (16, 5), (17, 5),
        (35, 4), (36, 4), (37, 4),
        (55, 5), (56, 5), (57, 5),
        (75, 4), (76, 4), (77, 4),
        (95, 5), (96, 5), (97, 5),
        (115, 4), (116, 4), (117, 4),
        (135, 5), (136, 5), (137, 5),
    ]
    for x, y in rock_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 问号砖块 ====================
    question_blocks = [
        (20, 4, ITEM_MUSHROOM),
        (40, 5, ITEM_COIN),
        (60, 4, ITEM_FIRE_FLOWER),
        (80, 5, ITEM_COIN),
        (100, 4, ITEM_MUSHROOM),
        (120, 5, ITEM_COIN),
        (140, 4, ITEM_STAR),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (12, 7, ENEMY_GOOMBA),
        (25, 5, ENEMY_GOOMBA),
        (35, 8, ENEMY_GOOMBA),
        (52, 7, ENEMY_GOOMBA),
        (65, 5, ENEMY_GOOMBA),
        (75, 8, ENEMY_GOOMBA),
        (92, 7, ENEMY_GOOMBA),
        (105, 5, ENEMY_GOOMBA),
        (115, 8, ENEMY_GOOMBA),
        (132, 7, ENEMY_GOOMBA),
        (145, 5, ENEMY_GOOMBA),
        (155, 8, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    # ==================== 金币 ====================
    coin_positions = [
        (15, 6), (16, 6), (17, 6),
        (35, 5), (36, 5), (37, 5),
        (55, 6), (56, 6), (57, 6),
        (75, 5), (76, 5), (77, 5),
        (95, 6), (96, 6), (97, 6),
        (115, 5), (116, 5), (117, 5),
        (135, 6), (136, 6), (137, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 4-1',
        'time': 400,
        'background': 'underwater',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (158, 3),
    }
