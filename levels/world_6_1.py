"""
Super Mario Bros - World 6-1
混合关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 6-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 40), (42, 80), (82, 120), (122, 160), (162, 200)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 混合地形 ====================
    # 地面平台
    platforms_low = [(10, 9, 6), (30, 9, 5), (50, 9, 6), (70, 9, 5),
                     (90, 9, 6), (110, 9, 5), (130, 9, 6), (150, 9, 5), (170, 9, 6)]
    for px, py, plen in platforms_low:
        tiles.extend(create_platform(px, py, plen))

    # 高空平台
    platforms_high = [(15, 6, 5), (35, 5, 4), (55, 6, 5), (75, 5, 4),
                      (95, 6, 5), (115, 5, 4), (135, 6, 5), (155, 5, 4), (175, 6, 5)]
    for px, py, plen in platforms_high:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 4, ITEM_MUSHROOM),
        (25, 8, ITEM_COIN),
        (42, 4, ITEM_FIRE_FLOWER),
        (55, 8, ITEM_COIN),
        (72, 4, ITEM_STAR),
        (85, 8, ITEM_COIN),
        (102, 4, ITEM_MUSHROOM),
        (115, 8, ITEM_COIN),
        (132, 4, ITEM_FIRE_FLOWER),
        (145, 8, ITEM_COIN),
        (162, 4, ITEM_STAR),
        (175, 8, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (11, 4), (13, 4), (24, 8), (26, 8),
        (41, 4), (43, 4), (54, 8), (56, 8),
        (71, 4), (73, 4), (84, 8), (86, 8),
        (101, 4), (103, 4), (114, 8), (116, 8),
        (131, 4), (133, 4), (144, 8), (146, 8),
        (161, 4), (163, 4), (174, 8), (176, 8),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(20, 2), (60, 3), (100, 2), (140, 3), (180, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(190, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (15, 11, ENEMY_GOOMBA), (25, 11, ENEMY_GOOMBA),
        (35, 11, ENEMY_GOOMBA), (45, 11, ENEMY_GOOMBA),
        (55, 11, ENEMY_GOOMBA), (65, 11, ENEMY_GOOMBA),
        (75, 11, ENEMY_GOOMBA), (85, 11, ENEMY_GOOMBA),
        (95, 11, ENEMY_GOOMBA), (105, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA), (125, 11, ENEMY_GOOMBA),
        (135, 11, ENEMY_GOOMBA), (145, 11, ENEMY_GOOMBA),
        (155, 11, ENEMY_GOOMBA), (165, 11, ENEMY_GOOMBA),
        (175, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(30, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(70, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(110, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(150, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(185, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(20, 2), (60, 3), (100, 2), (140, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (15, 5), (16, 5), (17, 5), (18, 5), (19, 5),
        (55, 5), (56, 5), (57, 5), (58, 5), (59, 5),
        (95, 5), (96, 5), (97, 5), (98, 5), (99, 5),
        (135, 5), (136, 5), (137, 5), (138, 5), (139, 5),
        (175, 5), (176, 5), (177, 5), (178, 5), (179, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 6-1',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (198, 3),
    }
