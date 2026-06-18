"""
Super Mario Bros - World 6-2
混合变化关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 6-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 35), (37, 70), (72, 105), (107, 140)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 多层平台 ====================
    platforms = [
        (5, 9, 5), (12, 7, 4), (18, 5, 5), (25, 8, 4),
        (40, 9, 5), (47, 7, 4), (53, 5, 5), (60, 8, 4),
        (75, 9, 5), (82, 7, 4), (88, 5, 5), (95, 8, 4),
        (110, 9, 5), (117, 7, 4), (123, 5, 5), (130, 8, 4),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (10, 4, ITEM_MUSHROOM),
        (22, 3, ITEM_COIN),
        (38, 4, ITEM_FIRE_FLOWER),
        (50, 3, ITEM_COIN),
        (68, 4, ITEM_STAR),
        (80, 3, ITEM_COIN),
        (98, 4, ITEM_MUSHROOM),
        (110, 3, ITEM_COIN),
        (128, 4, ITEM_FIRE_FLOWER),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 4), (11, 4), (21, 3), (23, 3),
        (37, 4), (39, 4), (49, 3), (51, 3),
        (67, 4), (69, 4), (79, 3), (81, 3),
        (97, 4), (99, 4), (109, 3), (111, 3),
        (127, 4), (129, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(15, 2), (45, 3), (75, 2), (105, 3), (135, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(132, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA), (18, 11, ENEMY_GOOMBA),
        (28, 11, ENEMY_GOOMBA), (38, 11, ENEMY_GOOMBA),
        (48, 11, ENEMY_GOOMBA), (58, 11, ENEMY_GOOMBA),
        (68, 11, ENEMY_GOOMBA), (78, 11, ENEMY_GOOMBA),
        (88, 11, ENEMY_GOOMBA), (98, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA), (118, 11, ENEMY_GOOMBA),
        (128, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(25, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(55, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(85, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(115, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(15, 2), (45, 3), (75, 2), (105, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (12, 5), (13, 5), (14, 5),
        (40, 5), (41, 5), (42, 5),
        (68, 5), (69, 5), (70, 5),
        (98, 5), (99, 5), (100, 5),
        (128, 5), (129, 5), (130, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 6-2',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (138, 3),
    }
