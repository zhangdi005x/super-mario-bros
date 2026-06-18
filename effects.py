"""
Super Mario Bros - Visual Effects System
视觉效果和粒子系统
"""

import pygame
import math
import random
from settings import *


class BrickDebris(pygame.sprite.Sprite):
    """砖块碎片粒子 - 碎成4块向四方向飞出"""

    def __init__(self, x, y):
        super().__init__()
        self.x = float(x)
        self.y = float(y)
        self.size = random.randint(3, 6)

        # 四个方向的初始速度
        self.vel_x = random.uniform(-3.0, 3.0)
        self.vel_y = random.uniform(-6.0, -3.0)

        # 颜色变化
        self.color = BRICK_COLOR
        self.timer = 0
        self.lifetime = 45  # 0.75秒

        # 旋转角度
        self.angle = random.uniform(0, 360)
        self.rot_speed = random.uniform(-15, 15)

        self.image = pygame.Surface((self.size, self.size))
        self.image.fill(self.color)
        self.rect = pygame.Rect(int(self.x), int(self.y), self.size, self.size)

    def update(self):
        self.timer += 1
        if self.timer >= self.lifetime:
            self.kill()
            return

        # 物理更新
        self.vel_y += GRAVITY * 0.8
        self.x += self.vel_x
        self.y += self.vel_y
        self.angle += self.rot_speed

        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # 颜色渐暗
        fade = max(0, 1.0 - self.timer / self.lifetime)
        r = int(BRICK_COLOR[0] * fade)
        g = int(BRICK_COLOR[1] * fade)
        b = int(BRICK_COLOR[2] * fade)
        self.image.fill((r, g, b))

    def draw(self, screen, camera_x):
        draw_x = self.x - camera_x
        if -20 < draw_x < SCREEN_WIDTH + 20:
            screen.blit(self.image, (draw_x, self.y))


class ScorePopup(pygame.sprite.Sprite):
    """分数飘字效果 - 从碰撞点向上飘出并淡出"""

    def __init__(self, x, y, score):
        super().__init__()
        self.x = float(x)
        self.y = float(y)
        self.score = score
        self.vel_y = -1.5
        self.timer = 0
        self.lifetime = 40

        self.font = pygame.font.Font(None, 16)

    def update(self):
        self.timer += 1
        self.y += self.vel_y
        # 减速上升
        self.vel_y *= 0.96
        if self.timer >= self.lifetime:
            self.kill()

    def draw(self, screen, camera_x):
        draw_x = self.x - camera_x
        if -50 < draw_x < SCREEN_WIDTH + 50:
            # 淡出效果
            alpha = max(0, 255 - int(255 * self.timer / self.lifetime))
            text = self.font.render(str(self.score), True, WHITE)
            if alpha < 255:
                text.set_alpha(alpha)
            screen.blit(text, (draw_x, self.y))


class CoinFlyEffect(pygame.sprite.Sprite):
    """金币飞向分数栏的特效"""

    def __init__(self, x, y):
        super().__init__()
        self.start_x = float(x)
        self.start_y = float(y)
        self.x = float(x)
        self.y = float(y)
        self.timer = 0
        self.lifetime = 30

        # 目标位置（金币栏附近）
        self.target_x = 110.0
        self.target_y = 16.0

        self.frame = 0
        self.frame_timer = 0

    def update(self):
        self.timer += 1
        t = min(1.0, self.timer / self.lifetime)

        # 贝塞尔曲线飞行：先上升再飞向目标
        mid_x = (self.start_x + self.target_x) / 2
        mid_y = min(self.start_y, self.target_y) - 30

        # 二次贝塞尔插值
        inv_t = 1.0 - t
        self.x = inv_t * inv_t * self.start_x + 2 * inv_t * t * mid_x + t * t * self.target_x
        self.y = inv_t * inv_t * self.start_y + 2 * inv_t * t * mid_y + t * t * self.target_y

        # 旋转动画
        self.frame_timer += 1
        if self.frame_timer >= 4:
            self.frame_timer = 0
            self.frame = (self.frame + 1) % 4

        if self.timer >= self.lifetime:
            self.kill()

    def draw(self, screen, camera_x):
        draw_x = self.x
        # 飞行过程中逐渐缩小
        size = max(4, int(10 * (1.0 - self.timer / self.lifetime)))
        # 金色闪烁
        color = GOLD if self.frame % 2 == 0 else (255, 200, 0)
        pygame.draw.ellipse(screen, color, (draw_x, self.y, size, size))


