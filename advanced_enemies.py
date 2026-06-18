"""
Super Mario Bros - 高级敌人系统
锤子兄弟、炮弹、酷霸王等高级敌人
"""

import pygame
import math
from settings import *
from sprites.sprite_sheet import SpriteSheet


class HammerBro(pygame.sprite.Sprite):
    """锤子兄弟 - 高级敌人"""

    def __init__(self, x, y):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.enemy_type = ENEMY_HAMMER_BRO

        # 位置和速度
        self.x = float(x)
        self.y = float(y)
        self.vel_x = 0.5
        self.vel_y = 0

        # 状态
        self.alive = True
        self.dead = False
        self.death_timer = 0
        self.active = False

        # 方向
        self.direction = -1

        # 碰撞矩形
        self.rect = pygame.Rect(x, y, 16, 24)

        # 动画
        self.frame = 0
        self.frame_timer = 0

        # 锤子兄弟特有
        self.throw_timer = 0
        self.throw_interval = 90  # 1.5秒扔一次
        self.jump_timer = 0
        self.jump_interval = 120  # 2秒跳一次
        self.on_ground = False

    def update(self, tiles, camera_x, player=None):
        """更新锤子兄弟状态"""
        if self.dead:
            self.update_death()
            return

        if not self.active:
            if self.x < camera_x + SCREEN_WIDTH + 32:
                self.active = True
            return

        # 应用物理
        self.vel_y += ENEMY_GRAVITY
        if self.vel_y > TERMINAL_VELOCITY:
            self.vel_y = TERMINAL_VELOCITY

        # 碰撞检测
        self.on_ground = False
        self.check_tile_collision(tiles)

        # 更新位置
        self.x += self.vel_x
        self.y += self.vel_y
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # AI行为
        self.update_ai(player)

        # 更新动画
        self.update_animation()

        # 检查是否掉出屏幕
        if self.y > SCREEN_HEIGHT + 32:
            self.kill()

    def update_ai(self, player):
        """AI行为"""
        # 跳跃
        self.jump_timer += 1
        if self.jump_timer >= self.jump_interval and self.on_ground:
            self.vel_y = -6
            self.jump_timer = 0

        # 扔锤子（通过返回hammer对象实现）
        self.throw_timer += 1
        if self.throw_timer >= self.throw_interval:
            self.throw_timer = 0
            # 这里可以创建锤子弹幕

        # 面向玩家
        if player:
            if player.rect.centerx < self.rect.centerx:
                self.direction = -1
            else:
                self.direction = 1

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
                        self.on_ground = True

    def stomp(self):
        """被踩踏"""
        self.dead = True
        self.death_timer = 0
        self.vel_x = 0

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

    def get_image(self):
        """获取当前图像"""
        surf = pygame.Surface((16, 24), pygame.SRCALPHA)

        # 身体
        pygame.draw.rect(surf, (0, 168, 0), (2, 8, 12, 16))

        # 头部
        pygame.draw.circle(surf, (255, 200, 150), (8, 6), 6)

        # 帽子
        pygame.draw.rect(surf, (255, 0, 0), (2, 0, 12, 4))
        pygame.draw.rect(surf, (255, 0, 0), (0, 2, 16, 2))

        # 眼睛
        pygame.draw.circle(surf, (0, 0, 0), (6, 5), 1)
        pygame.draw.circle(surf, (0, 0, 0), (10, 5), 1)

        # 锤子（在手中）
        if self.frame == 0:
            pygame.draw.rect(surf, (139, 69, 19), (14, 10, 2, 8))
            pygame.draw.rect(surf, (128, 128, 128), (12, 8, 6, 4))

        return surf

    def get_dead_image(self):
        """获取死亡图像"""
        return self.get_image()

    def draw(self, screen, camera_x):
        """绘制锤子兄弟"""
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y

        if self.dead:
            image = self.get_dead_image()
        else:
            image = self.get_image()

        screen.blit(image, (draw_x, draw_y))


