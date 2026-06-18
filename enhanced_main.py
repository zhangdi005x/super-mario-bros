"""
Super Mario Bros - 增强版主游戏
集成所有优化系统
"""

import pygame
import sys
import os
from settings import *
from player import Mario
from level import Level
from tiles import Coin
from sound import SoundManager
from save_system import get_save_system
from transitions import get_transition_manager, get_particle_system
from advanced_enemies import HammerBro, BulletBill, Bowser


class EnhancedGame:
    """增强版游戏主类"""

    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        # 全屏状态
        self.fullscreen = False

        # 获取显示器信息
        info = pygame.display.Info()
        self.screen_width = info.current_w
        self.screen_height = info.current_h

        # 创建窗口
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption("Super Mario Bros - 超级马里奥兄弟")

        # 创建缩放表面
        self.game_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

        # 时钟
        self.clock = pygame.time.Clock()

        # 游戏状态 - 从启动画面开始
        self.state = STATE_BOOT

        # 摄像机
        self.camera_x = 0

        # 当前关卡
        self.current_world = 1
        self.current_stage = 1

        # 关卡
        self.level = None
        self.player = None

        # 分数
        self.score = 0
        self.coins = 0
        self.lives = 3
        self.time = LEVEL_TIME
        self.time_timer = 0

        # 字体
        self.font = pygame.font.Font(None, 16)
        self.font_large = pygame.font.Font(None, 32)

        # 系统
        self.sound_manager = SoundManager()
        self.save_system = get_save_system()
        self.transition_manager = get_transition_manager()
        self.particle_system = get_particle_system()

        # 启动画面
        self.boot_timer = 0
        self.boot_logo_y = -50  # Logo初始位置（屏幕外）
        self.boot_logo_target_y = SCREEN_HEIGHT // 2 - 30  # Logo目标位置
        self.boot_phase = 0  # 0=滑入, 1=停留, 2=淡出

        # 标题画面
        self.title_timer = 0
        self.title_selection = 0  # 0=开始, 1=选关, 2=继续

        # 暂停
        self.paused = False

        # 屏幕震动效果
        self.screen_shake = 0
        self.shake_offset_x = 0
        self.shake_offset_y = 0

        # 选关界面
        self.world_select = False
        self.select_world = 1
        self.select_stage = 1

        # 分数飘字
        self.score_popups = []

        # 加载存档
        self.load_save()

    def load_save(self):
        """加载存档"""
        save_data = self.save_system.data
        self.score = save_data.get('score', 0)
        self.coins = save_data.get('coins', 0)
        self.lives = save_data.get('lives', 3)

    def save_game(self):
        """保存游戏"""
        self.save_system.save({
            'current_world': self.current_world,
            'current_stage': self.current_stage,
            'score': self.score,
            'coins': self.coins,
            'lives': self.lives,
        })

    def toggle_fullscreen(self):
        """切换全屏模式"""
        self.fullscreen = not self.fullscreen
        if self.fullscreen:
            # 使用显示器实际分辨率
            self.screen = pygame.display.set_mode(
                (self.screen_width, self.screen_height),
                pygame.FULLSCREEN
            )
        else:
            self.screen = pygame.display.set_mode(
                (WINDOW_WIDTH, WINDOW_HEIGHT),
                pygame.RESIZABLE
            )
        # 强制刷新显示
        pygame.display.flip()

    def run(self):
        """运行游戏"""
        running = True

        while running:
            # 处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    self.handle_keydown(event.key)
                elif event.type == pygame.VIDEORESIZE:
                    # 窗口大小改变
                    if not self.fullscreen:
                        self.screen = pygame.display.set_mode(
                            (event.w, event.h),
                            pygame.RESIZABLE
                        )

            # 更新
            try:
                self.update()
            except Exception as e:
                print(f"Update error: {e}")
                import traceback
                traceback.print_exc()

            # 绘制
            try:
                self.draw()
            except Exception as e:
                print(f"Draw error: {e}")
                import traceback
                traceback.print_exc()

            # 控制帧率
            self.clock.tick(FPS)

        # 保存游戏
        self.save_game()

        pygame.quit()
        sys.exit()

    def handle_keydown(self, key):
        """处理按键"""
        # 全局按键
        if key == pygame.K_F11:
            self.toggle_fullscreen()
            return

        if key == pygame.K_F5:
            self.restart_game()
            return

        # 标题画面
        if self.state == STATE_TITLE:
            if key == pygame.K_RETURN or key == pygame.K_SPACE:
                if self.title_selection == 0:
                    self.start_new_game()
                elif self.title_selection == 1:
                    self.world_select = True
                elif self.title_selection == 2:
                    self.continue_game()
            elif key == pygame.K_UP:
                self.title_selection = (self.title_selection - 1) % 3
            elif key == pygame.K_DOWN:
                self.title_selection = (self.title_selection + 1) % 3
            elif key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()
            return

        # 选关界面
        if self.world_select:
            if key == pygame.K_ESCAPE:
                self.world_select = False
            elif key == pygame.K_RETURN:
                self.load_level(self.select_world, self.select_stage)
                self.world_select = False
            elif key == pygame.K_LEFT:
                self.select_stage = max(1, self.select_stage - 1)
            elif key == pygame.K_RIGHT:
                self.select_stage = min(4, self.select_stage + 1)
            elif key == pygame.K_UP:
                self.select_world = max(1, self.select_world - 1)
            elif key == pygame.K_DOWN:
                self.select_world = min(8, self.select_world + 1)
            return

        # 暂停
        if self.state == STATE_PLAYING:
            if key == pygame.K_p or key == pygame.K_PAUSE:
                self.paused = not self.paused
                if self.paused:
                    self.sound_manager.stop_music()
                else:
                    self.sound_manager.play_music('overworld')
                return

        if self.paused:
            return

        # 游戏状态
        if self.state == STATE_PLAYING:
            if key == pygame.K_m:
                self.sound_manager.toggle_music()
            elif key == pygame.K_ESCAPE:
                self.paused = True

        elif self.state == STATE_GAMEOVER:
            if key == pygame.K_RETURN:
                self.restart_game()

        elif self.state == STATE_DEAD:
            pass  # 死亡动画中不处理按键

    def start_new_game(self):
        """开始新游戏"""
        self.state = STATE_PLAYING
        self.score = 0
        self.coins = 0
        self.lives = 3
        self.current_world = 1
        self.current_stage = 1
        self.load_level(1, 1)

    def continue_game(self):
        """继续游戏"""
        save_data = self.save_system.data
        self.current_world = save_data.get('current_world', 1)
        self.current_stage = save_data.get('current_stage', 1)
        self.score = save_data.get('score', 0)
        self.coins = save_data.get('coins', 0)
        self.lives = save_data.get('lives', 3)
        self.state = STATE_PLAYING
        self.load_level(self.current_world, self.current_stage)

    def load_level(self, world, stage):
        """加载关卡"""
        # 开始过渡动画
        self.transition_manager.start_transition(
            'level_intro',
            duration=90,
            callback=lambda: self._do_load_level(world, stage),
            data={'world': world, 'stage': stage, 'lives': self.lives}
        )

    def _do_load_level(self, world, stage):
        """实际加载关卡"""
        self.state = STATE_PLAYING
        self.camera_x = 0
        self.current_world = world
        self.current_stage = stage
        self.level = Level(world, stage)
        self.player = Mario(self.level.player_start_x, self.level.player_start_y)
        self.player.level = self.level  # 设置关卡引用，用于生成道具
        self.time = LEVEL_TIME
        self.paused = False
        self.sound_manager.play_music('overworld')

    def update(self):
        """更新游戏状态"""
        # 更新过渡动画
        if self.transition_manager.is_active():
            self.transition_manager.update()
            # 死亡状态下也要更新死亡计时器
            if self.state == STATE_DEAD:
                self.update_dead()
            return

        # 更新粒子
        self.particle_system.update()

        # 更新分数飘字
        self.update_score_popups()

        # 启动画面
        if self.state == STATE_BOOT:
            self.update_boot()
            return

        if self.state == STATE_TITLE:
            self.title_timer += 1
            return

        if self.state == STATE_GAMEOVER:
            return

        if self.state == STATE_DEAD:
            self.update_dead()
            return

        if self.state == STATE_LEVEL_COMPLETE:
            self.update_level_complete()
            return

        if self.paused:
            return

        if self.state != STATE_PLAYING or self.level is None or self.player is None:
            return

        # 记录之前的状态
        prev_jumping = self.player.jumping
        prev_tile_count = len(self.level.tiles)

        # 更新玩家
        self.player.update(self.level.tiles, self.level.enemies, self.level.items)

        # 播放跳跃音效
        if self.player.jumping and not prev_jumping:
            self.sound_manager.play_jump()

        # 检测砖块破碎（瓦片数量减少）
        current_tile_count = len(self.level.tiles)
        if current_tile_count < prev_tile_count:
            # 生成砖块碎片效果
            bx = self.player.rect.centerx
            by = self.player.rect.top - 8
            self.particle_system.emit(bx - 8, by, 'brick', 4)
            self.sound_manager.play_sound('break')
            self.trigger_shake(5)  # 砖块破碎时屏幕震动

        # 检测玩家请求的屏幕震动（踩踏敌人等）
        if hasattr(self.player, 'shake_requested') and self.player.shake_requested:
            self.trigger_shake(self.player.shake_duration)
            self.player.shake_requested = False
            self.player.shake_duration = 0

        # 检查金币收集
        for item in list(self.level.items):
            if hasattr(item, 'collected') and item.collected:
                if isinstance(item, Coin) or (hasattr(item, 'item_type') and item.item_type == ITEM_COIN):
                    self.coins += 1
                    self.score += SCORE_COIN
                    self.sound_manager.play_coin()
                    # 添加分数飘字
                    self.add_score_popup(item.rect.x, item.rect.y, SCORE_COIN)
                    # 添加金币粒子
                    self.particle_system.emit(item.rect.x, item.rect.y, 'coin', 5)

        # 更新摄像机（必须在关卡更新之前，确保绘制位置正确）
        if self.player and self.level:
            # 硬跟随：让玩家保持在屏幕中央偏左（1/3处）
            target_x = self.player.rect.centerx - SCREEN_WIDTH // 3

            # 立即跟随（不等待玩家走过死区）
            self.camera_x = target_x

            # 限制摄像机范围
            if self.camera_x < 0:
                self.camera_x = 0
            max_camera = self.level.width - SCREEN_WIDTH
            if max_camera > 0 and self.camera_x > max_camera:
                self.camera_x = max_camera

            # 防止玩家走出屏幕左侧
            if self.player.rect.x < self.camera_x:
                self.player.rect.x = self.camera_x
                self.player.x = self.camera_x
                self.player.vel_x = 0

            # 调试：每30帧记录一次摄像机位置
            if not hasattr(self, '_cam_debug'):
                self._cam_debug = 0
            self._cam_debug += 1
            if self._cam_debug % 30 == 0:
                with open('camera_debug.log', 'w') as f:
                    f.write(f"Player rect.x={self.player.rect.x}, centerx={self.player.rect.centerx}\n")
                    f.write(f"Camera x={self.camera_x}\n")
                    f.write(f"Level width={self.level.width}\n")

        # 更新关卡（传入玩家引用用于食人花位置检测）
        self.level.update(self.camera_x, self.player)

        # 更新屏幕震动
        self.update_screen_shake()

        # 检查旗杆
        self.level.check_flagpole(self.player)

        # 检查死亡
        if self.player.dead:
            self.state = STATE_DEAD
            self.death_timer = 0
            self.sound_manager.play_death()

        # 检查通关
        if self.player.level_complete:
            self.state = STATE_LEVEL_COMPLETE
            self.level_complete_timer = 0
            self.sound_manager.play_level_complete()
            # 标记关卡完成
            self.save_system.complete_level(self.current_world, self.current_stage)

        # 更新时间
        self.time_timer += 1
        if self.time_timer >= 60:
            self.time_timer = 0
            self.time -= 1
            if self.time <= 100 and self.time % 10 == 0:
                self.sound_manager.play_sound('time_warning')
            if self.time <= 0:
                self.player.die()

    def update_boot(self):
        """更新启动画面"""
        # 如果过渡动画正在进行，不更新
        if self.transition_manager.is_active():
            return

        self.boot_timer += 1

        # 阶段0: Logo滑入 (0-60帧)
        if self.boot_timer <= 60:
            progress = self.boot_timer / 60
            # 缓动函数 - 丝滑过渡
            eased_progress = 1 - (1 - progress) ** 3  # easeOutCubic
            self.boot_logo_y = -50 + (self.boot_logo_target_y + 50) * eased_progress

        # 阶段1: Logo停留 (60-90帧)
        elif self.boot_timer <= 90:
            pass

        # 阶段2: 切换到标题画面
        else:
            self.state = STATE_TITLE
            self.boot_timer = 0

    def update_camera(self):
        """更新摄像机 - 始终跟随玩家"""
        if self.player is None or self.level is None:
            return

        # 让玩家保持在屏幕中央
        self.camera_x = self.player.rect.centerx - SCREEN_WIDTH // 2

        # 限制摄像机范围
        if self.camera_x < 0:
            self.camera_x = 0
        max_camera = self.level.width - SCREEN_WIDTH
        if max_camera > 0 and self.camera_x > max_camera:
            self.camera_x = max_camera

        # 防止玩家走出屏幕左侧
        if self.player.rect.x < self.camera_x:
            self.player.rect.x = self.camera_x
            self.player.x = self.camera_x
            self.player.vel_x = 0

    def trigger_shake(self, duration=5):
        """触发屏幕震动效果"""
        self.screen_shake = duration

    def update_screen_shake(self):
        """更新屏幕震动效果"""
        if self.screen_shake > 0:
            self.shake_offset_x = random.randint(-2, 2)
            self.shake_offset_y = random.randint(-2, 2)
            self.screen_shake -= 1
        else:
            self.shake_offset_x = 0
            self.shake_offset_y = 0

    def update_dead(self):
        """更新死亡状态"""
        self.death_timer += 1
        self.player.update(None, None, None)

        if self.death_timer >= 120:
            self.lives -= 1
            if self.lives <= 0:
                self.state = STATE_GAMEOVER
                self.sound_manager.play_gameover()
            else:
                self.restart_level()

    def update_level_complete(self):
        """更新通关状态"""
        self.level_complete_timer += 1
        self.player.update(None, None, None)

        if self.level_complete_timer == 1:
            time_bonus = self.time * 50
            self.score += time_bonus

        if self.level_complete_timer >= 180:
            self.next_level()

    def next_level(self):
        """进入下一关"""
        self.current_stage += 1
        if self.current_stage > 4:
            self.current_stage = 1
            self.current_world += 1
            if self.current_world > 8:
                self.current_world = 1
                self.current_stage = 1

        self.load_level(self.current_world, self.current_stage)

    def restart_level(self):
        """重新开始关卡"""
        # 重置死亡状态
        self.state = STATE_PLAYING
        self.load_level(self.current_world, self.current_stage)

    def restart_game(self):
        """重新开始游戏"""
        self.state = STATE_TITLE
        self.score = 0
        self.coins = 0
        self.lives = 3
        self.current_world = 1
        self.current_stage = 1

    def add_score_popup(self, x, y, score):
        """添加分数飘字"""
        self.score_popups.append({
            'x': x,
            'y': y,
            'score': score,
            'timer': 0,
            'vel_y': -1.5,
        })

    def update_score_popups(self):
        """更新分数飘字"""
        for popup in self.score_popups[:]:
            popup['y'] += popup['vel_y']
            popup['timer'] += 1
            if popup['timer'] >= 30:
                self.score_popups.remove(popup)

    def draw(self):
        """绘制游戏"""
        # 绘制过渡动画
        if self.transition_manager.is_active():
            self.transition_manager.draw(self.game_surface)
            self.scale_and_flip()
            return

        # 绘制启动画面
        if self.state == STATE_BOOT:
            self.draw_boot()
            self.scale_and_flip()
            return

        if self.state == STATE_TITLE:
            self.draw_title()
            self.scale_and_flip()
            return

        if self.world_select:
            self.draw_world_select()
            self.scale_and_flip()
            return

        # 绘制背景
        if self.level and hasattr(self.level, 'theme'):
            if self.level.theme == 1:  # underground
                self.game_surface.fill((0, 0, 0))
            elif self.level.theme == 2:  # underwater
                self.game_surface.fill((0, 0, 107))
            elif self.level.theme == 3:  # castle
                self.game_surface.fill((0, 0, 0))
            else:
                self.game_surface.fill(SKY_BLUE)
        else:
            self.game_surface.fill(SKY_BLUE)

        # 绘制关卡
        if self.level:
            self.level.draw(self.game_surface, self.camera_x)

        # 绘制粒子
        self.particle_system.draw(self.game_surface, self.camera_x)

        # 绘制玩家
        if self.player:
            self.player.draw(self.game_surface, self.camera_x)

        # 绘制分数飘字
        self.draw_score_popups()

        # 绘制UI
        self.draw_ui()

        # 绘制暂停画面
        if self.paused:
            self.draw_pause()

        # 绘制死亡画面
        if self.state == STATE_DEAD:
            self.draw_death()

        # 绘制游戏结束画面
        if self.state == STATE_GAMEOVER:
            self.draw_gameover()

        # 绘制通关画面
        if self.state == STATE_LEVEL_COMPLETE:
            self.draw_level_complete()

        self.scale_and_flip()

    def scale_and_flip(self):
        """缩放并翻转显示"""
        # 应用屏幕震动偏移
        offset_x = int(self.shake_offset_x)
        offset_y = int(self.shake_offset_y)

        if self.fullscreen:
            # 全屏模式：保持宽高比，居中显示，使用整数倍缩放
            screen_w, screen_h = self.screen.get_size()
            scale_x = screen_w / SCREEN_WIDTH
            scale_y = screen_h / SCREEN_HEIGHT
            scale = min(scale_x, scale_y)
            # 使用整数倍缩放，保持像素清晰
            scale = max(1, int(scale))
            new_w = SCREEN_WIDTH * scale
            new_h = SCREEN_HEIGHT * scale
            scaled = pygame.transform.scale(self.game_surface, (new_w, new_h))
            x = (screen_w - new_w) // 2 + offset_x
            y = (screen_h - new_h) // 2 + offset_y
            self.screen.fill(BLACK)
            self.screen.blit(scaled, (x, y))
        else:
            # 窗口模式：拉伸适配窗口
            screen_w, screen_h = self.screen.get_size()
            scaled = pygame.transform.scale(self.game_surface, (screen_w, screen_h))
            self.screen.blit(scaled, (offset_x, offset_y))

        pygame.display.flip()

    def draw_boot(self):
        """绘制启动画面 - NES风格"""
        # 黑色背景
        self.game_surface.fill(BLACK)

        # 绘制Nintendo Logo
        logo_text = "NINTENDO"
        logo_surface = self.font_large.render(logo_text, True, WHITE)
        logo_rect = logo_surface.get_rect(center=(SCREEN_WIDTH // 2, int(self.boot_logo_y)))
        self.game_surface.blit(logo_surface, logo_rect)

        # 绘制装饰线
        if self.boot_timer > 30:
            line_y = int(self.boot_logo_y) + 20
            line_width = min(100, (self.boot_timer - 30) * 2)
            pygame.draw.rect(self.game_surface, (200, 200, 200),
                           (SCREEN_WIDTH // 2 - line_width // 2, line_y, line_width, 2))

    def draw_title(self):
        """绘制标题画面"""
        self.game_surface.fill(BLACK)

        # 背景装饰
        self.draw_title_background()

        # 标题
        title = self.font_large.render("SUPER MARIO BROS.", True, (255, 165, 0))
        self.game_surface.blit(title, (30, 40))

        # 版权
        copyright_text = self.font.render("©1985 NINTENDO", True, (200, 200, 200))
        self.game_surface.blit(copyright_text, (65, 80))

        # 菜单选项
        menu_items = ["START GAME", "SELECT LEVEL", "CONTINUE"]
        for i, item in enumerate(menu_items):
            color = WHITE if i == self.title_selection else (150, 150, 150)
            text = self.font.render(item, True, color)
            self.game_surface.blit(text, (80, 120 + i * 20))

            # 选择指示器
            if i == self.title_selection:
                if self.title_timer % 30 < 15:
                    pygame.draw.rect(self.game_surface, RED, (65, 120 + i * 20, 8, 8))

        # 最高分
        high_score = self.save_system.data.get('high_score', 0)
        hs_text = self.font.render(f"HIGH SCORE: {high_score:06d}", True, GOLD)
        self.game_surface.blit(hs_text, (60, 200))

        # 进度
        progress = self.save_system.get_progress()
        prog_text = self.font.render(f"PROGRESS: {progress:.1f}%", True, GREEN)
        self.game_surface.blit(prog_text, (75, 220))

        # 闪烁提示
        if self.title_timer % 60 < 30:
            prompt = self.font.render("PRESS ENTER", True, WHITE)
            self.game_surface.blit(prompt, (80, 250))

    def draw_title_background(self):
        """绘制标题背景装饰"""
        # 简单的地面
        for x in range(0, SCREEN_WIDTH, 16):
            pygame.draw.rect(self.game_surface, (139, 90, 43), (x, 220, 16, 16))
            pygame.draw.rect(self.game_surface, (101, 50, 14), (x, 236, 16, 4))

        # 简单的砖块
        for x in [40, 56, 72, 88]:
            pygame.draw.rect(self.game_surface, BRICK_COLOR, (x, 180, 16, 16))
            pygame.draw.rect(self.game_surface, BRICK_DARK, (x, 180, 16, 16), 1)

        # 问号砖块
        pygame.draw.rect(self.game_surface, QUESTION_COLOR, (104, 180, 16, 16))
        pygame.draw.rect(self.game_surface, (200, 150, 0), (104, 180, 16, 16), 1)

        # 简单的管道
        pygame.draw.rect(self.game_surface, PIPE_GREEN, (150, 196, 16, 24))
        pygame.draw.rect(self.game_surface, PIPE_DARK_GREEN, (150, 196, 16, 24), 1)
        pygame.draw.rect(self.game_surface, PIPE_GREEN, (148, 192, 20, 4))

    def draw_world_select(self):
        """绘制选关界面"""
        self.game_surface.fill(BLACK)

        # 标题
        title = self.font_large.render("SELECT WORLD", True, WHITE)
        self.game_surface.blit(title, (40, 20))

        # 关卡网格
        for world in range(1, 9):
            for stage in range(1, 5):
                x = 40 + (stage - 1) * 50
                y = 60 + (world - 1) * 25

                # 检查是否已完成
                if self.save_system.is_level_completed(world, stage):
                    color = GREEN
                    text = "✓"
                else:
                    color = WHITE
                    text = f"{world}-{stage}"

                # 当前选择高亮
                if world == self.select_world and stage == self.select_stage:
                    pygame.draw.rect(self.game_surface, (100, 100, 100), (x - 5, y - 2, 45, 18))
                    color = YELLOW

                # 绘制关卡文字
                level_text = self.font.render(text, True, color)
                self.game_surface.blit(level_text, (x, y))

        # 说明
        help_text = self.font.render("Use ARROWS + ENTER", True, (150, 150, 150))
        self.game_surface.blit(help_text, (50, 260))

    def draw_pause(self):
        """绘制暂停画面"""
        # 半透明遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 128))
        self.game_surface.blit(overlay, (0, 0))

        # PAUSED文字
        pause_text = self.font_large.render("PAUSED", True, WHITE)
        self.game_surface.blit(pause_text, (80, 100))

        # 当前状态
        score_text = self.font.render(f"SCORE: {self.score}", True, WHITE)
        self.game_surface.blit(score_text, (90, 140))

        lives_text = self.font.render(f"LIVES: {self.lives}", True, WHITE)
        self.game_surface.blit(lives_text, (90, 160))

        # 提示
        prompt = self.font.render("Press P to resume", True, (200, 200, 200))
        self.game_surface.blit(prompt, (65, 200))

    def draw_score_popups(self):
        """绘制分数飘字"""
        for popup in self.score_popups:
            x = int(popup['x'] - self.camera_x)
            y = int(popup['y'])
            text = self.font.render(str(popup['score']), True, WHITE)
            self.game_surface.blit(text, (x, y))

    def draw_ui(self):
        """绘制UI"""
        # MARIO标签和分数
        mario_label = self.font.render("MARIO", True, WHITE)
        self.game_surface.blit(mario_label, (16, 8))

        score_text = self.font.render(f"{self.score:06d}", True, WHITE)
        self.game_surface.blit(score_text, (16, 16))

        # 金币
        coin_text = self.font.render(f"×{self.coins:02d}", True, WHITE)
        self.game_surface.blit(coin_text, (96, 16))

        # 世界
        world_label = self.font.render("WORLD", True, WHITE)
        self.game_surface.blit(world_label, (150, 8))

        world_text = self.font.render(f"{self.current_world}-{self.current_stage}", True, WHITE)
        self.game_surface.blit(world_text, (155, 16))

        # 时间
        time_label = self.font.render("TIME", True, WHITE)
        self.game_surface.blit(time_label, (210, 8))

        time_text = self.font.render(f"{self.time:03d}", True, WHITE)
        self.game_surface.blit(time_text, (215, 16))

        # 生命
        lives_text = self.font.render(f"×{self.lives}", True, WHITE)
        self.game_surface.blit(lives_text, (16, 24))

    def draw_death(self):
        """绘制死亡画面"""
        alpha = min(255, self.death_timer * 4)
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, alpha))
        self.game_surface.blit(overlay, (0, 0))

    def draw_gameover(self):
        """绘制游戏结束画面"""
        self.game_surface.fill(BLACK)

        gameover_text = self.font_large.render("GAME OVER", True, WHITE)
        self.game_surface.blit(gameover_text, (60, 100))

        # 最终分数
        score_text = self.font.render(f"FINAL SCORE: {self.score}", True, GOLD)
        self.game_surface.blit(score_text, (65, 140))

        prompt_text = self.font.render("PRESS ENTER TO CONTINUE", True, WHITE)
        self.game_surface.blit(prompt_text, (35, 180))

    def draw_level_complete(self):
        """绘制通关画面"""
        complete_text = self.font.render("LEVEL COMPLETE!", True, WHITE)
        self.game_surface.blit(complete_text, (70, 30))

        score_text = self.font.render(f"SCORE: {self.score}", True, WHITE)
        self.game_surface.blit(score_text, (70, 50))

        time_bonus = self.time * 50
        bonus_text = self.font.render(f"TIME BONUS: {time_bonus}", True, GOLD)
        self.game_surface.blit(bonus_text, (70, 70))


def main():
    """主函数"""
    try:
        game = EnhancedGame()
        game.run()
    except Exception as e:
        print(f"Game crashed: {e}")
        import traceback
        traceback.print_exc()
        pygame.quit()
        input("Press Enter to exit...")
        sys.exit(1)


if __name__ == "__main__":
    main()
