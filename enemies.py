"""
Super Mario Bros - Enemies
完全还原原版敌人行为
"""

import pygame
from settings import *
from sprites.sprite_sheet import SpriteSheet

class Enemy(pygame.sprite.Sprite):
    """敌人基类"""

    def __init__(self, x, y, enemy_type):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.enemy_type = enemy_type

        # 位置和速度
        self.x = float(x)
        self.y = float(y)
        self.vel_x = 0
        self.vel_y = 0

        # 状态
        self.alive = True
        self.dead = False
        self.death_timer = 0
        self.active = False  # 是否激活（在屏幕内）

        # 方向
        self.direction = -1  # -1=左, 1=右

        # 碰撞矩形
        self.rect = pygame.Rect(x, y, 16, 16)

        # 动画
        self.frame = 0
        self.frame_timer = 0

    def update(self, tiles, camera_x, player=None):
        """更新敌人状态"""
        if self.dead:
            self.update_death()
            return

        # 检查是否在屏幕内激活
        if not self.active:
            if self.x < camera_x + SCREEN_WIDTH + 32:
                self.active = True
            return

        # 1. 应用物理（加速度）
        self.apply_physics()

        # 2. 更新位置
        self.x += self.vel_x
        self.y += self.vel_y
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # 3. 碰撞检测和修正
        self.check_tile_collision(tiles)

        # 4. 更新动画
        self.update_animation()

        # 检查是否掉出屏幕
        if self.y > SCREEN_HEIGHT + 32:
            self.kill()

        # 检查是否离开屏幕左侧（NES原版行为）
        if self.x < camera_x - 32:
            self.kill()

    def apply_physics(self):
        """应用物理"""
        # 重力
        self.vel_y += ENEMY_GRAVITY
        if self.vel_y > TERMINAL_VELOCITY:
            self.vel_y = TERMINAL_VELOCITY

    def check_tile_collision(self, tiles):
        """检测与瓦片的碰撞"""
        for tile in tiles:
            if not tile.solid:
                continue

            if self.rect.colliderect(tile.rect):
                # 计算重叠量
                dx = self.rect.centerx - tile.rect.centerx
                dy = self.rect.centery - tile.rect.centery

                overlap_x = (self.rect.width + tile.rect.width) / 2 - abs(dx)
                overlap_y = (self.rect.height + tile.rect.height) / 2 - abs(dy)

                if overlap_x < overlap_y:
                    # 水平碰撞 - 改变方向
                    if dx > 0:
                        self.x = tile.rect.right
                    else:
                        self.x = tile.rect.left - self.rect.width
                    self.direction *= -1
                    self.vel_x = -self.vel_x
                else:
                    # 垂直碰撞
                    if dy > 0:
                        # 从下方碰撞
                        self.y = tile.rect.bottom
                        self.vel_y = 0
                    else:
                        # 从上方碰撞（落地）
                        self.y = tile.rect.top - self.rect.height
                        self.vel_y = 0

    def stomp(self):
        """被踩踏"""
        self.dead = True
        self.death_timer = 0

    def update_death(self):
        """更新死亡动画"""
        self.death_timer += 1
        if self.death_timer >= 30:
            self.kill()

    def update_animation(self):
        """更新动画"""
        self.frame_timer += 1
        if self.frame_timer >= 15:
            self.frame_timer = 0
            self.frame = (self.frame + 1) % 2

    def draw(self, screen, camera_x):
        """绘制敌人"""
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y

        if self.dead:
            image = self.get_dead_image()
        else:
            image = self.get_image()

        screen.blit(image, (draw_x, draw_y))

    def get_image(self):
        """获取当前图像（子类实现）"""
        raise NotImplementedError

    def get_dead_image(self):
        """获取死亡图像（子类实现）"""
        raise NotImplementedError


class Goomba(Enemy):
    """蘑菇怪"""

    def __init__(self, x, y):
        super().__init__(x, y, ENEMY_GOOMBA)
        self.vel_x = GOOMBA_SPEED * self.direction
        self.rect = pygame.Rect(x, y, 16, 16)

    def get_image(self):
        return self.sprite_sheet.get_goomba(self.frame)

    def get_dead_image(self):
        return self.sprite_sheet.get_goomba_flat()

    def stomp(self):
        """被踩踏"""
        self.dead = True
        self.death_timer = 0
        self.vel_x = 0


