"""
Super Mario Bros - World 7-4
城堡关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 7-4 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 25), (27, 50), (52, 75), (77, 100), (102, 125), (127, 150)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 城堡内部 ====================
    for x in range(0, 150):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    wall_positions = []
    for y in range(0, 12):
        wall_positions.extend([(0, y), (25, y), (50, y), (75, y), (100, y), (125, y), (150, y)])
    for x, y in wall_positions:
        tiles.append({'type': TILE_HARD, 'x': x, 'y': y})

    # ==================== 平台 ====================
    platforms = [
        (5, 8, 4), (12, 6, 5), (18, 9, 4),
        (30, 8, 4), (37, 6, 5), (43, 9, 4),
        (55, 8, 4), (62, 6, 5), (68, 9, 4),
        (80, 8, 4), (87, 6, 5), (93, 9, 4),
        (105, 8, 4), (112, 6, 5), (118, 9, 4),
        (130, 8, 4), (137, 6, 5), (143, 9, 4),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 5, ITEM_MUSHROOM),
        (22, 4, ITEM_COIN),
        (35, 5, ITEM_FIRE_FLOWER),
        (48, 4, ITEM_COIN),
        (60, 5, ITEM_STAR),
        (72, 4, ITEM_COIN),
        (85, 5, ITEM_MUSHROOM),
        (98, 4, ITEM_COIN),
        (110, 5, ITEM_FIRE_FLOWER),
        (122, 4, ITEM_COIN),
        (135, 5, ITEM_STAR),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA), (15, 11, ENEMY_GOOMBA),
        (20, 11, ENEMY_GOOMBA), (33, 11, ENEMY_GOOMBA),
        (40, 11, ENEMY_GOOMBA), (45, 11, ENEMY_GOOMBA),
        (58, 11, ENEMY_GOOMBA), (65, 11, ENEMY_GOOMBA),
        (70, 11, ENEMY_GOOMBA), (83, 11, ENEMY_GOOMBA),
        (90, 11, ENEMY_GOOMBA), (95, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA), (115, 11, ENEMY_GOOMBA),
        (120, 11, ENEMY_GOOMBA), (133, 11, ENEMY_GOOMBA),
        (140, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(37, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(62, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(87, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(112, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(137, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(143, 10, ENEMY_BOWSER))

    # ==================== 金币 ====================
    coin_positions = [
        (10, 6), (11, 6), (12, 6),
        (35, 6), (36, 6), (37, 6),
        (60, 6), (61, 6), (62, 6),
        (85, 6), (86, 6), (87, 6),
        (110, 6), (111, 6), (112, 6),
        (135, 6), (136, 6), (137, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 7-4',
        'time': 400,
        'background': 'castle',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (148, 3),
    }
