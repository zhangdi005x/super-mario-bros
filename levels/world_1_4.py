"""
Super Mario Bros - World 1-4
城堡关卡 - Boss战
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 1-4 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 40), (42, 80), (82, 120), (122, 160)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 城堡内部平台 ====================
    platforms = [
        (10, 9, 8), (25, 7, 6), (35, 8, 5),
        (50, 9, 8), (65, 7, 6), (75, 8, 5),
        (90, 9, 8), (105, 7, 6), (115, 8, 5),
        (130, 9, 8), (145, 7, 6), (155, 8, 5),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 岩浆坑（用空隙表示） ====================
    # 地面已在ground_sections中定义

    # ==================== 砖块（城堡墙） ====================
    wall_positions = []
    for y in range(4, 12):
        wall_positions.extend([(0, y), (40, y), (80, y), (120, y), (160, y)])
    for x, y in wall_positions:
        tiles.append({'type': TILE_HARD, 'x': x, 'y': y})

    # ==================== 问号砖块 ====================
    question_blocks = [
        (15, 6, ITEM_MUSHROOM),
        (30, 5, ITEM_COIN),
        (55, 6, ITEM_FIRE_FLOWER),
        (70, 5, ITEM_COIN),
        (95, 6, ITEM_MUSHROOM),
        (110, 5, ITEM_COIN),
        (135, 6, ITEM_STAR),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 敌人 ====================
    enemy_data = [
        (12, 11, ENEMY_GOOMBA),
        (18, 11, ENEMY_GOOMBA),
        (28, 11, ENEMY_GOOMBA),
        (35, 11, ENEMY_GOOMBA),
        (52, 11, ENEMY_GOOMBA),
        (58, 11, ENEMY_GOOMBA),
        (68, 11, ENEMY_GOOMBA),
        (75, 11, ENEMY_GOOMBA),
        (92, 11, ENEMY_GOOMBA),
        (98, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA),
        (132, 11, ENEMY_GOOMBA),
        (138, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    # 锤子兄弟
    enemies.append(create_enemy(70, 8, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(110, 8, ENEMY_HAMMER_BRO))

    # 库巴 Boss
    enemies.append(create_enemy(150, 10, ENEMY_BOWSER))

    # ==================== 金币 ====================
    coin_positions = [
        (15, 7), (16, 7), (17, 7),
        (55, 7), (56, 7), (57, 7),
        (95, 7), (96, 7), (97, 7),
        (135, 7), (136, 7), (137, 7),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 1-4',
        'time': 400,
        'background': 'castle',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (158, 3),
    }