class Koopa(Enemy):
    """乌龟"""

    def __init__(self, x, y):
        super().__init__(x, y, ENEMY_KOOPA)
        self.vel_x = KOOPA_SPEED * self.direction
        self.rect = pygame.Rect(x, y, 16, 24)
        self.in_shell = False
        self.shell_moving = False
        self.shell_speed = 5

    def get_image(self):
        if self.in_shell:
            return self.sprite_sheet.get_koopa_shell()
        return self.sprite_sheet.get_koopa(self.frame, self.direction)

    def get_dead_image(self):
        return self.sprite_sheet.get_koopa_shell()

    def stomp(self):
        """被踩踏"""
        if not self.in_shell:
            # 进入龟壳状态
            self.in_shell = True
            self.vel_x = 0
            self.rect = pygame.Rect(self.x, self.y + 8, 16, 16)
        elif not self.shell_moving:
            # 龟壳开始移动
            self.shell_moving = True
            self.vel_x = self.shell_speed
        else:
            # 停止龟壳
            self.shell_moving = False
            self.vel_x = 0

    def update(self, tiles, camera_x, player=None):
        """更新乌龟状态"""
        if self.dead:
            self.update_death()
            return

        if not self.active:
            if self.x < camera_x + SCREEN_WIDTH + 32:
                self.active = True
            return

        # 应用物理
        self.apply_physics()

        # 碰撞检测
        self.check_tile_collision(tiles)

        # 更新位置
        self.x += self.vel_x
        self.y += self.vel_y
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # 更新动画
        self.update_animation()

        # 检查是否掉出屏幕
        if self.y > SCREEN_HEIGHT + 32:
            self.kill()

    def check_tile_collision(self, tiles):
        """检测与瓦片的碰撞"""
        for tile in tiles:
            if not tile.solid:
                continue

            if self.rect.colliderect(tile.rect):
                dx = self.rect.centerx - tile.rect.centerx
                dy = self.rect.centery - tile.rect.centery

                overlap_x = (self.rect.width + tile.rect.width) / 2 - abs(dx)
                overlap_y = (self.rect.height + tile.rect.height) / 2 - abs(dy)

                if overlap_x < overlap_y:
                    if dx > 0:
                        self.x = tile.rect.right
                    else:
                        self.x = tile.rect.left - self.rect.width
                    self.direction *= -1
                    self.vel_x = -self.vel_x
                else:
                    if dy > 0:
                        self.y = tile.rect.bottom
                        self.vel_y = 0
                    else:
                        self.y = tile.rect.top - self.rect.height
                        self.vel_y = 0


class PiranhaPlant(Enemy):
    """食人花"""

    def __init__(self, x, y, pipe_x):
        super().__init__(x, y, ENEMY_PIRANHA)
        self.pipe_x = pipe_x
        self.base_y = y
        self.vel_x = 0
        self.vel_y = 0.5
        self.rect = pygame.Rect(x, y, 16, 24)
        self.state = "rising"  # rising, visible, sinking, hidden
        self.timer = 0
        self.visible_time = 60
        self.hidden_time = 120

    def is_exposed(self):
        """判断食人花是否露出管道（至少露出8像素才算露出）"""
        return self.y < self.base_y - 8

    def update(self, tiles, camera_x, player=None):
        """更新食人花状态 - 包含马里奥位置检测"""
        if not self.active:
            if self.x < camera_x + SCREEN_WIDTH + 32:
                self.active = True
            return

        self.timer += 1

        if self.state == "rising":
            self.y -= self.vel_y
            if self.y <= self.base_y - 24:
                self.state = "visible"
                self.timer = 0
        elif self.state == "visible":
            if self.timer >= self.visible_time:
                self.state = "sinking"
                self.timer = 0
        elif self.state == "sinking":
            self.y += self.vel_y
            if self.y >= self.base_y:
                self.state = "hidden"
                self.timer = 0
        elif self.state == "hidden":
            # 检测马里奥位置 - 原版NES行为
            if player:
                player_center = player.rect.centerx
                # 管道区域（左右各增加16像素的安全区）
                pipe_left = self.pipe_x - 16
                pipe_right = self.pipe_x + self.rect.width + 16

                # 如果马里奥在管道附近（包括站在管道上方），不升起
                if pipe_left <= player_center <= pipe_right:
                    self.timer = 0
                    # 隐藏状态下碰撞矩形缩为0，马里奥可以安全跳过
                    self.rect.height = 0
                    self.rect.y = int(self.y)
                    return

            if self.timer >= self.hidden_time:
                self.state = "rising"
                self.timer = 0
                self.y = self.base_y

        self.rect.y = int(self.y)
        # 根据露出程度更新碰撞矩形高度
        if self.is_exposed():
            self.rect.height = 24
        else:
            self.rect.height = 0

    def get_image(self):
        """绘制食人花 - 原版NES像素艺术风格"""
        surf = pygame.Surface((16, 24), pygame.SRCALPHA)

        # 茎 - 深绿色
        pygame.draw.rect(surf, (0, 112, 0), (6, 10, 4, 14))

        # 头部 - 绿色主体
        pygame.draw.rect(surf, (0, 168, 0), (2, 0, 12, 12))

        # 头部顶部圆角
        pygame.draw.rect(surf, (0, 168, 0), (4, -2, 8, 2))
        pygame.draw.rect(surf, (0, 168, 0), (0, 2, 2, 8))
        pygame.draw.rect(surf, (0, 168, 0), (14, 2, 2, 8))

        # 嘴巴 - 红色
        pygame.draw.rect(surf, (200, 0, 0), (2, 6, 12, 6))

        # 上排牙齿 - 白色
        for i in range(3):
            pygame.draw.rect(surf, (255, 255, 255), (3 + i * 4, 6, 2, 3))

        # 下排牙齿 - 白色
        for i in range(3):
            pygame.draw.rect(surf, (255, 255, 255), (3 + i * 4, 9, 2, 3))

        # 眼睛 - 白色眼珠 + 黑色瞳孔
        pygame.draw.rect(surf, (255, 255, 255), (4, 2, 3, 3))
        pygame.draw.rect(surf, (255, 255, 255), (9, 2, 3, 3))
        pygame.draw.rect(surf, (0, 0, 0), (5, 3, 1, 1))
        pygame.draw.rect(surf, (0, 0, 0), (10, 3, 1, 1))

        # 头部装饰点
        pygame.draw.rect(surf, (255, 255, 255), (2, 0, 2, 2))
        pygame.draw.rect(surf, (255, 255, 255), (12, 0, 2, 2))

        return surf

    def get_dead_image(self):
        return self.get_image()

    def stomp(self):
        """食人花不能被踩踏"""
        pass

    def kill_by_fireball(self):
        """被火球消灭"""
        self.dead = True
        self.death_timer = 0
        return True
