"""
Super Mario Bros - World 2-3
地下关卡
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 2-3 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 40), (42, 80), (82, 120), (122, 160)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 天花板 ====================
    for x in range(0, 160):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    # ==================== 地下通道 ====================
    passage_platforms = [
        (10, 6, 8), (25, 8, 6), (40, 5, 7),
        (55, 7, 8), (70, 6, 6), (85, 8, 7),
        (100, 5, 8), (115, 7, 6), (130, 6, 7),
        (145, 8, 5),
    ]
    for px, py, plen in passage_platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (15, 4, ITEM_MUSHROOM),
        (30, 5, ITEM_COIN),
        (50, 4, ITEM_FIRE_FLOWER),
        (65, 5, ITEM_COIN),
        (80, 4, ITEM_MUSHROOM),
        (95, 5, ITEM_COIN),
        (110, 4, ITEM_STAR),
        (135, 5, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (14, 4), (16, 4),
        (29, 5), (31, 5),
        (49, 4), (51, 4),
        (64, 5), (66, 5),
        (79, 4), (81, 4),
        (94, 5), (96, 5),
        (109, 4), (111, 4),
        (134, 5), (136, 5),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(20, 2), (50, 2), (80, 2), (110, 2), (140, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(150, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (12, 11, ENEMY_GOOMBA),
        (22, 11, ENEMY_GOOMBA),
        (23, 11, ENEMY_GOOMBA),
        (35, 11, ENEMY_GOOMBA),
        (45, 11, ENEMY_GOOMBA),
        (55, 11, ENEMY_GOOMBA),
        (65, 11, ENEMY_GOOMBA),
        (75, 11, ENEMY_GOOMBA),
        (85, 11, ENEMY_GOOMBA),
        (95, 11, ENEMY_GOOMBA),
        (105, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA),
        (125, 11, ENEMY_GOOMBA),
        (135, 11, ENEMY_GOOMBA),
        (145, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(40, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(90, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(130, 10, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (15, 5), (16, 5), (17, 5),
        (40, 4), (41, 4), (42, 4),
        (65, 4), (66, 4), (67, 4),
        (95, 4), (96, 4), (97, 4),
        (125, 4), (126, 4), (127, 4),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 2-3',
        'time': 400,
        'background': 'underground',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (158, 3),
    }
