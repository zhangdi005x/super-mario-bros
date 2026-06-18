"""
Super Mario Bros - 存档系统
支持游戏进度保存和加载
"""

import json
import os

SAVE_FILE = "mario_save.json"


class SaveSystem:
    """存档系统"""

    def __init__(self):
        self.save_path = os.path.join(os.path.dirname(__file__), SAVE_FILE)
        self.data = self.load()

    def get_default_data(self):
        """获取默认存档数据"""
        return {
            'current_world': 1,
            'current_stage': 1,
            'score': 0,
            'coins': 0,
            'lives': 3,
            'completed_levels': [],
            'high_score': 0,
            'total_coins': 0,
            'play_time': 0,
        }

    def load(self):
        """加载存档"""
        try:
            if os.path.exists(self.save_path):
                with open(self.save_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    # 确保所有必要的键存在
                    default = self.get_default_data()
                    for key in default:
                        if key not in data:
                            data[key] = default[key]
                    return data
        except Exception as e:
            print(f"Load save error: {e}")

        return self.get_default_data()

    def save(self, game_state=None):
        """保存存档"""
        try:
            if game_state:
                self.data.update(game_state)

            # 更新最高分
            if self.data.get('score', 0) > self.data.get('high_score', 0):
                self.data['high_score'] = self.data['score']

            with open(self.save_path, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False)

            return True
        except Exception as e:
            print(f"Save error: {e}")
            return False

    def complete_level(self, world, stage):
        """标记关卡完成"""
        level_key = f"{world}-{stage}"
        if level_key not in self.data['completed_levels']:
            self.data['completed_levels'].append(level_key)
        self.save()

    def is_level_completed(self, world, stage):
        """检查关卡是否已完成"""
        level_key = f"{world}-{stage}"
        return level_key in self.data['completed_levels']

    def get_completed_count(self):
        """获取已完成关卡数"""
        return len(self.data.get('completed_levels', []))

    def get_progress(self):
        """获取游戏进度百分比"""
        return self.get_completed_count() / 32 * 100

    def reset(self):
        """重置存档"""
        self.data = self.get_default_data()
        self.save()

    def get_save_info(self):
        """获取存档信息摘要"""
        return {
            'world': self.data.get('current_world', 1),
            'stage': self.data.get('current_stage', 1),
            'score': self.data.get('score', 0),
            'lives': self.data.get('lives', 3),
            'completed': self.get_completed_count(),
            'progress': f"{self.get_progress():.1f}%",
            'high_score': self.data.get('high_score', 0),
        }


# 全局存档系统实例
_save_system = None


def get_save_system():
    """获取全局存档系统"""
    global _save_system
    if _save_system is None:
        _save_system = SaveSystem()
    return _save_system


# 测试代码
if __name__ == "__main__":
    save = SaveSystem()

    print("=== 存档系统测试 ===\n")

    # 测试保存
    save.save({
        'current_world': 2,
        'current_stage': 3,
        'score': 15000,
        'coins': 45,
        'lives': 5,
    })

    # 测试加载
    info = save.get_save_info()
    print("存档信息:")
    for key, value in info.items():
        print(f"  {key}: {value}")

    # 测试关卡完成
    save.complete_level(1, 1)
    save.complete_level(1, 2)
    save.complete_level(2, 1)

    print(f"\n已完成关卡: {save.get_completed_count()}")
    print(f"游戏进度: {save.get_progress():.1f}%")

    # 重置测试
    save.reset()
    print(f"\n重置后: {save.get_save_info()}")
