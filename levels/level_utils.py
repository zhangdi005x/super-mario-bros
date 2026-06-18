"""
Super Mario Bros - Level Utilities
关卡数据生成辅助工具
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from settings import *


def create_ground(start_x, end_x, y=12):
    """创建地面瓦片列表"""
    tiles = []
    for x in range(start_x, end_x):
        tiles.append({'type': TILE_GROUND, 'x': x, 'y': y})
        tiles.append({'type': TILE_GROUND, 'x': x, 'y': y + 1})
    return tiles


def create_gap(start_x, end_x):
    """创建地面缺口（用于跳跃挑战）"""
    return (start_x, end_x)


def create_pipe(x, height, y_base=12):
    """创建管道瓦片列表"""
    tiles = []
    top_y = y_base - height
    tiles.append({'type': TILE_PIPE_TL, 'x': x, 'y': top_y})
    tiles.append({'type': TILE_PIPE_TR, 'x': x + 1, 'y': top_y})
    for h in range(1, height):
        y = top_y + h
        tiles.append({'type': TILE_PIPE_BL, 'x': x, 'y': y})
        tiles.append({'type': TILE_PIPE_BR, 'x': x + 1, 'y': y})
    return tiles


def create_brick_row(x, y, length):
    """创建一行砖块"""
    tiles = []
    for i in range(length):
        tiles.append({'type': TILE_BRICK, 'x': x + i, 'y': y})
    return tiles


def create_question_block(x, y, item=ITEM_COIN):
    """创建问号砖块"""
    return [{'type': TILE_QUESTION, 'x': x, 'y': y, 'item': item}]


def create_stairs(start_x, height, direction='right', y_base=12):
    """创建阶梯"""
    tiles = []
    if direction == 'right':
        for i in range(height):
            for j in range(i + 1):
                tiles.append({'type': TILE_HARD, 'x': start_x + i, 'y': y_base - j - 1})
    elif direction == 'left':
        for i in range(height):
            for j in range(i + 1):
                tiles.append({'type': TILE_HARD, 'x': start_x - i, 'y': y_base - j - 1})
    return tiles


def create_platform(x, y, length):
    """创建平台（硬砖块）"""
    tiles = []
    for i in range(length):
        tiles.append({'type': TILE_HARD, 'x': x + i, 'y': y})
    return tiles


def create_enemy(x, y, enemy_type=ENEMY_GOOMBA):
    """创建敌人"""
    return {'type': enemy_type, 'x': x, 'y': y}


def create_item(x, y, item_type=ITEM_COIN):
    """创建道具"""
    return {'type': item_type, 'x': x, 'y': y}


def create_flagpole(x, y_top=3):
    """创建旗杆"""
    return {'x': x, 'y_top': y_top}


def create_castle(x, y_base=12):
    """创建城堡"""
    return {'x': x, 'y': y_base - 5}


def generate_ground_sections(sections, y=12):
    """生成多段地面"""
    tiles = []
    for start, end in sections:
        tiles.extend(create_ground(start, end, y))
    return tiles


def generate_enemy_pairs(positions, enemy_type=ENEMY_GOOMBA):
    """生成成对的敌人"""
    enemies = []
    for x, y in positions:
        enemies.append(create_enemy(x, y, enemy_type))
    return enemies
