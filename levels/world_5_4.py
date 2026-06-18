"""
Super Mario Bros - World 5-4
城堡关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 5-4 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 30), (32, 60), (62, 90), (92, 120), (122, 150)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 城堡内部 ====================
    for x in range(0, 150):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    wall_positions = []
    for y in range(0, 12):
        wall_positions.extend([(0, y), (30, y), (60, y), (90, y), (120, y), (150, y)])
    for x, y in wall_positions:
        tiles.append({'type': TILE_HARD, 'x': x, 'y': y})

    # ==================== 平台 ====================
    platforms = [
        (5, 9, 5), (15, 7, 4), (22, 8, 5),
        (35, 9, 5), (45, 7, 4), (52, 8, 5),
        (65, 9, 5), (75, 7, 4), (82, 8, 5),
        (95, 9, 5), (105, 7, 4), (112, 8, 5),
        (125, 9, 5), (135, 7, 4), (142, 8, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 6, ITEM_MUSHROOM),
        (25, 5, ITEM_COIN),
        (40, 6, ITEM_FIRE_FLOWER),
        (55, 5, ITEM_COIN),
        (70, 6, ITEM_STAR),
        (85, 5, ITEM_COIN),
        (100, 6, ITEM_MUSHROOM),
        (115, 5, ITEM_COIN),
        (130, 6, ITEM_FIRE_FLOWER),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA),
        (18, 11, ENEMY_GOOMBA),
        (25, 11, ENEMY_GOOMBA),
        (38, 11, ENEMY_GOOMBA),
        (48, 11, ENEMY_GOOMBA),
        (55, 11, ENEMY_GOOMBA),
        (68, 11, ENEMY_GOOMBA),
        (78, 11, ENEMY_GOOMBA),
        (85, 11, ENEMY_GOOMBA),
        (98, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA),
        (128, 11, ENEMY_GOOMBA),
        (138, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(45, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(75, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(105, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(135, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(142, 10, ENEMY_BOWSER))

    # ==================== 金币 ====================
    coin_positions = [
        (10, 7), (11, 7), (12, 7),
        (40, 7), (41, 7), (42, 7),
        (70, 7), (71, 7), (72, 7),
        (100, 7), (101, 7), (102, 7),
        (130, 7), (131, 7), (132, 7),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 5-4',
        'time': 400,
        'background': 'castle',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (148, 3),
    }
