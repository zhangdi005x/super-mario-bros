"""
Super Mario Bros - Player (Mario)
完全还原原版马里奥物理和动画
"""

import pygame
import random
from settings import *
from sprites.sprite_sheet import SpriteSheet
from sound import get_sound_manager

class Mario(pygame.sprite.Sprite):
    """马里奥角色类"""

    def __init__(self, x, y):
        super().__init__()
        self.sprite_sheet = SpriteSheet()

        # 位置和速度
        self.x = float(x)
        self.y = float(y)
        self.vel_x = 0.0
        self.vel_y = 0.0

        # 状态
        self.state = MARIO_SMALL
        self.anim_state = ANIM_IDLE
        self.direction = 1  # 1=右, -1=左
        self.on_ground = False
        self.jumping = False
        self.jump_hold_time = 0

        # 跳跃缓冲和土狼时间（操作手感优化）
        self.jump_buffer_timer = 0  # 跳跃缓冲计时器
        self.coyote_timer = 0  # 土狼时间计时器

        # 屏幕震动请求
        self.shake_requested = False
        self.shake_duration = 0

        # 动画
        self.frame = 0
        self.frame_timer = 0
        self.frame_speed = 6  # 每6帧切换一次

        # 碰撞矩形
        self.rect = pygame.Rect(x, y, 16, 16)
        self.hitbox = pygame.Rect(x + 2, y, 12, 16)

        # 当前关卡主题
        self.theme = THEME_OVERWORLD

        # 水泡效果
        self.bubbles = []  # [(x, y, vel_y, radius, life), ...]
        self.bubble_timer = 0

        # 无敌时间
        self.invincible = 0
        self.invincible_timer = 0

        # 死亡动画
        self.dead = False
        self.death_timer = 0
        self.death_jump_vel = -8

        # 通关动画
        self.level_complete = False
        self.flag_sliding = False
        self.flag_slide_y = 0

        # 变身动画
        self.transforming = False
        self.transform_timer = 0

        # 更新精灵
        self.update_sprite()

    def update_sprite(self):
        """更新精灵图像"""
        if self.dead:
            self.image = self.sprite_sheet.get_mario_small(3, 1)
            return

        if self.state == MARIO_SMALL:
            if self.anim_state == ANIM_IDLE:
                self.image = self.sprite_sheet.get_mario_small(0, self.direction)
            elif self.anim_state == ANIM_WALK:
                self.image = self.sprite_sheet.get_mario_small(self.frame, self.direction)
            elif self.anim_state == ANIM_JUMP:
                self.image = self.sprite_sheet.get_mario_small(3, self.direction)
            elif self.anim_state == ANIM_SKID:
                self.image = self.sprite_sheet.get_mario_small(0, -self.direction)
        else:  # BIG or FIRE
            if self.anim_state == ANIM_IDLE:
                self.image = self.sprite_sheet.get_mario_big(0, self.direction)
            elif self.anim_state == ANIM_WALK:
                self.image = self.sprite_sheet.get_mario_big(self.frame, self.direction)
            elif self.anim_state == ANIM_JUMP:
                self.image = self.sprite_sheet.get_mario_big(3, self.direction)
            elif self.anim_state == ANIM_SKID:
                self.image = self.sprite_sheet.get_mario_big(0, -self.direction)
            elif self.anim_state == ANIM_DUCK:
                # 蹲下动画 - 使用缩小的精灵
                self.image = self.sprite_sheet.get_mario_small(0, self.direction)

    def update(self, tiles, enemies, items):
        """更新马里奥状态"""
        if self.dead:
            self.update_death()
            return

        if self.level_complete:
            self.update_flag_slide()
            return

        if self.transforming:
            self.update_transform()
            return

        # 处理输入
        self.handle_input()

        # 应用物理
        self.apply_physics()

        # 碰撞检测
        self.check_tile_collision(tiles)
        self.check_enemy_collision(enemies)
        self.check_item_collision(items)

        # 更新动画
        self.update_animation()

        # 更新精灵
        self.update_sprite()

        # 更新水泡效果（仅水下）
        if self.theme == THEME_UNDERWATER:
            self.update_bubbles()
        else:
            self.bubbles.clear()

        # 更新无敌时间
        if self.invincible > 0:
            self.invincible -= 1

    def handle_input(self):
        """处理输入"""
        keys = pygame.key.get_pressed()

        # 水平移动
        if keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.direction = 1
            if self.vel_x < 0 and self.on_ground:
                # 滑行减速
                self.vel_x += MARIO_SKID_DECEL
            else:
                self.vel_x += MARIO_WALK_ACCEL
            if keys[pygame.K_LSHIFT] or keys[pygame.K_r]:
                # 跑步
                if self.vel_x > MARIO_MAX_RUN_SPEED:
                    self.vel_x = MARIO_MAX_RUN_SPEED
            else:
                if self.vel_x > MARIO_MAX_WALK_SPEED:
                    self.vel_x = MARIO_MAX_WALK_SPEED
        elif keys[pygame.K_LEFT] or keys[pygame.K_a]:
            self.direction = -1
            if self.vel_x > 0 and self.on_ground:
                # 滑行减速
                self.vel_x -= MARIO_SKID_DECEL
            else:
                self.vel_x -= MARIO_WALK_ACCEL
            if keys[pygame.K_LSHIFT] or keys[pygame.K_r]:
                # 跑步
                if self.vel_x < -MARIO_MAX_RUN_SPEED:
                    self.vel_x = -MARIO_MAX_RUN_SPEED
            else:
                if self.vel_x < -MARIO_MAX_WALK_SPEED:
                    self.vel_x = -MARIO_MAX_WALK_SPEED
        else:
            # 减速
            if self.vel_x > 0:
                self.vel_x -= MARIO_DECEL
                if self.vel_x < 0:
                    self.vel_x = 0
            elif self.vel_x < 0:
                self.vel_x += MARIO_DECEL
                if self.vel_x > 0:
                    self.vel_x = 0

        # 跳跃 / 水下上浮
        jump_pressed = keys[pygame.K_SPACE] or keys[pygame.K_UP] or keys[pygame.K_w]
        if jump_pressed:
            if self.theme == THEME_UNDERWATER:
                # 水下：随时可上浮，不需要在地面上
                if self.on_ground and not self.jumping:
                    # 水下跳跃力减弱
                    self.jumping = True
                    self.jump_hold_time = 0
                    jump_force = MARIO_JUMP_FORCE if self.state == MARIO_SMALL else MARIO_JUMP_FORCE_BIG
                    self.vel_y = jump_force * UNDERWATER_JUMP_MULT
                    self.on_ground = False
                else:
                    # 按住跳跃键持续上浮（浮力）
                    self.vel_y += UNDERWATER_BUOYANCY
            else:
                # 正常跳跃 - 符合原版NES物理
                # 支持跳跃缓冲：落地前6帧按跳跃键，落地后自动触发
                if (self.on_ground or self.coyote_timer > 0) and not self.jumping:
                    self.jumping = True
                    self.jump_hold_time = 0
                    self.jump_buffer_timer = 0
                    self.coyote_timer = 0

                    # 基础跳跃力
                    if self.state == MARIO_SMALL:
                        jump_force = MARIO_JUMP_FORCE
                    else:
                        jump_force = MARIO_JUMP_FORCE_BIG

                    # 跑步时跳跃高度加成（原版特性）
                    speed_factor = abs(self.vel_x) / MARIO_MAX_RUN_SPEED
                    jump_force *= (1.0 + speed_factor * MARIO_JUMP_SPEED_BOOST)

                    self.vel_y = jump_force
                    self.on_ground = False
                elif self.jumping and self.jump_hold_time < MARIO_JUMP_HOLD_TIME:
                    # 按住跳跃键时重力减半（原版机制）
                    self.jump_hold_time += 1
                else:
                    # 设置跳跃缓冲
                    self.jump_buffer_timer = 6  # 6帧缓冲窗口
        else:
            self.jumping = False
            self.jump_hold_time = MARIO_JUMP_HOLD_TIME
            # 减少跳跃缓冲计时器
            if self.jump_buffer_timer > 0:
                self.jump_buffer_timer -= 1

    def apply_physics(self):
        """应用物理（根据主题调整）"""
        if self.theme == THEME_UNDERWATER:
            # 水下物理：重力减半
            self.vel_y += GRAVITY * UNDERWATER_GRAVITY_MULT
            # 水下终速更慢
            if self.vel_y > TERMINAL_VELOCITY * 0.6:
                self.vel_y = TERMINAL_VELOCITY * 0.6
            # 水下水平速度衰减（阻力）
            self.vel_x *= 0.98
        else:
            # 正常重力 - 按住跳跃键时重力减半（原版机制）
            gravity = GRAVITY
            if self.jumping and self.jump_hold_time > 0 and self.vel_y < 0:
                gravity = GRAVITY * 0.5  # 原版：按住跳跃键重力减半

            self.vel_y += gravity
            if self.vel_y > TERMINAL_VELOCITY:
                self.vel_y = TERMINAL_VELOCITY

        # 更新位置
        # 水下时水平速度减慢
        if self.theme == THEME_UNDERWATER:
            self.x += self.vel_x * UNDERWATER_SPEED_MULT
        else:
            self.x += self.vel_x
        self.y += self.vel_y

        # 更新碰撞矩形
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # 更新hitbox
        if self.state == MARIO_SMALL:
            self.hitbox = pygame.Rect(self.rect.x + 2, self.rect.y, 12, 16)
        else:
            self.hitbox = pygame.Rect(self.rect.x + 2, self.rect.y, 12, 32)

    def check_tile_collision(self, tiles):
        """检测与瓦片的碰撞"""
        # 保存之前的地面状态（用于土狼时间）
        was_on_ground = self.on_ground
        self.on_ground = False

        # 性能优化：只检测玩家附近的瓦片（±2个瓦片范围）
        px, py = int(self.x), int(self.y)
        check_range = TILE_SIZE * 3  # 3个瓦片范围

        for tile in tiles:
            if not tile.solid:
                continue

            # 快速跳过距离太远的瓦片
            if abs(tile.rect.x - px) > check_range or abs(tile.rect.y - py) > check_range:
                continue

            if self.hitbox.colliderect(tile.rect):
                # 计算重叠量
                dx = self.hitbox.centerx - tile.rect.centerx
                dy = self.hitbox.centery - tile.rect.centery

                # 计算重叠区域
                overlap_x = (self.hitbox.width + tile.rect.width) / 2 - abs(dx)
                overlap_y = (self.hitbox.height + tile.rect.height) / 2 - abs(dy)

                if overlap_x < overlap_y:
                    # 水平碰撞
                    if dx > 0:
                        self.x = tile.rect.right - 2
                    else:
                        self.x = tile.rect.left - self.hitbox.width - 2
                    self.vel_x = 0
                else:
                    # 垂直碰撞
                    if dy > 0:
                        # 从下方碰撞
                        self.y = tile.rect.bottom
                        self.vel_y = 0
                        # 撞到问号砖块或砖块
                        if tile.tile_type == TILE_QUESTION:
                            item_type = tile.hit()
                            if item_type is not None:
                                # 生成道具
                                if hasattr(self, 'level') and self.level:
                                    self.level.spawn_item(tile.rect.x, tile.rect.y, item_type)
                        elif tile.tile_type == TILE_BRICK:
                            if self.state != MARIO_SMALL:
                                tile.break_brick()
                            else:
                                tile.bump()
                    else:
                        # 从上方碰撞（落地）
                        self.y = tile.rect.top - self.hitbox.height
                        self.vel_y = 0
                        self.on_ground = True
                        self.jumping = False

                # 更新hitbox（使用修正后的坐标）
                self.hitbox.x = int(self.x) + 2
                self.hitbox.y = self.y

        # 同步更新rect（碰撞修正后必须同步，否则摄像机读取旧位置）
        self.rect.x = int(self.x)
        self.rect.y = int(self.y)

        # 土狼时间：离开平台后4帧内仍可跳跃
        if not self.on_ground and was_on_ground:
            # 刚离开地面，开始土狼时间
            self.coyote_timer = 4
        elif not self.on_ground and self.coyote_timer > 0:
            # 在空中，减少土狼时间
            self.coyote_timer -= 1
        elif self.on_ground:
            # 在地面上，重置土狼时间
            self.coyote_timer = 4

        # 跳跃缓冲：落地时如果缓冲有效，自动触发跳跃
        if self.on_ground and self.jump_buffer_timer > 0 and not self.jumping:
            self.jumping = True
            self.jump_hold_time = 0
            self.jump_buffer_timer = 0
            # 基础跳跃力
            if self.state == MARIO_SMALL:
                jump_force = MARIO_JUMP_FORCE
            else:
                jump_force = MARIO_JUMP_FORCE_BIG
            # 跑步时跳跃高度加成
            speed_factor = abs(self.vel_x) / MARIO_MAX_RUN_SPEED
            jump_force *= (1.0 + speed_factor * MARIO_JUMP_SPEED_BOOST)
            self.vel_y = jump_force
            self.on_ground = False

    def check_enemy_collision(self, enemies):
        """检测与敌人的碰撞"""
        if self.invincible > 0:
            return

        for enemy in enemies:
            if enemy.dead:
                continue

            # 食人花未露出管道时不检测碰撞（马里奥可以安全跳过）
            if hasattr(enemy, 'is_exposed') and not enemy.is_exposed():
                continue

            if self.hitbox.colliderect(enemy.rect):
                # 检查是否从上方踩踏
                if self.vel_y > 0 and self.hitbox.bottom < enemy.rect.centery:
                    # 踩踏敌人
                    enemy.stomp()
                    self.vel_y = MARIO_JUMP_FORCE * 0.6  # 小弹跳
                    get_sound_manager().play_stomp()
                    # 请求屏幕震动
                    self.shake_requested = True
                    self.shake_duration = 5
                    return
                else:
                    # 被敌人碰到
                    self.take_damage()

    def check_item_collision(self, items):
        """检测与道具的碰撞"""
        for item in items:
            if item.collected:
                continue

            if self.hitbox.colliderect(item.rect):
                item.collect(self)

    def take_damage(self):
        """受到伤害"""
        if self.invincible > 0:
            return

        if self.state == MARIO_SMALL:
            # 死亡
            self.die()
        else:
            # 变小
            self.state = MARIO_SMALL
            self.invincible = 120  # 2秒无敌
            self.rect.height = 16
            self.y = self.rect.y
            get_sound_manager().play_hurt()

    def die(self):
        """死亡"""
        self.dead = True
        self.death_timer = 0
        self.vel_y = self.death_jump_vel
        self.vel_x = 0

    def update_death(self):
        """更新死亡动画"""
        self.death_timer += 1

        if self.death_timer < 30:
            # 上升阶段
            self.vel_y += GRAVITY * 0.5
        else:
            # 下落阶段
            self.vel_y += GRAVITY

        self.y += self.vel_y
        self.rect.y = int(self.y)

    def power_up(self):
        """获得蘑菇变大"""
        if self.state == MARIO_SMALL:
            self.state = MARIO_BIG
            self.transforming = True
            self.transform_timer = 0
            self.rect.height = 32
            self.y -= 16
            get_sound_manager().play_powerup()

    def fire_power(self):
        """获得火花能力"""
        if self.state == MARIO_SMALL:
            self.state = MARIO_FIRE
            self.transforming = True
            self.transform_timer = 0
            self.rect.height = 32
            self.y -= 16
            get_sound_manager().play_powerup()
        elif self.state == MARIO_BIG:
            self.state = MARIO_FIRE
            get_sound_manager().play_powerup()

    def star_power(self):
        """获得无敌星"""
        self.invincible = 600  # 10秒无敌
        get_sound_manager().play_powerup()

    def update_transform(self):
        """更新变身动画"""
        self.transform_timer += 1
        if self.transform_timer >= 40:
            self.transforming = False

    def start_flag_slide(self, flag_x):
        """开始旗杆滑行"""
        self.level_complete = True
        self.flag_sliding = True
        self.flag_slide_y = self.y
        self.x = flag_x - 8
        self.vel_x = 0
        self.vel_y = 3  # 滑行速度

    def update_flag_slide(self):
        """更新旗杆滑行动画"""
        if self.flag_sliding:
            self.y += self.vel_y
            self.rect.y = int(self.y)

            # 检查是否到达地面
            if self.y >= 208:  # 地面位置
                self.y = 208
                self.flag_sliding = False
                self.vel_y = 0

    def update_animation(self):
        """更新动画"""
        self.frame_timer += 1

        if abs(self.vel_x) > 0.1:
            self.anim_state = ANIM_WALK
            if self.frame_timer >= self.frame_speed:
                self.frame_timer = 0
                self.frame = (self.frame + 1) % 3
        else:
            self.anim_state = ANIM_IDLE
            self.frame = 0

        if not self.on_ground:
            self.anim_state = ANIM_JUMP

        # 水下游泳动画
        if self.theme == THEME_UNDERWATER:
            self.anim_state = ANIM_SWIM

        # 滑行检测
        if (self.vel_x > 0 and pygame.key.get_pressed()[pygame.K_LEFT]) or \
           (self.vel_x < 0 and pygame.key.get_pressed()[pygame.K_RIGHT]):
            self.anim_state = ANIM_SKID

    def update_bubbles(self):
        """更新水泡效果（水下主题）"""
        self.bubble_timer += 1

        # 每隔一段时间生成新气泡
        if self.bubble_timer >= 12:
            self.bubble_timer = 0
            bx = self.rect.centerx + random.randint(-4, 4)
            by = self.rect.top + random.randint(0, 8)
            radius = random.randint(2, 4)
            self.bubbles.append([bx, by, -0.5, radius, 60])

        # 更新现有气泡
        new_bubbles = []
        for bx, by, vy, radius, life in self.bubbles:
            by += vy
            bx += random.uniform(-0.3, 0.3)  # 轻微左右漂移
            life -= 1
            if life > 0 and by > -10:
                new_bubbles.append([bx, by, vy, radius, life])
        self.bubbles = new_bubbles

    def draw(self, screen, camera_x):
        """绘制马里奥"""
        # 绘制水泡（在角色下面，先绘制）
        if self.theme == THEME_UNDERWATER:
            for bx, by, vy, radius, life in self.bubbles:
                draw_bx = int(bx - camera_x)
                draw_by = int(by)
                alpha = min(255, life * 4)
                bubble_color = (200, 220, 255)
                pygame.draw.circle(screen, bubble_color, (draw_bx, draw_by), radius, 1)

        draw_x = self.rect.x - camera_x
        draw_y = self.rect.y

        # 无敌星颜色循环：红->绿->蓝->黄
        if self.invincible > 0:
            if self.invincible % 3 == 0:
                return  # 闪烁间隔跳帧

            colors = [
                (255, 80, 80),   # 红
                (80, 255, 80),   # 绿
                (80, 80, 255),   # 蓝
                (255, 255, 80),  # 黄
            ]
            color_index = (self.invincible // 4) % len(colors)

            # 给精灵添加颜色叠加
            tinted = self.image.copy()
            tinted.fill(colors[color_index], special_flags=pygame.BLEND_MULT)
            screen.blit(tinted, (draw_x, draw_y))
            return

        # 变身闪烁效果 - 颜色循环
        if self.transforming:
            if self.transform_timer % 3 == 0:
                return  # 闪烁间隔跳帧

            t_colors = [
                (255, 255, 255),  # 白
                (255, 255, 0),    # 黄
                (0, 255, 255),    # 青
            ]
            t_idx = (self.transform_timer // 3) % len(t_colors)
            tinted = self.image.copy()
            tinted.fill(t_colors[t_idx], special_flags=pygame.BLEND_MULT)
            screen.blit(tinted, (draw_x, draw_y))
            return

        screen.blit(self.image, (draw_x, draw_y))
