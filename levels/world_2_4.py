"""
Super Mario Bros - World 2-4
城堡关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 2-4 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 35), (37, 70), (72, 105), (107, 140), (142, 170)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 城堡内部 ====================
    # 天花板
    for x in range(0, 170):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    # 墙壁
    wall_positions = []
    for y in range(0, 12):
        wall_positions.extend([(0, y), (35, y), (70, y), (105, y), (140, y), (170, y)])
    for x, y in wall_positions:
        tiles.append({'type': TILE_HARD, 'x': x, 'y': y})

    # ==================== 平台 ====================
    platforms = [
        (8, 8, 6), (20, 6, 5), (30, 9, 4),
        (45, 8, 6), (55, 6, 5), (65, 9, 4),
        (80, 8, 6), (90, 6, 5), (100, 9, 4),
        (115, 8, 6), (125, 6, 5), (135, 9, 4),
        (150, 8, 6), (160, 6, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 5, ITEM_MUSHROOM),
        (25, 4, ITEM_COIN),
        (50, 5, ITEM_FIRE_FLOWER),
        (60, 4, ITEM_COIN),
        (85, 5, ITEM_MUSHROOM),
        (95, 4, ITEM_COIN),
        (120, 5, ITEM_STAR),
        (130, 4, ITEM_COIN),
        (155, 5, ITEM_MUSHROOM),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (10, 11, ENEMY_GOOMBA),
        (18, 11, ENEMY_GOOMBA),
        (28, 11, ENEMY_GOOMBA),
        (40, 11, ENEMY_GOOMBA),
        (48, 11, ENEMY_GOOMBA),
        (58, 11, ENEMY_GOOMBA),
        (75, 11, ENEMY_GOOMBA),
        (82, 11, ENEMY_GOOMBA),
        (92, 11, ENEMY_GOOMBA),
        (110, 11, ENEMY_GOOMBA),
        (118, 11, ENEMY_GOOMBA),
        (128, 11, ENEMY_GOOMBA),
        (145, 11, ENEMY_GOOMBA),
        (152, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(55, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(90, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(125, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(160, 10, ENEMY_BOWSER))

    # ==================== 金币 ====================
    coin_positions = [
        (12, 6), (13, 6), (14, 6),
        (50, 6), (51, 6), (52, 6),
        (85, 6), (86, 6), (87, 6),
        (120, 6), (121, 6), (122, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 2-4',
        'time': 400,
        'background': 'castle',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (168, 3),
    }
