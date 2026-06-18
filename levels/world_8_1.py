"""
Super Mario Bros - World 8-1
最终世界开始
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 8-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 40), (42, 80), (82, 120), (122, 160), (162, 200)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 复杂地形 ====================
    platforms = [
        (8, 9, 5), (18, 7, 4), (25, 5, 5), (32, 8, 4),
        (48, 9, 5), (58, 7, 4), (65, 5, 5), (72, 8, 4),
        (88, 9, 5), (98, 7, 4), (105, 5, 5), (112, 8, 4),
        (128, 9, 5), (138, 7, 4), (145, 5, 5), (152, 8, 4),
        (168, 9, 5), (178, 7, 4), (185, 5, 5), (192, 8, 4),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 4, ITEM_MUSHROOM),
        (28, 3, ITEM_COIN),
        (45, 4, ITEM_FIRE_FLOWER),
        (58, 3, ITEM_COIN),
        (72, 4, ITEM_STAR),
        (88, 3, ITEM_COIN),
        (105, 4, ITEM_MUSHROOM),
        (118, 3, ITEM_COIN),
        (132, 4, ITEM_FIRE_FLOWER),
        (148, 3, ITEM_COIN),
        (162, 4, ITEM_STAR),
        (178, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (11, 4), (13, 4), (27, 3), (29, 3),
        (44, 4), (46, 4), (57, 3), (59, 3),
        (71, 4), (73, 4), (87, 3), (89, 3),
        (104, 4), (106, 4), (117, 3), (119, 3),
        (131, 4), (133, 4), (147, 3), (149, 3),
        (161, 4), (163, 4), (177, 3), (179, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(20, 3), (60, 3), (100, 3), (140, 3), (180, 3)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(190, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (10, 11, ENEMY_GOOMBA), (15, 11, ENEMY_GOOMBA),
        (22, 11, ENEMY_GOOMBA), (28, 11, ENEMY_GOOMBA),
        (35, 11, ENEMY_GOOMBA), (42, 11, ENEMY_GOOMBA),
        (50, 11, ENEMY_GOOMBA), (55, 11, ENEMY_GOOMBA),
        (62, 11, ENEMY_GOOMBA), (68, 11, ENEMY_GOOMBA),
        (75, 11, ENEMY_GOOMBA), (82, 11, ENEMY_GOOMBA),
        (90, 11, ENEMY_GOOMBA), (95, 11, ENEMY_GOOMBA),
        (102, 11, ENEMY_GOOMBA), (108, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA), (122, 11, ENEMY_GOOMBA),
        (130, 11, ENEMY_GOOMBA), (135, 11, ENEMY_GOOMBA),
        (142, 11, ENEMY_GOOMBA), (148, 11, ENEMY_GOOMBA),
        (155, 11, ENEMY_GOOMBA), (162, 11, ENEMY_GOOMBA),
        (170, 11, ENEMY_GOOMBA), (175, 11, ENEMY_GOOMBA),
        (182, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(30, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(70, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(110, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(150, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(185, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(20, 3), (60, 3), (100, 3), (140, 3), (180, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (18, 5), (19, 5), (20, 5), (21, 5), (22, 5),
        (58, 5), (59, 5), (60, 5), (61, 5), (62, 5),
        (98, 5), (99, 5), (100, 5), (101, 5), (102, 5),
        (138, 5), (139, 5), (140, 5), (141, 5), (142, 5),
        (178, 5), (179, 5), (180, 5), (181, 5), (182, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 8-1',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (198, 3),
    }
