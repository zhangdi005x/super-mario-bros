"""
Super Mario Bros - World 3-1
地下世界
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 3-1 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 45), (47, 90), (92, 135), (137, 180)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 天花板 ====================
    for x in range(0, 180):
        tiles.append({'type': TILE_HARD, 'x': x, 'y': 0})

    # ==================== 平台 ====================
    platforms = [
        (8, 7, 6), (20, 5, 5), (30, 8, 6),
        (50, 7, 6), (62, 5, 5), (72, 8, 6),
        (95, 7, 6), (107, 5, 5), (117, 8, 6),
        (140, 7, 6), (152, 5, 5), (162, 8, 6),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (12, 4, ITEM_MUSHROOM),
        (25, 6, ITEM_COIN),
        (40, 4, ITEM_FIRE_FLOWER),
        (55, 6, ITEM_COIN),
        (70, 4, ITEM_MUSHROOM),
        (85, 6, ITEM_COIN),
        (100, 4, ITEM_STAR),
        (115, 6, ITEM_COIN),
        (130, 4, ITEM_MUSHROOM),
        (145, 6, ITEM_COIN),
        (160, 4, ITEM_FIRE_FLOWER),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (11, 4), (13, 4),
        (24, 6), (26, 6),
        (39, 4), (41, 4),
        (54, 6), (56, 6),
        (69, 4), (71, 4),
        (84, 6), (86, 6),
        (99, 4), (101, 4),
        (114, 6), (116, 6),
        (129, 4), (131, 4),
        (144, 6), (146, 6),
        (159, 4), (161, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(15, 2), (45, 2), (75, 2), (105, 2), (135, 2), (165, 2)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(170, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (10, 11, ENEMY_GOOMBA),
        (18, 11, ENEMY_GOOMBA),
        (22, 11, ENEMY_GOOMBA),
        (32, 11, ENEMY_GOOMBA),
        (38, 11, ENEMY_GOOMBA),
        (52, 11, ENEMY_GOOMBA),
        (58, 11, ENEMY_GOOMBA),
        (65, 11, ENEMY_GOOMBA),
        (80, 11, ENEMY_GOOMBA),
        (88, 11, ENEMY_GOOMBA),
        (95, 11, ENEMY_GOOMBA),
        (110, 11, ENEMY_GOOMBA),
        (118, 11, ENEMY_GOOMBA),
        (125, 11, ENEMY_GOOMBA),
        (140, 11, ENEMY_GOOMBA),
        (148, 11, ENEMY_GOOMBA),
        (155, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(35, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(75, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(115, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(155, 10, ENEMY_KOOPA))

    # ==================== 金币 ====================
    coin_positions = [
        (20, 4), (21, 4), (22, 4),
        (50, 5), (51, 5), (52, 5),
        (80, 4), (81, 4), (82, 4),
        (110, 5), (111, 5), (112, 5),
        (140, 4), (141, 4), (142, 4),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 3-1',
        'time': 400,
        'background': 'underground',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (178, 3),
    }