class BulletBill(pygame.sprite.Sprite):
    """炮弹 - 直线飞行敌人"""

    def __init__(self, x, y, direction=-1):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.enemy_type = ENEMY_BULLET_BILL

        # 位置和速度
        self.x = float(x)
        self.y = float(y)
        self.vel_x = 2.5 * direction

        # 状态
        self.alive = True
        self.dead = False
        self.death_timer = 0
        self.active = True

        # 方向
        self.direction = direction

        # 碰撞矩形
        self.rect = pygame.Rect(x, y, 16, 16)

    def update(self, tiles, camera_x):
        """更新炮弹状态"""
        if self.dead:
            self.update_death()
            return

        # 直线飞行，不受重力影响
        self.x += self.vel_x
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # 检查是否超出屏幕
        if self.x < camera_x - 32 or self.x > camera_x + SCREEN_WIDTH + 32:
            self.kill()

    def stomp(self):
        """被踩踏"""
        self.dead = True
        self.death_timer = 0

    def update_death(self):
        """更新死亡动画"""
        self.death_timer += 1
        self.y += 2  # 下落
        self.rect.y = int(self.y)
        if self.death_timer >= 30:
            self.kill()

    def get_image(self):
        """获取当前图像"""
        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 炮弹身体
        pygame.draw.ellipse(surf, (64, 64, 64), (0, 2, 16, 12))

        # 眼睛
        if self.direction == -1:
            pygame.draw.circle(surf, (255, 255, 255), (4, 6), 3)
            pygame.draw.circle(surf, (0, 0, 0), (3, 6), 2)
        else:
            pygame.draw.circle(surf, (255, 255, 255), (12, 6), 3)
            pygame.draw.circle(surf, (0, 0, 0), (13, 6), 2)

        # 愤怒表情
        pygame.draw.line(surf, (0, 0, 0), (4, 2), (8, 3), 1)
        pygame.draw.line(surf, (0, 0, 0), (8, 2), (12, 3), 1)

        return surf

    def get_dead_image(self):
        """获取死亡图像"""
        return self.get_image()

    def draw(self, screen, camera_x):
        """绘制炮弹"""
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y
        screen.blit(self.get_image(), (draw_x, draw_y))


