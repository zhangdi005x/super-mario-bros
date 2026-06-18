"""
Super Mario Bros - World 7-2
困难变化关
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *
from levels.level_utils import *


def get_level_data():
    """返回 World 7-2 关卡数据"""
    tiles = []
    enemies = []
    items = []

    # ==================== 地面 ====================
    ground_sections = [(0, 25), (27, 50), (52, 75), (77, 100), (102, 125)]
    tiles.extend(generate_ground_sections(ground_sections))

    # ==================== 复杂平台网络 ====================
    platforms = [
        (5, 8, 4), (10, 6, 5), (16, 7, 4), (22, 5, 3),
        (30, 8, 4), (35, 6, 5), (41, 7, 4), (47, 5, 3),
        (55, 8, 4), (60, 6, 5), (66, 7, 4), (72, 5, 3),
        (80, 8, 4), (85, 6, 5), (91, 7, 4), (97, 5, 3),
        (105, 8, 4), (110, 6, 5), (116, 7, 4), (122, 5, 3),
    ]
    for px, py, plen in platforms:
        tiles.extend(create_platform(px, py, plen))

    # ==================== 问号砖块 ====================
    question_blocks = [
        (8, 4, ITEM_MUSHROOM),
        (18, 3, ITEM_COIN),
        (33, 4, ITEM_FIRE_FLOWER),
        (45, 3, ITEM_COIN),
        (58, 4, ITEM_STAR),
        (70, 3, ITEM_COIN),
        (83, 4, ITEM_MUSHROOM),
        (95, 3, ITEM_COIN),
        (108, 4, ITEM_FIRE_FLOWER),
        (120, 3, ITEM_COIN),
    ]
    for x, y, item in question_blocks:
        tiles.extend(create_question_block(x, y, item))

    # ==================== 砖块 ====================
    brick_positions = [
        (7, 4), (9, 4), (17, 3), (19, 3),
        (32, 4), (34, 4), (44, 3), (46, 3),
        (57, 4), (59, 4), (69, 3), (71, 3),
        (82, 4), (84, 4), (94, 3), (96, 3),
        (107, 4), (109, 4), (119, 3), (121, 3),
    ]
    for x, y in brick_positions:
        tiles.append({'type': TILE_BRICK, 'x': x, 'y': y})

    # ==================== 管道 ====================
    pipes = [(12, 3), (37, 3), (62, 3), (87, 3), (112, 3)]
    for pipe_x, pipe_height in pipes:
        tiles.extend(create_pipe(pipe_x, pipe_height))

    # ==================== 阶梯 ====================
    tiles.extend(create_stairs(118, 7, 'right'))

    # ==================== 敌人 ====================
    enemy_data = [
        (6, 11, ENEMY_GOOMBA), (10, 11, ENEMY_GOOMBA),
        (15, 11, ENEMY_GOOMBA), (20, 11, ENEMY_GOOMBA),
        (28, 11, ENEMY_GOOMBA), (33, 11, ENEMY_GOOMBA),
        (38, 11, ENEMY_GOOMBA), (43, 11, ENEMY_GOOMBA),
        (53, 11, ENEMY_GOOMBA), (58, 11, ENEMY_GOOMBA),
        (63, 11, ENEMY_GOOMBA), (68, 11, ENEMY_GOOMBA),
        (78, 11, ENEMY_GOOMBA), (83, 11, ENEMY_GOOMBA),
        (88, 11, ENEMY_GOOMBA), (93, 11, ENEMY_GOOMBA),
        (103, 11, ENEMY_GOOMBA), (108, 11, ENEMY_GOOMBA),
        (113, 11, ENEMY_GOOMBA),
    ]
    for x, y, etype in enemy_data:
        enemies.append(create_enemy(x, y, etype))

    enemies.append(create_enemy(20, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(45, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(70, 10, ENEMY_KOOPA))
    enemies.append(create_enemy(95, 10, ENEMY_KOOPA))

    # 食人花
    for pipe_x, pipe_height in [(12, 3), (37, 3), (62, 3), (87, 3), (112, 3)]:
        enemies.append({'type': ENEMY_PIRANHA, 'x': pipe_x, 'y': 12 - pipe_height, 'pipe_x': pipe_x})

    # ==================== 金币 ====================
    coin_positions = [
        (10, 5), (11, 5), (12, 5), (13, 5), (14, 5),
        (35, 5), (36, 5), (37, 5), (38, 5), (39, 5),
        (60, 5), (61, 5), (62, 5), (63, 5), (64, 5),
        (85, 5), (86, 5), (87, 5), (88, 5), (89, 5),
        (110, 5), (111, 5), (112, 5), (113, 5), (114, 5),
    ]
    for x, y in coin_positions:
        items.append(create_item(x, y, ITEM_COIN))

    return {
        'name': 'WORLD 7-2',
        'time': 400,
        'background': 'overworld',
        'tiles': tiles,
        'enemies': enemies,
        'items': items,
        'start_pos': (3, 10),
        'flagpole_pos': (123, 3),
    }
