"""
Super Mario Bros - World 8-3
最终世界困难关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 8-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 30), (32, 60), (62, 90), (92, 120), (122, 150)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 极复杂地形 ====================
    platforms = [
        (5, 9, 3), (10, 7, 4), (15, 5, 3), (20, 8, 4), (25, 6, 3),
        (35, 9, 3), (40, 7, 4), (45, 5, 3), (50, 8, 4), (55, 6, 3),
        (65, 9, 3), (70, 7, 4), (75, 5, 3), (80, 8, 4), (85, 6, 3),
        (95, 9, 3), (100, 7, 4), (105, 5, 3), (110, 8, 4), (115, 6, 3),
        (125, 9, 3), (130, 7, 4), (135, 5, 3), (140, 8, 4), (145, 6, 3),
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
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(12, 3), (42, 3), (72, 3), (102, 3), (132, 3)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(142, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (6, 11, ENEMY_GOOMBA), (10, 11, ENEMY_GOOMBA),
        (14, 11, ENEMY_GOOMBA), (18, 11, ENEMY_GOOMBA),
        (22, 11, ENEMY_GOOMBA), (26, 11, ENEMY_GOOMBA),
        (34, 11, ENEMY_GOOMBA), (38, 11, ENEMY_GOOMBA),
        (42, 11, ENEMY_GOOMBA), (46, 11, ENEMY_GOOMBA),
        (50, 11, ENEMY_GOOMBA), (54, 11, ENEMY_GOOMBA),
        (64, 11, ENEMY_GOOMBA), (68, 11, ENEMY_GOOMBA),
        (72, 11, ENEMY_GOOMBA), (76, 11, ENEMY_GOOMBA),
        (80, 11, ENEMY_GOOMBA), (84, 11, ENEMY_GOOMBA),
        (94, 11, ENEMY_GOOMBA), (98, 11, ENEMY_GOOMBA),
        (102, 11, ENEMY_GOOMBA), (106, 11, ENEMY_GOOMBA),
        (110, 11, ENEMY_GOOMBA), (114, 11, ENEMY_GOOMBA),
        (124, 11, ENEMY_GOOMBA), (128, 11, ENEMY_GOOMBA),
        (132, 11, ENEMY_GOOMBA), (136, 11, ENEMY_GOOMBA),
        (140, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(20, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(50, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(80, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(110, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(140, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(12, 3), (42, 3), (72, 3), (102, 3), (132, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (10, 5), (11, 5), (12, 5), (13, 5), (14, 5),
        (40, 5), (41, 5), (42, 5), (43, 5), (44, 5),
        (70, 5), (71, 5), (72, 5), (73, 5), (74, 5),
        (100, 5), (101, 5), (102, 5), (103, 5), (104, 5),
        (130, 5), (131, 5), (132, 5), (133, 5), (134, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 8-3',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (148, 3),
    }
