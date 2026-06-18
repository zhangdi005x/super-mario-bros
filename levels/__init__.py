"""
Super Mario Bros - Levels Package
关卡数据模块
"""

import importlib
import os

# 获取所有可用的关卡文件
def _get_available_levels():
    """获取所有可用的关卡文件"""
    levels = {}
    levels_dir = os.path.dirname(__file__)

    for filename in os.listdir(levels_dir):
        if filename.startswith('world_') and filename.endswith('.py'):
            # 提取关卡编号 world_X_Y.py
            parts = filename[6:-3].split('_')
            if len(parts) == 2:
                try:
                    world = int(parts[0])
                    stage = int(parts[1])
                    level_key = f"{world}_{stage}"
                    levels[level_key] = filename[:-3]  # 去掉.py
                except ValueError:
                    continue

    return levels

# 可用的关卡
_available_levels = _get_available_levels()


def get_level(world, stage):
    """获取指定关卡数据

    Args:
        world: 世界编号 (1-8)
        stage: 关卡编号 (1-4)

    Returns:
        关卡数据字典
    """
    level_key = f"{world}_{stage}"

    if level_key in _available_levels:
        # 动态导入关卡模块
        module_name = _available_levels[level_key]
        try:
            module = importlib.import_module(f'.{module_name}', package='levels')
            return module.get_level_data()
        except ImportError as e:
            print(f"Warning: Could not import {module_name}: {e}")
            return _get_default_level(world, stage)
    else:
        print(f"Warning: Level {level_key} not found, using default")
        return _get_default_level(world, stage)


def _get_default_level(world, stage):
    """获取默认关卡数据（当关卡文件不存在时）"""
    # 返回一个简单的默认关卡
    return {
        'name': f'WORLD {world}-{stage}',
        'time': 400,
        'background': 0,  # THEME_OVERWORLD
        'width': 224,
        'start_pos': (3, 12),
        'flagpole_pos': (198, 4),
        'tiles': _generate_default_tiles(),
        'enemies': _generate_default_enemies(world),
        'coins': _generate_default_coins(),
    }


def _generate_default_tiles():
    """生成默认的地面瓦片"""
    tiles = []

    # 基本地面
    for x in range(224):
        tiles.append({'type': 1, 'x': x, 'y': 13})  # TILE_GROUND
        tiles.append({'type': 1, 'x': x, 'y': 14})  # TILE_GROUND

    # 一些问号砖块
    for x in [16, 20, 22, 24, 78, 94, 106, 109, 112, 129, 130, 170]:
        tiles.append({'type': 3, 'x': x, 'y': 9})  # TILE_QUESTION

    # 一些砖块
    for x in [77, 79, 80, 81, 82, 83, 84, 85, 86]:
        tiles.append({'type': 2, 'x': x, 'y': 9})  # TILE_BRICK

    # 管道
    for pipe_x, height in [(28, 2), (38, 3), (46, 4), (57, 4)]:
        for h in range(height):
            tiles.append({'type': 5, 'x': pipe_x, 'y': 11 - h, 'part': 'top_left' if h == 0 else 'body_left'})
            tiles.append({'type': 6, 'x': pipe_x + 1, 'y': 11 - h, 'part': 'top_right' if h == 0 else 'body_right'})

    return tiles


def _generate_default_enemies(world):
    """生成默认的敌人"""
    enemies = []

    # 根据世界增加难度
    base_enemies = [
        {'type': 0, 'x': 22, 'y': 12},   # Goomba
        {'type': 0, 'x': 40, 'y': 12},   # Goomba
        {'type': 0, 'x': 51, 'y': 12},   # Goomba
        {'type': 0, 'x': 52, 'y': 12},   # Goomba
        {'type': 1, 'x': 107, 'y': 10},  # Koopa
    ]

    # 更高世界添加更多敌人
    if world >= 2:
        base_enemies.extend([
            {'type': 0, 'x': 80, 'y': 12},
            {'type': 0, 'x': 82, 'y': 12},
        ])
    if world >= 4:
        base_enemies.extend([
            {'type': 0, 'x': 120, 'y': 12},
            {'type': 1, 'x': 130, 'y': 10},
        ])
    if world >= 6:
        base_enemies.extend([
            {'type': 0, 'x': 150, 'y': 12},
            {'type': 0, 'x': 160, 'y': 12},
            {'type': 0, 'x': 170, 'y': 12},
        ])

    return base_enemies


def _generate_default_coins():
    """生成默认的金币"""
    coins = []

    # 一些金币
    for x in [14, 15, 16, 34, 35, 36, 91, 92, 93, 94, 128, 129, 130, 131]:
        coins.append({'x': x, 'y': 8})

    return coins


def get_available_levels():
    """获取所有可用的关卡列表"""
    return list(_available_levels.keys())


def is_level_available(world, stage):
    """检查关卡是否可用"""
    level_key = f"{world}_{stage}"
    return level_key in _available_levels


# 测试代码
if __name__ == "__main__":
    print("=== 关卡系统测试 ===\n")

    available = get_available_levels()
    print(f"可用关卡: {len(available)}")
    for level in sorted(available):
        print(f"  - World {level}")

    print("\n测试加载关卡:")
    for world in range(1, 9):
        for stage in range(1, 5):
            try:
                data = get_level(world, stage)
                print(f"  World {world}-{stage}: OK")
            except Exception as e:
                print(f"  World {world}-{stage}: ERROR - {e}")
