"""
Super Mario Bros - Items
道具系统
"""

import pygame
from settings import *
from sprites.sprite_sheet import SpriteSheet

class Item(pygame.sprite.Sprite):
    """道具基类"""

    def __init__(self, x, y, item_type):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.item_type = item_type

        # 位置和速度
        self.x = float(x)
        self.y = float(y)
        self.vel_x = 0
        self.vel_y = 0

        # 状态
        self.active = False
        self.collected = False
        self.emerging = False
        self.emerge_timer = 0
        self.emerge_y = 0

        # 碰撞矩形
        self.rect = pygame.Rect(x, y, 16, 16)

        # 方向
        self.direction = 1

    def update(self, tiles):
        """更新道具状态"""
        if self.collected:
            return

        if self.emerging:
            self.update_emerge()
            return

        if not self.active:
            return

        # 应用物理
        self.vel_y += GRAVITY
        if self.vel_y > TERMINAL_VELOCITY:
            self.vel_y = TERMINAL_VELOCITY

        # 更新位置
        self.x += self.vel_x
        self.y += self.vel_y

        # 碰撞检测
        self.check_tile_collision(tiles)

        # 更新矩形
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def update_emerge(self):
        """更新弹出动画"""
        self.emerge_timer += 1
        self.y -= 1
        self.rect.y = int(self.y)

        if self.emerge_timer >= 16:
            self.emerging = False
            self.active = True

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

    def collect(self, player):
        """被收集"""
        self.collected = True
        self.kill()

    def emerge(self):
        """从砖块弹出"""
        self.emerging = True
        self.emerge_timer = 0
        self.emerge_y = self.y

    def draw(self, screen, camera_x):
        """绘制道具"""
        if self.collected:
            return

        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y

        screen.blit(self.image, (draw_x, draw_y))


class Mushroom(Item):
    """超级蘑菇"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_MUSHROOM)
        self.image = self.sprite_sheet.get_mushroom()
        self.vel_x = 1.5

    def collect(self, player):
        """被收集"""
        super().collect(player)
        player.power_up()
        # TODO: 添加分数显示


class FireFlower(Item):
    """火花"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_FIRE_FLOWER)
        self.frame = 0
        self.frame_timer = 0
        self.vel_x = 0
        self.update_image()

    def update_image(self):
        self.image = self.sprite_sheet.get_fire_flower(self.frame)

    def update(self, tiles):
        """更新火花状态"""
        if self.collected:
            return

        if self.emerging:
            self.update_emerge()
            return

        # 动画
        self.frame_timer += 1
        if self.frame_timer >= 10:
            self.frame_timer = 0
            self.frame = (self.frame + 1) % 4
            self.update_image()

    def collect(self, player):
        """被收集"""
        super().collect(player)
        player.fire_power()


class Star(Item):
    """无敌星"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_STAR)
        self.frame = 0
        self.frame_timer = 0
        self.vel_x = 2
        self.vel_y = -5
        self.bouncing = True
        self.update_image()

    def update_image(self):
        self.image = self.sprite_sheet.get_star(self.frame)

    def update(self, tiles):
        """更新无敌星状态"""
        if self.collected:
            return

        if self.emerging:
            self.update_emerge()
            return

        if not self.active:
            return

        # 动画
        self.frame_timer += 1
        if self.frame_timer >= 5:
            self.frame_timer = 0
            self.frame = (self.frame + 1) % 4
            self.update_image()

        # 应用物理
        self.vel_y += GRAVITY * 0.5
        if self.vel_y > TERMINAL_VELOCITY:
            self.vel_y = TERMINAL_VELOCITY

        # 更新位置
        self.x += self.vel_x
        self.y += self.vel_y

        # 碰撞检测
        self.check_tile_collision(tiles)

        # 更新矩形
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

    def check_tile_collision(self, tiles):
        """检测与瓦片的碰撞（弹跳）"""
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
                        self.vel_y = -8  # 弹跳

    def collect(self, player):
        """被收集"""
        super().collect(player)
        player.star_power()


class OneUpMushroom(Item):
    """1UP蘑菇"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_1UP)
        self.image = self.sprite_sheet.get_1up_mushroom()
        self.vel_x = 1.5

    def collect(self, player):
        """被收集"""
        super().collect(player)
        # TODO: 添加1UP逻辑


class CoinItem(Item):
    """金币道具"""

    def __init__(self, x, y):
        super().__init__(x, y, ITEM_COIN)
        self.frame = 0
        self.frame_timer = 0
        self.vel_x = 0
        self.update_image()

    def update_image(self):
        self.image = self.sprite_sheet.get_coin(self.frame)

    def update(self, tiles):
        """更新金币状态"""
        if self.collected:
            return

        if self.emerging:
            self.update_emerge()
            return

        # 动画
        self.frame_timer += 1
        if self.frame_timer >= 8:
            self.frame_timer = 0
            self.frame = (self.frame + 1) % 4
            self.update_image()

    def collect(self, player):
        """被收集"""
        super().collect(player)
        # TODO: 添加金币计数


class Fireball(pygame.sprite.Sprite):
    """火球"""

    def __init__(self, x, y, direction):
        super().__init__()
        self.x = float(x)
        self.y = float(y)
        self.vel_x = 5 * direction
        self.vel_y = 0
        self.direction = direction
        self.rect = pygame.Rect(x, y, 8, 8)
        self.lifetime = 60
        self.timer = 0

        # 创建火球图像
        self.image = pygame.Surface((8, 8), pygame.SRCALPHA)
        pygame.draw.circle(self.image, (255, 100, 0), (4, 4), 4)
        pygame.draw.circle(self.image, (255, 200, 0), (4, 4), 2)

    def update(self, tiles, enemies):
        """更新火球状态"""
        self.timer += 1
        if self.timer >= self.lifetime:
            self.kill()
            return

        # 应用物理
        self.vel_y += GRAVITY * 0.5

        # 更新位置
        self.x += self.vel_x
        self.y += self.vel_y

        # 碰撞检测
        for tile in tiles:
            if not tile.solid:
                continue

            if self.rect.colliderect(tile.rect):
                dx = self.rect.centerx - tile.rect.centerx
                dy = self.rect.centery - tile.rect.centery

                overlap_x = (self.rect.width + tile.rect.width) / 2 - abs(dx)
                overlap_y = (self.rect.height + tile.rect.height) / 2 - abs(dy)

                if overlap_x < overlap_y:
                    self.kill()
                    return
                else:
                    if dy > 0:
                        self.y = tile.rect.bottom
                        self.vel_y = 0
                    else:
                        self.y = tile.rect.top - self.rect.height
                        self.vel_y = -4  # 弹跳

        # 更新矩形
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # 检查敌人碰撞
        for enemy in enemies:
            if not enemy.dead and self.rect.colliderect(enemy.rect):
                enemy.stomp()
                self.kill()
                return

    def draw(self, screen, camera_x):
        """绘制火球"""
        draw_x = self.rect.x - camera_x
        screen.blit(self.image, (draw_x, self.rect.y))
