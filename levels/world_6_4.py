"""
Super Mario Bros - World 6-4
城堡关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 6-4 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 30), (32, 60), (62, 90), (92, 120), (122, 150), (152, 180)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 城堡内部 ====================
    for x in range(0, 180):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    wall_positions = []
    for y in range(0, 12):
        wall_positions.extend([(0, y), (30, y), (60, y), (90, y), (120, y), (150, y), (180, y)])
    for x, y in wall_positions:
        tiles.append({'type': TILE_HARD, 'x': x, 'y': y})

    # ==================== 平台 ====================
    platforms = [
        (5, 8, 5), (15, 6, 4), (22, 9, 5),
        (35, 8, 5), (45, 6, 4), (52, 9, 5),
        (65, 8, 5), (75, 6, 4), (82, 9, 5),
        (95, 8, 5), (105, 6, 4), (112, 9, 5),
        (125, 8, 5), (135, 6, 4), (142, 9, 5),
        (155, 8, 5), (165, 6, 4), (172, 9, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 5, ITEM_MUSHROOM),
        (25, 4, ITEM_COIN),
        (40, 5, ITEM_FIRE_FLOWER),
        (55, 4, ITEM_COIN),
        (70, 5, ITEM_STAR),
        (85, 4, ITEM_COIN),
        (100, 5, ITEM_MUSHROOM),
        (115, 4, ITEM_COIN),
        (130, 5, ITEM_FIRE_FLOWER),
        (145, 4, ITEM_COIN),
        (160, 5, ITEM_STAR),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA), (18, 11, ENEMY_GOOMBA),
        (25, 11, ENEMY_GOOMBA), (38, 11, ENEMY_GOOMBA),
        (48, 11, ENEMY_GOOMBA), (55, 11, ENEMY_GOOMBA),
        (68, 11, ENEMY_GOOMBA), (78, 11, ENEMY_GOOMBA),
        (85, 11, ENEMY_GOOMBA), (98, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA), (115, 11, ENEMY_GOOMBA),
        (128, 11, ENEMY_GOOMBA), (138, 11, ENEMY_GOOMBA),
        (145, 11, ENEMY_GOOMBA), (158, 11, ENEMY_GOOMBA),
        (168, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(45, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(75, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(105, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(135, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(165, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(172, 10, ENEMY_BOWSER))

    # ==================== 金币 ====================
    coin_positions = [
        (10, 6), (11, 6), (12, 6),
        (40, 6), (41, 6), (42, 6),
        (70, 6), (71, 6), (72, 6),
        (100, 6), (101, 6), (102, 6),
        (130, 6), (131, 6), (132, 6),
        (160, 6), (161, 6), (162, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 6-4',
        'time': 400,
        'background': 'castle',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (178, 3),
    }
