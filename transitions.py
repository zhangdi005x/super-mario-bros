"""
Super Mario Bros - 过渡动画系统
关卡切换、死亡、游戏结束等过渡效果
"""

import pygame
import math
import random
from settings import *


class TransitionManager:
    """过渡动画管理器"""

    def __init__(self):
        self.transitioning = False
        self.transition_type = None
        self.timer = 0
        self.duration = 0
        self.callback = None
        self.data = {}

        # 淡入淡出
        self.fade_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        self.fade_surface.fill(BLACK)

    def start_transition(self, transition_type, duration=60, callback=None, data=None):
        """开始过渡动画"""
        self.transitioning = True
        self.transition_type = transition_type
        self.timer = 0
        self.duration = duration
        self.callback = callback
        self.data = data or {}

    def update(self):
        """更新过渡动画"""
        if not self.transitioning:
            return False

        self.timer += 1

        if self.timer >= self.duration:
            self.transitioning = False
            if self.callback:
                self.callback()
            return True

        return False

    def draw(self, screen):
        """绘制过渡效果"""
        if not self.transitioning:
            return

        progress = self.timer / self.duration

        if self.transition_type == 'fade_in':
            # 淡入（从黑到透明）
            alpha = int(255 * (1 - progress))
            self.fade_surface.set_alpha(alpha)
            screen.blit(self.fade_surface, (0, 0))

        elif self.transition_type == 'fade_out':
            # 淡出（从透明到黑）
            alpha = int(255 * progress)
            self.fade_surface.set_alpha(alpha)
            screen.blit(self.fade_surface, (0, 0))

        elif self.transition_type == 'level_intro':
            # 关卡介绍画面
            self.draw_level_intro(screen, progress)

        elif self.transition_type == 'death':
            # 死亡效果
            self.draw_death_effect(screen, progress)

        elif self.transition_type == 'gameover':
            # 游戏结束
            self.draw_gameover(screen, progress)

    def draw_level_intro(self, screen, progress):
        """绘制关卡介绍画面"""
        # 黑色背景
        screen.fill(BLACK)

        # 获取关卡信息
        world = self.data.get('world', 1)
        stage = self.data.get('stage', 1)
        lives = self.data.get('lives', 3)

        font = pygame.font.Font(None, 24)
        font_large = pygame.font.Font(None, 48)

        # 世界名称
        world_text = font_large.render(f"WORLD {world}-{stage}", True, WHITE)
        world_rect = world_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
        screen.blit(world_text, world_rect)

        # 马里奥精灵和生命
        mario_text = font.render(f"× {lives}", True, WHITE)
        mario_rect = mario_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 30))
        screen.blit(mario_text, mario_rect)

        # 简单的马里奥图标
        pygame.draw.rect(screen, RED, (SCREEN_WIDTH // 2 - 30, SCREEN_HEIGHT // 2 + 20, 12, 12))
        pygame.draw.rect(screen, MARIO_SKIN, (SCREEN_WIDTH // 2 - 28, SCREEN_HEIGHT // 2 + 22, 8, 4))

    def draw_death_effect(self, screen, progress):
        """绘制死亡效果"""
        # 从下往上黑屏
        alpha = int(255 * progress)
        self.fade_surface.set_alpha(alpha)
        screen.blit(self.fade_surface, (0, 0))

        # 中间显示死亡文字
        if progress > 0.5:
            font = pygame.font.Font(None, 32)
            text = font.render("GAME OVER", True, WHITE)
            rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            screen.blit(text, rect)

    def draw_gameover(self, screen, progress):
        """绘制游戏结束画面"""
        screen.fill(BLACK)

        font = pygame.font.Font(None, 48)
        font_small = pygame.font.Font(None, 24)

        # GAME OVER
        if progress < 0.8:
            alpha = int(255 * (progress / 0.8))
            text = font.render("GAME OVER", True, WHITE)
            text.set_alpha(alpha)
            rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 20))
            screen.blit(text, rect)

        # 提示
        if progress > 0.5:
            alpha = int(255 * ((progress - 0.5) / 0.5))
            prompt = font_small.render("PRESS ENTER TO CONTINUE", True, WHITE)
            prompt.set_alpha(alpha)
            rect = prompt.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
            screen.blit(prompt, rect)

    def is_active(self):
        """检查是否有过渡动画"""
        return self.transitioning

    def get_progress(self):
        """获取当前过渡进度"""
        if not self.transitioning:
            return 0
        return self.timer / self.duration


class ParticleSystem:
    """粒子系统"""

    def __init__(self):
        self.particles = []

    def emit(self, x, y, particle_type='default', count=10):
        """发射粒子"""
        for _ in range(count):
            particle = self.create_particle(x, y, particle_type)
            self.particles.append(particle)

    def create_particle(self, x, y, particle_type):
        """创建单个粒子"""
        import random

        particle = {
            'x': x,
            'y': y,
            'type': particle_type,
            'life': 30,
            'max_life': 30,
        }

        if particle_type == 'brick':
            # 砖块碎片
            particle['vel_x'] = random.uniform(-3, 3)
            particle['vel_y'] = random.uniform(-6, -2)
            particle['color'] = BRICK_COLOR
            particle['size'] = random.randint(3, 6)
            particle['gravity'] = 0.3

        elif particle_type == 'coin':
            # 金币闪光
            particle['vel_x'] = random.uniform(-1, 1)
            particle['vel_y'] = random.uniform(-4, -2)
            particle['color'] = GOLD
            particle['size'] = random.randint(2, 4)
            particle['gravity'] = 0.1

        elif particle_type == 'star':
            # 星星粒子
            angle = random.uniform(0, 6.28)
            speed = random.uniform(2, 5)
            particle['vel_x'] = speed * math.cos(angle)
            particle['vel_y'] = speed * math.sin(angle)
            particle['color'] = random.choice([RED, GREEN, BLUE, GOLD])
            particle['size'] = random.randint(2, 4)
            particle['gravity'] = 0

        elif particle_type == 'fire':
            # 火焰粒子
            particle['vel_x'] = random.uniform(-2, 2)
            particle['vel_y'] = random.uniform(-3, -1)
            particle['color'] = random.choice([(255, 100, 0), (255, 200, 0), (255, 50, 0)])
            particle['size'] = random.randint(3, 6)
            particle['gravity'] = -0.1  # 向上
            particle['life'] = random.randint(15, 25)

        elif particle_type == 'splash':
            # 水花
            particle['vel_x'] = random.uniform(-3, 3)
            particle['vel_y'] = random.uniform(-5, -1)
            particle['color'] = (100, 150, 255)
            particle['size'] = random.randint(2, 5)
            particle['gravity'] = 0.2

        else:
            # 默认粒子
            angle = random.uniform(0, 6.28)
            speed = random.uniform(1, 3)
            particle['vel_x'] = speed * math.cos(angle)
            particle['vel_y'] = speed * math.sin(angle)
            particle['color'] = WHITE
            particle['size'] = random.randint(2, 4)
            particle['gravity'] = 0.1

        return particle

    def update(self):
        """更新所有粒子"""
        import math

        for particle in self.particles[:]:
            # 更新位置
            particle['x'] += particle['vel_x']
            particle['y'] += particle['vel_y']

            # 应用重力
            if 'gravity' in particle:
                particle['vel_y'] += particle['gravity']

            # 更新生命
            particle['life'] -= 1

            # 移除死亡粒子
            if particle['life'] <= 0:
                self.particles.remove(particle)

    def draw(self, screen, camera_x=0):
        """绘制所有粒子"""
        for particle in self.particles:
            # 计算透明度
            alpha = int(255 * (particle['life'] / particle['max_life']))

            # 计算位置
            x = int(particle['x'] - camera_x)
            y = int(particle['y'])

            # 绘制粒子
            size = particle['size']
            color = particle['color']

            # 创建带透明度的表面
            surf = pygame.Surface((size * 2, size * 2), pygame.SRCALPHA)
            pygame.draw.circle(surf, (*color, alpha), (size, size), size)
            screen.blit(surf, (x - size, y - size))

    def clear(self):
        """清除所有粒子"""
        self.particles.clear()

    def has_particles(self):
        """检查是否有粒子"""
        return len(self.particles) > 0


# 全局实例
_transition_manager = None
_particle_system = None


def get_transition_manager():
    """获取过渡动画管理器"""
    global _transition_manager
    if _transition_manager is None:
        _transition_manager = TransitionManager()
    return _transition_manager


def get_particle_system():
    """获取粒子系统"""
    global _particle_system
    if _particle_system is None:
        _particle_system = ParticleSystem()
    return _particle_system


# 测试代码
if __name__ == "__main__":
    import random

    pygame.init()
    screen = pygame.display.set_mode((800, 600))
    clock = pygame.time.Clock()

    transition = TransitionManager()
    particles = ParticleSystem()

    print("=== 过渡动画系统测试 ===\n")

    # 测试粒子
    particles.emit(400, 300, 'brick', 20)
    particles.emit(200, 200, 'coin', 10)
    particles.emit(600, 400, 'star', 15)

    print(f"粒子数量: {len(particles.particles)}")

    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    particles.emit(400, 300, 'fire', 20)

        screen.fill(SKY_BLUE)

        particles.update()
        particles.draw(screen)

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()
    print("测试完成！")
