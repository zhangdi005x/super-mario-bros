"""
Super Mario Bros - 8位音效系统
使用程序化合成生成所有音效，无需外部音频文件
"""

import pygame
import numpy as np
import array
import math

# 音频参数
SAMPLE_RATE = 22050
BITS = -16  # 有符号16位
CHANNELS = 1
BUFFER_SIZE = 512


class WaveGenerator:
    """波形生成器"""

    @staticmethod
    def square_wave(freq, duration, volume=0.5, duty=0.5):
        """生成方波"""
        t = np.linspace(0, duration, int(SAMPLE_RATE * duration), False)
        wave = np.sign(np.sin(2 * np.pi * freq * t) - (1 - 2 * duty))
        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def triangle_wave(freq, duration, volume=0.5):
        """生成三角波"""
        t = np.linspace(0, duration, int(SAMPLE_RATE * duration), False)
        wave = 2 * np.abs(2 * (t * freq - np.floor(t * freq + 0.5))) - 1
        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def sawtooth_wave(freq, duration, volume=0.5):
        """生成锯齿波"""
        t = np.linspace(0, duration, int(SAMPLE_RATE * duration), False)
        wave = 2 * (t * freq - np.floor(t * freq + 0.5))
        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def noise(duration, volume=0.5):
        """生成白噪声"""
        samples = int(SAMPLE_RATE * duration)
        wave = np.random.randint(-32768, 32767, samples)
        return (wave * volume).astype(np.int16)

    @staticmethod
    def sine_wave(freq, duration, volume=0.5):
        """生成正弦波"""
        t = np.linspace(0, duration, int(SAMPLE_RATE * duration), False)
        wave = np.sin(2 * np.pi * freq * t)
        return (wave * volume * 32767).astype(np.int16)


class Envelope:
    """音量包络"""

    @staticmethod
    def apply(wave, attack=0.01, decay=0.0, sustain=1.0, release=0.05):
        """应用ADSR包络"""
        total_samples = len(wave)
        attack_samples = int(SAMPLE_RATE * attack)
        decay_samples = int(SAMPLE_RATE * decay)
        release_samples = int(SAMPLE_RATE * release)

        envelope = np.ones(total_samples)

        # Attack
        if attack_samples > 0:
            attack_end = min(attack_samples, total_samples)
            envelope[:attack_end] = np.linspace(0, 1, attack_end)

        # Decay
        if decay_samples > 0:
            decay_start = attack_samples
            decay_end = min(decay_start + decay_samples, total_samples)
            envelope[decay_start:decay_end] = np.linspace(1, sustain, decay_end - decay_start)

        # Sustain
        sustain_start = attack_samples + decay_samples
        release_start = max(total_samples - release_samples, sustain_start)
        envelope[sustain_start:release_start] = sustain

        # Release
        if release_samples > 0 and release_start < total_samples:
            envelope[release_start:] = np.linspace(sustain, 0, total_samples - release_start)

        return (wave * envelope).astype(np.int16)


