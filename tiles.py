"""
Super Mario Bros - Tiles
瓦片系统
"""

import pygame
import random
from settings import *
from sprites.sprite_sheet import SpriteSheet

class Tile(pygame.sprite.Sprite):
    """瓦片基类"""

    def __init__(self, x, y, tile_type):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.tile_type = tile_type
        self.x = x
        self.y = y
        self.rect = pygame.Rect(x, y, TILE_SIZE, TILE_SIZE)
        self.solid = True
        self.visible = True

        # 动画
        self.frame = 0
        self.frame_timer = 0

        # 状态
        self.bumped = False
        self.bump_timer = 0
        self.bump_offset = 0
        self.used = False  # 问号砖块是否已使用

        # 设置图像
        self.update_image()

    def update_image(self):
        """更新瓦片图像"""
        if self.tile_type == TILE_GROUND:
            self.image = self.sprite_sheet.get_ground()
        elif self.tile_type == TILE_BRICK:
            self.image = self.sprite_sheet.get_brick()
        elif self.tile_type == TILE_QUESTION:
            self.image = self.sprite_sheet.get_question_block(self.frame)
        elif self.tile_type == TILE_HARD:
            self.image = self.sprite_sheet.get_hard_block()
        elif self.tile_type in [TILE_PIPE_TL, TILE_PIPE_TR, TILE_PIPE_BL, TILE_PIPE_BR]:
            self.update_pipe_image()
        elif self.tile_type == TILE_FLAGPOLE:
            self.image = self.sprite_sheet.get_flagpole()
        elif self.tile_type == TILE_FLAG_TOP:
            self.image = self.sprite_sheet.get_flagpole()
        else:
            self.image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)

    def update_pipe_image(self):
        """更新管道图像"""
        if self.tile_type == TILE_PIPE_TL:
            self.image = self.sprite_sheet.get_pipe("top_left")
        elif self.tile_type == TILE_PIPE_TR:
            self.image = self.sprite_sheet.get_pipe("top_right")
        elif self.tile_type == TILE_PIPE_BL:
            self.image = self.sprite_sheet.get_pipe("body_left")
        elif self.tile_type == TILE_PIPE_BR:
            self.image = self.sprite_sheet.get_pipe("body_right")

    def update(self):
        """更新瓦片状态"""
        if self.bumped:
            self.bump_timer += 1
            # 更明显的弹跳动画：先快速上弹，再慢速回落
            if self.bump_timer < 4:
                self.bump_offset = -4 * (self.bump_timer / 4)
            elif self.bump_timer < 8:
                progress = (self.bump_timer - 4) / 4
                self.bump_offset = -4 * (1.0 - progress)
            else:
                self.bumped = False
                self.bump_timer = 0
                self.bump_offset = 0

        # 问号砖块动画
        if self.tile_type == TILE_QUESTION and not self.used:
            self.frame_timer += 1
            if self.frame_timer >= 30:
                self.frame_timer = 0
                self.frame = (self.frame + 1) % 2
                self.update_image()

        # 问号砖块金光闪烁计时
        if self.tile_type == TILE_QUESTION and not self.used:
            self.glow_timer = getattr(self, 'glow_timer', 0) + 1

    def hit(self):
        """被撞击（从下方）"""
        if self.tile_type == TILE_QUESTION and not self.used:
            self.used = True
            self.bumped = True
            self.bump_timer = 0
            self.image = self.sprite_sheet.get_hard_block()
            return True
        elif self.tile_type == TILE_BRICK:
            self.bumped = True
            self.bump_timer = 0
            return False
        return False

    def break_brick(self):
        """碎裂砖块 - 返回碎片生成信息"""
        pos = (self.rect.x, self.rect.y)
        self.kill()
        return pos  # 返回位置供外部生成粒子

    def bump(self):
        """小撞击（小马里奥撞砖块）"""
        self.bumped = True
        self.bump_timer = 0

    def draw(self, screen, camera_x):
        """绘制瓦片"""
        if not self.visible:
            return

        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y + self.bump_offset

        # 只绘制屏幕内的瓦片
        if -TILE_SIZE < draw_x < SCREEN_WIDTH + TILE_SIZE:
            # 问号砖块金光闪烁（未使用时）
            if self.tile_type == TILE_QUESTION and not self.used:
                glow_timer = getattr(self, 'glow_timer', 0)
                # 闪烁金光边框
                glow_phase = (glow_timer // 6) % 4
                glow_colors = [
                    (255, 215, 0),    # 金
                    (255, 235, 100),  # 亮金
                    (255, 255, 150),  # 淡金
                    (255, 235, 100),  # 亮金
                ]
                glow_color = glow_colors[glow_phase]
                # 绘制金光边框
                pygame.draw.rect(screen, glow_color,
                                 (draw_x - 1, draw_y - 1, TILE_SIZE + 2, TILE_SIZE + 2), 1)

            screen.blit(self.image, (draw_x, draw_y))

            # 问号砖块使用后变暗叠加层
            if self.tile_type == TILE_QUESTION and self.used:
                dark_overlay = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
                dark_overlay.fill((0, 0, 0, 80))
                screen.blit(dark_overlay, (draw_x, draw_y))


class Ground(Tile):
    """地面瓦片"""

    def __init__(self, x, y):
        super().__init__(x, y, TILE_GROUND)


class Brick(Tile):
    """砖块"""

    def __init__(self, x, y):
        super().__init__(x, y, TILE_BRICK)


class QuestionBlock(Tile):
    """问号砖块"""

    def __init__(self, x, y, item_type=ITEM_COIN):
        super().__init__(x, y, TILE_QUESTION)
        self.item_type = item_type

    def hit(self):
        """被撞击"""
        if not self.used:
            self.used = True
            self.bumped = True
            self.bump_timer = 0
            self.image = self.sprite_sheet.get_hard_block()
            return self.item_type
        return None


class HardBlock(Tile):
    """不可碎砖块"""

    def __init__(self, x, y):
        super().__init__(x, y, TILE_HARD)


class Pipe(Tile):
    """管道"""

    def __init__(self, x, y, part="top_left"):
        if part == "top_left":
            super().__init__(x, y, TILE_PIPE_TL)
        elif part == "top_right":
            super().__init__(x, y, TILE_PIPE_TR)
        elif part == "body_left":
            super().__init__(x, y, TILE_PIPE_BL)
        elif part == "body_right":
            super().__init__(x, y, TILE_PIPE_BR)


class Flagpole(Tile):
    """旗杆"""

    def __init__(self, x, y, is_top=False):
        if is_top:
            super().__init__(x, y, TILE_FLAG_TOP)
        else:
            super().__init__(x, y, TILE_FLAGPOLE)
        self.is_top = is_top


class Flag(pygame.sprite.Sprite):
    """旗帜"""

    def __init__(self, x, y):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.image = self.sprite_sheet.get_flag()
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.y = float(y)
        self.sliding = False
        self.target_y = 0

    def update(self):
        """更新旗帜状态"""
        if self.sliding:
            if self.y < self.target_y:
                self.y += 3
                self.rect.y = int(self.y)
            else:
                self.sliding = False

    def start_slide(self, target_y):
        """开始下滑"""
        self.sliding = True
        self.target_y = target_y

    def draw(self, screen, camera_x):
        """绘制旗帜"""
        draw_x = self.rect.x - camera_x
        screen.blit(self.image, (draw_x, self.rect.y))


class Coin(pygame.sprite.Sprite):
    """金币"""

    def __init__(self, x, y):
        super().__init__()
        self.sprite_sheet = SpriteSheet()
        self.x = float(x)
        self.y = float(y)
        self.rect = pygame.Rect(x, y, 16, 16)
        self.collected = False

        # 动画
        self.frame = 0
        self.frame_timer = 0

        # 弹出动画
        self.popping = False
        self.pop_timer = 0
        self.pop_vel = -8

        self.update_image()

    def update_image(self):
        """更新图像"""
        self.image = self.sprite_sheet.get_coin(self.frame)

    def update(self, tiles=None):
        """更新金币状态"""
        if self.collected:
            return

        # 动画
        self.frame_timer += 1
        if self.frame_timer >= 8:
            self.frame_timer = 0
            self.frame = (self.frame + 1) % 4
            self.update_image()

        # 弹出动画
        if self.popping:
            self.pop_timer += 1
            self.y += self.pop_vel
            self.pop_vel += 0.5
            self.rect.y = int(self.y)

            if self.pop_timer >= 30:
                self.collected = True
                self.kill()

    def pop(self):
        """弹出动画"""
        self.popping = True
        self.pop_timer = 0
        self.pop_vel = -8

    def collect(self, player):
        """被收集"""
        if not self.collected:
            self.collected = True
            self.kill()

    def draw(self, screen, camera_x):
        """绘制金币"""
        if self.collected:
            return

        draw_x = self.rect.x - camera_x
        screen.blit(self.image, (draw_x, self.rect.y))