class Bowser(pygame.sprite.Sprite):
    """酷霸王 - 最终BOSS"""

    def __init__(self, x, y):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.enemy_type = ENEMY_BOWSER

        # 位置和速度
        self.x = float(x)
        self.y = float(y)
        self.vel_x = 0.8
        self.vel_y = 0

        # 状态
        self.alive = True
        self.dead = False
        self.death_timer = 0
        self.active = False
        self.health = 5  # 需要5次攻击才能击败

        # 方向
        self.direction = -1

        # 碰撞矩形
        self.rect = pygame.Rect(x, y, 32, 32)

        # 动画
        self.frame = 0
        self.frame_timer = 0

        # 攻击
        self.fire_timer = 0
        self.fire_interval = 120  # 2秒喷火
        self.jumping = False

    def update(self, tiles, camera_x, player=None):
        """更新酷霸王状态"""
        if self.dead:
            self.update_death()
            return

        if not self.active:
            if self.x < camera_x + SCREEN_WIDTH + 64:
                self.active = True
            return

        # 应用物理
        self.vel_y += ENEMY_GRAVITY * 0.8
        if self.vel_y > TERMINAL_VELOCITY:
            self.vel_y = TERMINAL_VELOCITY

        # 碰撞检测
        self.check_tile_collision(tiles)

        # 更新位置
        self.x += self.vel_x
        self.y += self.vel_y
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # AI行为
        self.update_ai(player)

        # 更新动画
        self.update_animation()

        # 检查是否掉出屏幕
        if self.y > SCREEN_HEIGHT + 64:
            self.kill()

    def update_ai(self, player):
        """AI行为"""
        # 跳跃
        if not self.jumping and self.rect.bottom >= 208:
            if pygame.time.get_ticks() % 180 < 2:
                self.vel_y = -8
                self.jumping = True

        if self.vel_y >= 0:
            self.jumping = False

        # 面向玩家
        if player:
            if player.rect.centerx < self.rect.centerx:
                self.direction = -1
            else:
                self.direction = 1

        # 喷火（返回fire对象）
        self.fire_timer += 1
        if self.fire_timer >= self.fire_interval:
            self.fire_timer = 0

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

    def take_damage(self):
        """受到伤害"""
        self.health -= 1
        if self.health <= 0:
            self.dead = True
            self.death_timer = 0
        return self.health <= 0

    def stomp(self):
        """被踩踏（需要多次）"""
        return self.take_damage()

    def update_death(self):
        """更新死亡动画"""
        self.death_timer += 1
        self.y += 2
        self.rect.y = int(self.y)
        if self.death_timer >= 60:
            self.kill()

    def update_animation(self):
        """更新动画"""
        self.frame_timer += 1
        if self.frame_timer >= 10:
            self.frame_timer = 0
            self.frame = (self.frame + 1) % 4

    def get_image(self):
        """获取当前图像"""
        surf = pygame.Surface((32, 32), pygame.SRCALPHA)

        # 身体
        pygame.draw.ellipse(surf, (0, 128, 0), (4, 8, 24, 20))

        # 头部
        pygame.draw.circle(surf, (0, 168, 0), (16, 8), 10)

        # 角
        pygame.draw.polygon(surf, (255, 255, 0), [(10, 2), (8, 8), (12, 8)])
        pygame.draw.polygon(surf, (255, 255, 0), [(22, 2), (20, 8), (24, 8)])

        # 眼睛
        pygame.draw.circle(surf, (255, 0, 0), (12, 6), 3)
        pygame.draw.circle(surf, (255, 0, 0), (20, 6), 3)
        pygame.draw.circle(surf, (0, 0, 0), (12, 6), 1)
        pygame.draw.circle(surf, (0, 0, 0), (20, 6), 1)

        # 嘴巴
        if self.frame < 2:
            pygame.draw.rect(surf, (255, 0, 0), (10, 12, 12, 4))
            # 牙齿
            for i in range(4):
                pygame.draw.rect(surf, (255, 255, 255), (10 + i * 3, 12, 2, 2))

        # 龟壳
        pygame.draw.ellipse(surf, (139, 69, 19), (6, 18, 20, 12))

        # 喷火效果
        if self.frame >= 2 and self.direction == -1:
            pygame.draw.ellipse(surf, (255, 100, 0), (0, 8, 8, 4))
            pygame.draw.ellipse(surf, (255, 200, 0), (0, 9, 6, 2))
        elif self.frame >= 2:
            pygame.draw.ellipse(surf, (255, 100, 0), (24, 8, 8, 4))
            pygame.draw.ellipse(surf, (255, 200, 0), (26, 9, 6, 2))

        return surf

    def get_dead_image(self):
        """获取死亡图像"""
        surf = self.get_image()
        # 翻转表示死亡
        return pygame.transform.flip(surf, False, True)

    def draw(self, screen, camera_x):
        """绘制酷霸王"""
        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y

        if self.dead:
            image = self.get_dead_image()
        else:
            image = self.get_image()

        screen.blit(image, (draw_x, draw_y))


# 测试代码
if __name__ == "__main__":
    pygame.init()
    screen = pygame.display.set_mode((800, 600))

    print("=== 高级敌人系统测试 ===\n")

    # 创建敌人
    hammer_bro = HammerBro(100, 200)
    bullet = BulletBill(200, 100)
    bowser = Bowser(300, 180)

    enemies = [hammer_bro, bullet, bowser]

    # 测试渲染
    for enemy in enemies:
        image = enemy.get_image()
        print(f"{enemy.__class__.__name__}: {image.get_size()}")

    print("\n测试完成！")
    pygame.quit()