class SoundGenerator:
    """音效生成器"""

    @staticmethod
    def generate_jump():
        """跳跃音效 - 快速上升的方波"""
        duration = 0.25
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 频率从200Hz上升到600Hz
        freq = 200 + 400 * t / duration
        wave = np.sign(np.sin(2 * np.pi * freq * t))
        volume = 0.4 * (1 - t / duration)  # 渐弱

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_stomp():
        """踩敌人音效 - 短促的下降音"""
        duration = 0.15
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 频率从400Hz下降到100Hz
        freq = 400 - 300 * t / duration
        wave = np.sign(np.sin(2 * np.pi * freq * t))
        volume = 0.5 * (1 - t / duration)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_coin():
        """金币音效 - 经典的双音叮当"""
        duration = 0.3
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 两个频率叠加
        wave1 = np.sign(np.sin(2 * np.pi * 988 * t))  # B5
        wave2 = np.sign(np.sin(2 * np.pi * 1319 * t))  # E6

        # 第二个音稍后开始
        delay = int(samples * 0.1)
        wave2_delayed = np.zeros(samples)
        wave2_delayed[delay:] = wave2[:samples - delay]

        wave = (wave1 + wave2_delayed) * 0.3
        volume = 1 - t / duration

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_powerup():
        """道具音效 - 上升的音阶"""
        duration = 0.5
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # C大调音阶上升
        notes = [262, 330, 392, 523, 659, 784]
        note_duration = duration / len(notes)

        wave = np.zeros(samples)
        for i, freq in enumerate(notes):
            start = int(i * note_duration * SAMPLE_RATE)
            end = int((i + 1) * note_duration * SAMPLE_RATE)
            if end > samples:
                end = samples
            note_t = np.linspace(0, note_duration, end - start, False)
            wave[start:end] = np.sign(np.sin(2 * np.pi * freq * note_t))

        volume = 0.4
        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_hurt():
        """受伤音效 - 快速下降的噪音"""
        duration = 0.3
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 混合方波和噪声
        freq = 300 - 200 * t / duration
        square = np.sign(np.sin(2 * np.pi * freq * t))
        noise = np.random.uniform(-1, 1, samples)

        wave = (square * 0.5 + noise * 0.3)
        volume = 0.5 * (1 - t / duration)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_death():
        """死亡音效 - 下降的音调"""
        duration = 1.0
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 从高到低的音调
        freq = 600 - 500 * t / duration
        wave = np.sign(np.sin(2 * np.pi * freq * t))

        # 音量包络
        volume = np.ones(samples)
        volume[:samples // 4] = np.linspace(0, 0.5, samples // 4)
        volume[samples // 4:] = np.linspace(0.5, 0, samples - samples // 4)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_level_complete():
        """通关音效 - 胜利的旋律"""
        duration = 1.5
        samples = int(SAMPLE_RATE * duration)

        # 胜利旋律音符 (频率, 开始时间, 持续时间)
        melody = [
            (523, 0, 0.15),      # C5
            (659, 0.15, 0.15),   # E5
            (784, 0.3, 0.15),    # G5
            (1047, 0.45, 0.3),   # C6
            (784, 0.75, 0.15),   # G5
            (1047, 0.9, 0.6),    # C6
        ]

        wave = np.zeros(samples)
        for freq, start, dur in melody:
            start_idx = int(start * SAMPLE_RATE)
            end_idx = int((start + dur) * SAMPLE_RATE)
            if end_idx > samples:
                end_idx = samples
            note_t = np.linspace(0, dur, end_idx - start_idx, False)
            note = np.sign(np.sin(2 * np.pi * freq * note_t))
            note_env = Envelope.apply(note, attack=0.01, release=0.05)
            wave[start_idx:end_idx] += note_env[:end_idx - start_idx]

        return (wave * 0.3 * 32767).astype(np.int16)

    @staticmethod
    def generate_gameover():
        """游戏结束音效 - 沉重的下降"""
        duration = 2.0
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 三个下降的音符
        freq1 = 400 * np.ones(samples // 3)
        freq2 = 300 * np.ones(samples // 3)
        freq3 = 200 * np.ones(samples - 2 * (samples // 3))

        freq = np.concatenate([freq1, freq2, freq3])
        wave = np.sign(np.sin(2 * np.pi * freq * t))

        # 包络
        volume = np.ones(samples)
        volume[:samples // 6] = np.linspace(0, 0.5, samples // 6)
        volume[samples // 6:samples // 2] = 0.5
        volume[samples // 2:] = np.linspace(0.5, 0, samples - samples // 2)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_kick():
        """踢龟壳音效 - 短促有力"""
        duration = 0.2
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 快速下降的方波
        freq = 500 - 400 * t / duration
        wave = np.sign(np.sin(2 * np.pi * freq * t))

        # 添加噪声冲击感
        noise = np.random.uniform(-0.3, 0.3, samples)
        wave = wave * 0.6 + noise

        volume = 0.5 * (1 - t / duration)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_break():
        """砖块破碎音效 - 噪声+碎裂感"""
        duration = 0.3
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 主要是噪声
        noise = np.random.uniform(-1, 1, samples)

        # 添加一些低频方波
        square = np.sign(np.sin(2 * np.pi * 100 * t))

        wave = noise * 0.6 + square * 0.2

        # 快速衰减
        volume = 0.5 * np.exp(-t * 10)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_bump():
        """顶问号方块音效 - 短促的撞击声"""
        duration = 0.15
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 低频方波
        freq = 200
        wave = np.sign(np.sin(2 * np.pi * freq * t))

        # 快速衰减
        volume = 0.4 * np.exp(-t * 15)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_fireball():
        """放火球音效 - 射击声"""
        duration = 0.2
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 快速上升的频率
        freq = 300 + 800 * t / duration
        wave = np.sign(np.sin(2 * np.pi * freq * t))

        # 添加噪声
        noise = np.random.uniform(-0.3, 0.3, samples)
        wave = wave * 0.5 + noise * 0.3

        volume = 0.4 * (1 - t / duration)

        return (wave * volume * 32767).astype(np.int16)

    @staticmethod
    def generate_time_warning():
        """计时结束警告音效 - 急促的哔哔声"""
        duration = 0.8
        samples = int(SAMPLE_RATE * duration)
        t = np.linspace(0, duration, samples, False)

        # 快速开关的高频方波
        freq = 880
        wave = np.sign(np.sin(2 * np.pi * freq * t))

        # 调制开关效果
        mod_freq = 8
        mod = np.sign(np.sin(2 * np.pi * mod_freq * t))
        mod = (mod + 1) / 2  # 0或1

        wave = wave * mod

        volume = 0.4

        return (wave * volume * 32767).astype(np.int16)


class BackgroundMusic:
    """背景音乐生成器 - 简化版"""

    def __init__(self):
        self.playing = False
        self.current_music = None

    def generate_overworld_theme(self):
        """生成超级马里奥主题曲（简化版）"""
        # 经典主题曲的音符序列 (频率, 持续时间)
        tempo = 0.12  # 每个音符的基础时值

        melody = [
            # 第一段
            (659, tempo), (659, tempo), (0, tempo), (659, tempo),
            (0, tempo), (523, tempo), (659, tempo), (0, tempo),
            (784, tempo * 2), (0, tempo * 2),
            (392, tempo * 2), (0, tempo * 2),

            # 第二段
            (523, tempo * 1.5), (0, tempo * 0.5), (392, tempo * 1.5),
            (0, tempo * 0.5), (330, tempo * 1.5), (0, tempo * 0.5),
            (440, tempo), (0, tempo * 0.5), (494, tempo), (0, tempo * 0.5),
            (466, tempo * 0.5), (440, tempo), (0, tempo * 0.5),

            # 第三段
            (392, tempo * 0.67), (659, tempo * 0.67), (784, tempo * 0.67),
            (880, tempo), (0, tempo * 0.5), (698, tempo * 0.67),
            (784, tempo), (0, tempo * 0.5), (659, tempo),
            (0, tempo * 0.5), (523, tempo * 0.67), (587, tempo * 0.67),
            (494, tempo), (0, tempo),
        ]

        # 计算总时长
        total_duration = sum(dur for _, dur in melody)
        total_samples = int(SAMPLE_RATE * total_duration)

        wave = np.zeros(total_samples)
        current_pos = 0

        for freq, dur in melody:
            note_samples = int(SAMPLE_RATE * dur)
            if freq > 0:
                t = np.linspace(0, dur, note_samples, False)
                note = np.sign(np.sin(2 * np.pi * freq * t))

                # 添加简单的包络
                env = np.ones(note_samples)
                attack = min(int(note_samples * 0.1), note_samples // 4)
                release = min(int(note_samples * 0.2), note_samples // 4)
                if attack > 0:
                    env[:attack] = np.linspace(0, 1, attack)
                if release > 0:
                    env[-release:] = np.linspace(1, 0, release)

                note = note * env

                end_pos = min(current_pos + note_samples, total_samples)
                wave[current_pos:end_pos] = note[:end_pos - current_pos]

            current_pos += note_samples

        return (wave * 0.25 * 32767).astype(np.int16)

    def generate_underworld_theme(self):
        """生成地下关卡主题曲（简化版）"""
        tempo = 0.15

        melody = [
            (175, tempo), (0, tempo * 0.5), (175, tempo), (0, tempo * 0.5),
            (175, tempo), (0, tempo * 0.5), (139, tempo), (0, tempo * 0.5),
            (175, tempo), (0, tempo), (175, tempo), (0, tempo),

            (165, tempo), (0, tempo * 0.5), (165, tempo), (0, tempo * 0.5),
            (165, tempo), (0, tempo * 0.5), (131, tempo), (0, tempo * 0.5),
            (165, tempo), (0, tempo), (165, tempo), (0, tempo),
        ]

        total_duration = sum(dur for _, dur in melody)
        total_samples = int(SAMPLE_RATE * total_duration)

        wave = np.zeros(total_samples)
        current_pos = 0

        for freq, dur in melody:
            note_samples = int(SAMPLE_RATE * dur)
            if freq > 0:
                t = np.linspace(0, dur, note_samples, False)
                # 使用三角波
                note = 2 * np.abs(2 * (t * freq - np.floor(t * freq + 0.5))) - 1

                env = np.ones(note_samples)
                attack = min(int(note_samples * 0.05), note_samples // 4)
                release = min(int(note_samples * 0.1), note_samples // 4)
                if attack > 0:
                    env[:attack] = np.linspace(0, 1, attack)
                if release > 0:
                    env[-release:] = np.linspace(1, 0, release)

                note = note * env
                end_pos = min(current_pos + note_samples, total_samples)
                wave[current_pos:end_pos] = note[:end_pos - current_pos]

            current_pos += note_samples

        return (wave * 0.3 * 32767).astype(np.int16)


class SoundManager:
    """音效管理器"""

    def __init__(self):
        """初始化音效管理器"""
        # 初始化pygame mixer
        pygame.mixer.pre_init(SAMPLE_RATE, BITS, CHANNELS, BUFFER_SIZE)
        if not pygame.mixer.get_init():
            pygame.mixer.init(SAMPLE_RATE, BITS, CHANNELS, BUFFER_SIZE)

        # 音效存储
        self.sounds = {}

        # 背景音乐
        self.music = BackgroundMusic()
        self.music_playing = False
        self.current_theme = 'overworld'

        # 音量控制
        self.volume = 0.5
        self.music_volume = 0.3

        # 生成所有音效
        self._generate_sounds()

    def _generate_sounds(self):
        """生成所有游戏音效"""
        print("正在生成8位音效...")

        # 使用SoundGenerator生成各个音效
        generator = SoundGenerator()

        self.sounds['jump'] = self._create_sound(generator.generate_jump())
        self.sounds['stomp'] = self._create_sound(generator.generate_stomp())
        self.sounds['coin'] = self._create_sound(generator.generate_coin())
        self.sounds['powerup'] = self._create_sound(generator.generate_powerup())
        self.sounds['hurt'] = self._create_sound(generator.generate_hurt())
        self.sounds['death'] = self._create_sound(generator.generate_death())
        self.sounds['level_complete'] = self._create_sound(generator.generate_level_complete())
        self.sounds['gameover'] = self._create_sound(generator.generate_gameover())
        self.sounds['kick'] = self._create_sound(generator.generate_kick())
        self.sounds['break'] = self._create_sound(generator.generate_break())
        self.sounds['bump'] = self._create_sound(generator.generate_bump())
        self.sounds['fireball'] = self._create_sound(generator.generate_fireball())
        self.sounds['time_warning'] = self._create_sound(generator.generate_time_warning())

        print("音效生成完成！")

    def _create_sound(self, wave_data):
        """从numpy数组创建pygame Sound对象"""
        # 确保数据是int16类型
        if wave_data.dtype != np.int16:
            wave_data = wave_data.astype(np.int16)

        # 转换为pygame可用的buffer
        sound = pygame.mixer.Sound(buffer=wave_data.tobytes())
        sound.set_volume(self.volume)
        return sound

    def play_sound(self, sound_name, volume=None):
        """播放音效

        Args:
            sound_name: 音效名称
            volume: 音量（0.0到1.0），None则使用默认音量
        """
        if sound_name in self.sounds:
            sound = self.sounds[sound_name]
            if volume is not None:
                sound.set_volume(volume)
            else:
                sound.set_volume(self.volume)
            sound.play()
        else:
            print(f"警告: 未知音效 '{sound_name}'")

    def stop_all(self):
        """停止所有音效"""
        pygame.mixer.stop()

    def toggle_music(self):
        """切换背景音乐播放状态"""
        if self.music_playing:
            self.stop_music()
        else:
            self.play_music()

    def play_music(self, theme='overworld'):
        """播放背景音乐

        Args:
            theme: 主题类型 ('overworld' 或 'underworld')
        """
        self.current_theme = theme

        if theme == 'overworld':
            music_data = self.music.generate_overworld_theme()
        else:
            music_data = self.music.generate_underworld_theme()

        # 创建音乐sound对象
        music_sound = self._create_sound(music_data)
        music_sound.set_volume(self.music_volume)

        # 使用channel 0播放音乐
        channel = pygame.mixer.Channel(0)
        channel.play(music_sound, loops=-1)  # 循环播放

        self.music_playing = True

    def stop_music(self):
        """停止背景音乐"""
        pygame.mixer.Channel(0).stop()
        self.music_playing = False

    def set_volume(self, volume):
        """设置音效音量

        Args:
            volume: 音量值（0.0到1.0）
        """
        self.volume = max(0.0, min(1.0, volume))
        for sound in self.sounds.values():
            sound.set_volume(self.volume)

    def set_music_volume(self, volume):
        """设置音乐音量

        Args:
            volume: 音量值（0.0到1.0）
        """
        self.music_volume = max(0.0, min(1.0, volume))
        if self.music_playing:
            pygame.mixer.Channel(0).set_volume(self.music_volume)

    def get_volume(self):
        """获取当前音效音量"""
        return self.volume

    def get_music_volume(self):
        """获取当前音乐音量"""
        return self.music_volume

    def is_music_playing(self):
        """检查音乐是否正在播放"""
        return self.music_playing

    def play_coin(self):
        """播放金币音效的便捷方法"""
        self.play_sound('coin')

    def play_jump(self):
        """播放跳跃音效的便捷方法"""
        self.play_sound('jump')

    def play_stomp(self):
        """播放踩踏音效的便捷方法"""
        self.play_sound('stomp')

    def play_powerup(self):
        """播放道具音效的便捷方法"""
        self.play_sound('powerup')

    def play_hurt(self):
        """播放受伤音效的便捷方法"""
        self.play_sound('hurt')

    def play_death(self):
        """播放死亡音效的便捷方法"""
        self.stop_music()
        self.play_sound('death')

    def play_level_complete(self):
        """播放通关音效的便捷方法"""
        self.stop_music()
        self.play_sound('level_complete')

    def play_gameover(self):
        """播放游戏结束音效的便捷方法"""
        self.stop_music()
        self.play_sound('gameover')


# 全局音效管理器实例
_sound_manager = None


def get_sound_manager():
    """获取全局音效管理器实例"""
    global _sound_manager
    if _sound_manager is None:
        _sound_manager = SoundManager()
    return _sound_manager


def play_sound(sound_name):
    """播放音效的全局函数"""
    get_sound_manager().play_sound(sound_name)


# 测试代码
if __name__ == "__main__":
    import time

    pygame.init()

    print("=== 超级马里奥兄弟音效系统测试 ===\n")

    # 创建音效管理器
    sound_mgr = SoundManager()

    # 测试所有音效
    test_sounds = [
        ('jump', '跳跃音效'),
        ('stomp', '踩敌人音效'),
        ('coin', '金币音效'),
        ('powerup', '道具音效'),
        ('hurt', '受伤音效'),
        ('death', '死亡音效'),
        ('level_complete', '通关音效'),
        ('gameover', '游戏结束音效'),
        ('kick', '踢龟壳音效'),
        ('break', '砖块破碎音效'),
        ('bump', '顶问号方块音效'),
        ('fireball', '放火球音效'),
        ('time_warning', '计时结束音效'),
    ]

    for sound_name, description in test_sounds:
        print(f"播放 {description} ({sound_name})...")
        sound_mgr.play_sound(sound_name)
        time.sleep(0.5)

    print("\n测试背景音乐...")

    # 测试overworld主题
    print("播放 Overworld 主题 (按ESC跳过)...")
    sound_mgr.play_music('overworld')
    time.sleep(3)

    # 切换到underworld主题
    print("切换到 Underworld 主题...")
    sound_mgr.play_music('underworld')
    time.sleep(3)

    sound_mgr.stop_music()

    print("\n=== 测试完成 ===")

    pygame.quit()
