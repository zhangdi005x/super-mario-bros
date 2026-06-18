"""
Super Mario Bros - World 3-2
地下变化关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 3-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 35), (37, 70), (72, 105), (107, 140)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 天花板 ====================
    for x in range(0, 140):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    # ==================== 复杂平台布局 ====================
    platforms = [
        (5, 8, 4), (12, 6, 5), (20, 9, 3), (25, 7, 4),
        (40, 8, 4), (47, 6, 5), (55, 9, 3), (60, 7, 4),
        (75, 8, 4), (82, 6, 5), (90, 9, 3), (95, 7, 4),
        (110, 8, 4), (117, 6, 5), (125, 9, 3), (130, 7, 4),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (15, 3, ITEM_MUSHROOM),
        (30, 5, ITEM_COIN),
        (50, 3, ITEM_FIRE_FLOWER),
        (65, 5, ITEM_COIN),
        (85, 3, ITEM_STAR),
        (100, 5, ITEM_COIN),
        (120, 3, ITEM_MUSHROOM),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (14, 3), (16, 3),
        (29, 5), (31, 5),
        (49, 3), (51, 3),
        (64, 5), (66, 5),
        (84, 3), (86, 3),
        (99, 5), (101, 5),
        (119, 3), (121, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(22, 2), (52, 2), (82, 2), (112, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(132, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA),
        (15, 11, ENEMY_GOOMBA),
        (25, 11, ENEMY_GOOMBA),
        (32, 11, ENEMY_GOOMBA),
        (42, 11, ENEMY_GOOMBA),
        (50, 11, ENEMY_GOOMBA),
        (58, 11, ENEMY_GOOMBA),
        (68, 11, ENEMY_GOOMBA),
        (78, 11, ENEMY_GOOMBA),
        (85, 11, ENEMY_GOOMBA),
        (95, 11, ENEMY_GOOMBA),
        (105, 11, ENEMY_GOOMBA),
        (115, 11, ENEMY_GOOMBA),
        (125, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(28, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(58, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(88, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(118, 10, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (12, 4), (13, 4), (14, 4),
        (47, 4), (48, 4), (49, 4),
        (82, 4), (83, 4), (84, 4),
        (117, 4), (118, 4), (119, 4),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 3-2',
        'time': 400,
        'background': 'underground',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (138, 3),
    }
