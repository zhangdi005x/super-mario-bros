"""
Super Mario Bros - World 8-2
最终世界变化关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 8-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 35), (37, 70), (72, 105), (107, 140), (142, 175)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 复杂地形 ====================
    platforms = [
        (5, 9, 4), (12, 7, 5), (18, 5, 4), (25, 8, 3),
        (40, 9, 4), (47, 7, 5), (53, 5, 4), (60, 8, 3),
        (75, 9, 4), (82, 7, 5), (88, 5, 4), (95, 8, 3),
        (110, 9, 4), (117, 7, 5), (123, 5, 4), (130, 8, 3),
        (145, 9, 4), (152, 7, 5), (158, 5, 4), (165, 8, 3),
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
        (140, 3, ITEM_COIN),
        (158, 4, ITEM_STAR),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (9, 4), (11, 4), (21, 3), (23, 3),
        (37, 4), (39, 4), (49, 3), (51, 3),
        (67, 4), (69, 4), (79, 3), (81, 3),
        (97, 4), (99, 4), (109, 3), (111, 3),
        (127, 4), (129, 4), (139, 3), (141, 3),
        (157, 4), (159, 4),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(15, 3), (50, 3), (85, 3), (120, 3), (155, 3)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(167, 8, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (8, 11, ENEMY_GOOMBA), (13, 11, ENEMY_GOOMBA),
        (20, 11, ENEMY_GOOMBA), (25, 11, ENEMY_GOOMBA),
        (33, 11, ENEMY_GOOMBA), (38, 11, ENEMY_GOOMBA),
        (45, 11, ENEMY_GOOMBA), (50, 11, ENEMY_GOOMBA),
        (58, 11, ENEMY_GOOMBA), (63, 11, ENEMY_GOOMBA),
        (70, 11, ENEMY_GOOMBA), (75, 11, ENEMY_GOOMBA),
        (83, 11, ENEMY_GOOMBA), (88, 11, ENEMY_GOOMBA),
        (95, 11, ENEMY_GOOMBA), (100, 11, ENEMY_GOOMBA),
        (108, 11, ENEMY_GOOMBA), (113, 11, ENEMY_GOOMBA),
        (120, 11, ENEMY_GOOMBA), (125, 11, ENEMY_GOOMBA),
        (133, 11, ENEMY_GOOMBA), (138, 11, ENEMY_GOOMBA),
        (145, 11, ENEMY_GOOMBA), (150, 11, ENEMY_GOOMBA),
        (158, 11, ENEMY_GOOMBA), (163, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(25, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(60, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(95, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(130, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(160, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(15, 3), (50, 3), (85, 3), (120, 3), (155, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (12, 5), (13, 5), (14, 5), (15, 5), (16, 5),
        (47, 5), (48, 5), (49, 5), (50, 5), (51, 5),
        (82, 5), (83, 5), (84, 5), (85, 5), (86, 5),
        (117, 5), (118, 5), (119, 5), (120, 5), (121, 5),
        (152, 5), (153, 5), (154, 5), (155, 5), (156, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 8-2',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (173, 3),
    }
