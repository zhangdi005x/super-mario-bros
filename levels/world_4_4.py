"""
Super Mario Bros - World 4-4
城堡关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 4-4 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 35), (37, 70), (72, 105), (107, 140), (142, 175)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 城堡内部 ====================
    for x in range(0, 175):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    wall_positions = []
    for y in range(0, 12):
        wall_positions.extend([(0, y), (35, y), (70, y), (105, y), (140, y), (175, y)])
    for x, y in wall_positions:
        tiles.append({'type': TILE_HARD, 'x': x, 'y': y})

    # ==================== 平台 ====================
    platforms = [
        (8, 8, 5), (18, 6, 4), (25, 9, 5),
        (42, 8, 5), (52, 6, 4), (59, 9, 5),
        (77, 8, 5), (87, 6, 4), (94, 9, 5),
        (112, 8, 5), (122, 6, 4), (129, 9, 5),
        (147, 8, 5), (157, 6, 4), (164, 9, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 5, ITEM_MUSHROOM),
        (28, 4, ITEM_COIN),
        (47, 5, ITEM_FIRE_FLOWER),
        (62, 4, ITEM_COIN),
        (82, 5, ITEM_MUSHROOM),
        (97, 4, ITEM_COIN),
        (117, 5, ITEM_STAR),
        (132, 4, ITEM_COIN),
        (152, 5, ITEM_MUSHROOM),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (10, 11, ENEMY_GOOMBA),
        (20, 11, ENEMY_GOOMBA),
        (28, 11, ENEMY_GOOMBA),
        (45, 11, ENEMY_GOOMBA),
        (55, 11, ENEMY_GOOMBA),
        (62, 11, ENEMY_GOOMBA),
        (80, 11, ENEMY_GOOMBA),
        (90, 11, ENEMY_GOOMBA),
        (97, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA),
        (125, 11, ENEMY_GOOMBA),
        (132, 11, ENEMY_GOOMBA),
        (150, 11, ENEMY_GOOMBA),
        (160, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(52, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(87, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(122, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(157, 5, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(165, 10, ENEMY_BOWSER))

    # ==================== 金币 ====================
    coin_positions = [
        (12, 6), (13, 6), (14, 6),
        (47, 6), (48, 6), (49, 6),
        (82, 6), (83, 6), (84, 6),
        (117, 6), (118, 6), (119, 6),
        (152, 6), (153, 6), (154, 6),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 4-4',
        'time': 400,
        'background': 'castle',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (173, 3),
    }
