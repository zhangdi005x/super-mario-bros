"""
Super Mario Bros - World 2-2
水下关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 2-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 30), (32, 60), (62, 90), (92, 120)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 天花板 ====================
    ceiling_sections = [(0, 120)]
    for start, end in ceiling_sections:
        for x in range(start, end):
            tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})
            tiles.append({'type': TILE_HARD, 'x': x, 'y': 1})

    # ==================== 水下平台和障碍 ====================
    platforms = [
        (15, 8, 5), (25, 6, 4), (35, 9, 6),
        (45, 7, 5), (55, 8, 4), (65, 6, 6),
        (75, 9, 5), (85, 7, 4), (95, 8, 6),
        (105, 6, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 砖块（珊瑚/岩石） ====================
    brick_positions = [
        (10, 5), (11, 5), (12, 5),
        (30, 4), (31, 4), (32, 4),
        (50, 5), (51, 5), (52, 5),
        (70, 4), (71, 4), (72, 4),
        (90, 5), (91, 5), (92, 5),
        (110, 4), (111, 4), (112, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 问号砖块 ====================
    question_blocks = [
        (20, 5, ITEM_MUSHROOM),
        (40, 4, ITEM_COIN),
        (60, 5, ITEM_COIN),
        (80, 4, ITEM_FIRE_FLOWER),
        (100, 5, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人（水下敌人） ====================
    enemy_data = [
        (15, 8, ENEMY_GOOMBA),  # 水下用慢速敌人模拟
        (25, 6, ENEMY_GOOMBA),
        (35, 9, ENEMY_GOOMBA),
        (45, 7, ENEMY_GOOMBA),
        (55, 8, ENEMY_GOOMBA),
        (65, 6, ENEMY_GOOMBA),
        (75, 9, ENEMY_GOOMBA),
        (85, 7, ENEMY_GOOMBA),
        (95, 8, ENEMY_GOOMBA),
        (105, 6, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    # ==================== 金币 ====================
    coin_positions = [
        (15, 6), (16, 6), (17, 6),
        (35, 7), (36, 7), (37, 7),
        (55, 6), (56, 6), (57, 6),
        (75, 7), (76, 7), (77, 7),
        (95, 6), (96, 6), (97, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 2-2',
        'time': 400,
        'background': 'underwater',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (118, 3),
    }
