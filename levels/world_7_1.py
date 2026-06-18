"""
Super Mario Bros - World 7-1
困难关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 7-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 30), (32, 55), (57, 80), (82, 105), (107, 130), (132, 160)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 复杂地形 ====================
    # 多层平台
    platforms = [
        (5, 9, 4), (12, 7, 5), (18, 5, 4), (25, 8, 3),
        (35, 9, 4), (42, 7, 5), (48, 5, 4), (55, 8, 3),
        (60, 9, 4), (67, 7, 5), (73, 5, 4), (80, 8, 3),
        (85, 9, 4), (92, 7, 5), (98, 5, 4), (105, 8, 3),
        (110, 9, 4), (117, 7, 5), (123, 5, 4), (130, 8, 3),
        (135, 9, 4), (142, 7, 5), (148, 5, 4), (155, 8, 3),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 4, ITEM_MUSHROOM),
        (20, 3, ITEM_COIN),
        (30, 6, ITEM_FIRE_FLOWER),
        (45, 4, ITEM_COIN),
        (55, 3, ITEM_STAR),
        (65, 6, ITEM_COIN),
        (80, 4, ITEM_MUSHROOM),
        (90, 3, ITEM_COIN),
        (100, 6, ITEM_FIRE_FLOWER),
        (115, 4, ITEM_COIN),
        (125, 3, ITEM_STAR),
        (135, 6, ITEM_COIN),
        (150, 4, ITEM_MUSHROOM),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 4), (11, 4), (19, 3), (21, 3),
        (29, 6), (31, 6), (44, 4), (46, 4),
        (54, 3), (56, 3), (64, 6), (66, 6),
        (79, 4), (81, 4), (89, 3), (91, 3),
        (99, 6), (101, 6), (114, 4), (116, 4),
        (124, 3), (126, 3), (134, 6), (136, 6),
        (149, 4), (151, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(15, 3), (40, 3), (65, 3), (90, 3), (115, 3), (140, 3)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(152, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA), (12, 11, ENEMY_GOOMBA),
        (20, 11, ENEMY_GOOMBA), (25, 11, ENEMY_GOOMBA),
        (35, 11, ENEMY_GOOMBA), (40, 11, ENEMY_GOOMBA),
        (48, 11, ENEMY_GOOMBA), (52, 11, ENEMY_GOOMBA),
        (60, 11, ENEMY_GOOMBA), (65, 11, ENEMY_GOOMBA),
        (72, 11, ENEMY_GOOMBA), (78, 11, ENEMY_GOOMBA),
        (85, 11, ENEMY_GOOMBA), (90, 11, ENEMY_GOOMBA),
        (98, 11, ENEMY_GOOMBA), (102, 11, ENEMY_GOOMBA),
        (110, 11, ENEMY_GOOMBA), (115, 11, ENEMY_GOOMBA),
        (122, 11, ENEMY_GOOMBA), (128, 11, ENEMY_GOOMBA),
        (135, 11, ENEMY_GOOMBA), (140, 11, ENEMY_GOOMBA),
        (148, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(30, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(55, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(80, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(105, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(130, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(150, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(15, 3), (40, 3), (65, 3), (90, 3), (115, 3), (140, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (12, 5), (13, 5), (14, 5), (15, 5), (16, 5),
        (42, 5), (43, 5), (44, 5), (45, 5), (46, 5),
        (67, 5), (68, 5), (69, 5), (70, 5), (71, 5),
        (92, 5), (93, 5), (94, 5), (95, 5), (96, 5),
        (117, 5), (118, 5), (119, 5), (120, 5), (121, 5),
        (142, 5), (143, 5), (144, 5), (145, 5), (146, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 7-1',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (158, 3),
    }
