"""
Super Mario Bros - World 8-4
最终城堡关卡 - 最终Boss战
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 8-4 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 25), (27, 50), (52, 75), (77, 100), (102, 125), (127, 150), (152, 180)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 最终城堡内部 ====================
    for x in range(0, 180):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    wall_positions = []
    for y in range(0, 12):
        wall_positions.extend([(0, y), (25, y), (50, y), (75, y), (100, y), (125, y), (150, y), (180, y)])
    for x, y in wall_positions:
        tiles.append({'type': TILE_HARD, 'x': x, 'y': y})

    # ==================== 极复杂平台 ====================
    platforms = [
        (5, 9, 4), (10, 7, 5), (16, 5, 4), (22, 8, 3),
        (30, 9, 4), (35, 7, 5), (41, 5, 4), (47, 8, 3),
        (55, 9, 4), (60, 7, 5), (66, 5, 4), (72, 8, 3),
        (80, 9, 4), (85, 7, 5), (91, 5, 4), (97, 8, 3),
        (105, 9, 4), (110, 7, 5), (116, 5, 4), (122, 8, 3),
        (130, 9, 4), (135, 7, 5), (141, 5, 4), (147, 8, 3),
        (155, 9, 4), (160, 7, 5), (166, 5, 4), (172, 8, 3),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (8, 4, ITEM_MUSHROOM),
        (18, 3, ITEM_COIN),
        (32, 4, ITEM_FIRE_FLOWER),
        (45, 3, ITEM_COIN),
        (58, 4, ITEM_STAR),
        (68, 3, ITEM_COIN),
        (82, 4, ITEM_MUSHROOM),
        (95, 3, ITEM_COIN),
        (108, 4, ITEM_FIRE_FLOWER),
        (118, 3, ITEM_COIN),
        (132, 4, ITEM_STAR),
        (145, 3, ITEM_COIN),
        (158, 4, ITEM_MUSHROOM),
        (168, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (7, 4), (9, 4), (17, 3), (19, 3),
        (31, 4), (33, 4), (44, 3), (46, 3),
        (57, 4), (59, 4), (67, 3), (69, 3),
        (81, 4), (83, 4), (94, 3), (96, 3),
        (107, 4), (109, 4), (117, 3), (119, 3),
        (131, 4), (133, 4), (144, 3), (146, 3),
        (157, 4), (159, 4), (167, 3), (169, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA), (13, 11, ENEMY_GOOMBA),
        (18, 11, ENEMY_GOOMBA), (23, 11, ENEMY_GOOMBA),
        (33, 11, ENEMY_GOOMBA), (38, 11, ENEMY_GOOMBA),
        (43, 11, ENEMY_GOOMBA), (48, 11, ENEMY_GOOMBA),
        (58, 11, ENEMY_GOOMBA), (63, 11, ENEMY_GOOMBA),
        (68, 11, ENEMY_GOOMBA), (73, 11, ENEMY_GOOMBA),
        (83, 11, ENEMY_GOOMBA), (88, 11, ENEMY_GOOMBA),
        (93, 11, ENEMY_GOOMBA), (98, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA), (113, 11, ENEMY_GOOMBA),
        (118, 11, ENEMY_GOOMBA), (123, 11, ENEMY_GOOMBA),
        (133, 11, ENEMY_GOOMBA), (138, 11, ENEMY_GOOMBA),
        (143, 11, ENEMY_GOOMBA), (148, 11, ENEMY_GOOMBA),
        (158, 11, ENEMY_GOOMBA), (163, 11, ENEMY_GOOMBA),
        (168, 11, ENEMY_GOOMBA), (173, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    # 锤子兄弟
    enemies.append(create_enemy(35, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(60, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(85, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(110, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(135, 6, ENEMY_HAMMER_BRO))
    enemies.append(create_enemy(160, 6, ENEMY_HAMMER_BRO))

    # 最终Boss库巴
    enemies.append(create_enemy(172, 10, ENEMY_BOWSER))

    # ==================== 金币 ====================
    coin_positions = [
        (10, 5), (11, 5), (12, 5), (13, 5), (14, 5),
        (35, 5), (36, 5), (37, 5), (38, 5), (39, 5),
        (60, 5), (61, 5), (62, 5), (63, 5), (64, 5),
        (85, 5), (86, 5), (87, 5), (88, 5), (89, 5),
        (110, 5), (111, 5), (112, 5), (113, 5), (114, 5),
        (135, 5), (136, 5), (137, 5), (138, 5), (139, 5),
        (160, 5), (161, 5), (162, 5), (163, 5), (164, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 8-4',
        'time': 400,
        'background': 'castle',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (178, 3),
    }