class TransformFlash(pygame.sprite.Sprite):
    """变身闪光效果 - 马里奥变大/变小时的颜色叠加层"""

    def __init__(self, player):
        super().__init__()
        self.player = player
        self.timer = 0
        self.lifetime = 40

    def update(self):
        self.timer += 1
        if self.timer >= self.lifetime:
            self.kill()

    def draw(self, screen, camera_x):
        if not self.player:
            self.kill()
            return

        draw_x = self.player.rect.x - camera_x
        draw_y = self.player.rect.y

        # 颜色循环：白->黄->白
        colors = [(255, 255, 255), (255, 255, 0), (255, 200, 150)]
        idx = (self.timer // 3) % len(colors)
        color = colors[idx]

        # 半透明叠加
        overlay = pygame.Surface(
            (self.player.rect.width, self.player.rect.height), pygame.SRCALPHA
        )
        overlay.fill((*color, 80))
        screen.blit(overlay, (draw_x, draw_y))


class SparkleParticle(pygame.sprite.Sprite):
    """星光粒子 - 问号方块闪烁金光"""

    def __init__(self, x, y):
        super().__init__()
        self.x = float(x) + random.uniform(-2, 18)
        self.y = float(y) + random.uniform(-2, 18)
        self.vel_x = random.uniform(-0.3, 0.3)
        self.vel_y = random.uniform(-0.8, -0.2)
        self.timer = 0
        self.lifetime = random.randint(15, 25)
        self.size = random.randint(1, 3)

    def update(self):
        self.timer += 1
        self.x += self.vel_x
        self.y += self.vel_y
        if self.timer >= self.lifetime:
            self.kill()

    def draw(self, screen, camera_x):
        draw_x = self.x - camera_x
        if -5 < draw_x < SCREEN_WIDTH + 5:
            progress = self.timer / self.lifetime
            alpha = int(255 * (1.0 - progress))
            brightness = max(0, 255 - int(128 * progress))
            color = (255, brightness, 0)
            pygame.draw.circle(
                screen, color, (int(draw_x), int(self.y)), self.size
            )


class CoinCounterFlash:
    """金币栏闪烁效果 - 非精灵，直接管理"""

    def __init__(self):
        self.timer = 0
        self.active = False

    def trigger(self):
        self.timer = 15
        self.active = True

    def update(self):
        if self.active:
            self.timer -= 1
            if self.timer <= 0:
                self.active = False

    def get_color(self):
        """返回当前闪烁颜色，若未激活则返回None"""
        if not self.active:
            return None
        if self.timer % 4 < 2:
            return GOLD
        return WHITE


class EffectsManager:
    """视觉效果管理器 - 统一管理所有粒子和特效"""

    def __init__(self):
        self.particles = pygame.sprite.Group()
        self.score_popups = pygame.sprite.Group()
        self.coin_fly_effects = pygame.sprite.Group()
        self.transform_flashes = pygame.sprite.Group()
        self.sparkles = pygame.sprite.Group()
        self.coin_flash = CoinCounterFlash()

        # 问号方块星光生成计时器
        self.sparkle_timer = 0

    def update(self):
        """更新所有特效"""
        self.particles.update()
        self.score_popups.update()
        self.coin_fly_effects.update()
        self.transform_flashes.update()
        self.sparkles.update()
        self.coin_flash.update()

    def draw(self, screen, camera_x):
        """绘制所有特效（在主游戏层之上）"""
        for p in self.particles:
            p.draw(screen, camera_x)
        for s in self.sparkles:
            s.draw(screen, camera_x)
        for popup in self.score_popups:
            popup.draw(screen, camera_x)
        for effect in self.coin_fly_effects:
            effect.draw(screen, camera_x)
        for flash in self.transform_flashes:
            flash.draw(screen, camera_x)

    def spawn_brick_debris(self, x, y):
        """生成砖块碎裂效果 - 4块碎片向四个方向飞出"""
        directions = [
            (-2.5, -6.0),  # 左上
            (2.5, -6.0),   # 右上
            (-1.5, -4.0),  # 左中
            (1.5, -4.0),   # 右中
        ]
        for vx, vy in directions:
            debris = BrickDebris(x + 8, y + 8)
            debris.vel_x = vx + random.uniform(-0.5, 0.5)
            debris.vel_y = vy + random.uniform(-0.5, 0.5)
            self.particles.add(debris)

    def spawn_score_popup(self, x, y, score):
        """生成分数飘字"""
        popup = ScorePopup(x, y, score)
        self.score_popups.add(popup)

    def spawn_coin_fly(self, x, y):
        """生成金币飞向分数栏特效"""
        effect = CoinFlyEffect(x, y)
        self.coin_fly_effects.add(effect)
        self.coin_flash.trigger()

    def spawn_transform_flash(self, player):
        """生成变身闪光效果"""
        flash = TransformFlash(player)
        self.transform_flashes.add(flash)

    def spawn_question_sparkle(self, x, y):
        """为问号方块生成星光粒子"""
        sparkle = SparkleParticle(x, y)
        self.sparkles.add(sparkle)
