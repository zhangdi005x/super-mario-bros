"""
Super Mario Bros - Main Game
完全还原经典超级马里奥兄弟
"""

import pygame
import sys
from settings import *
from player import Mario
from level import Level
from tiles import Coin
from sound import SoundManager
from effects import EffectsManager

class Game:
    """游戏主类"""

    def __init__(self):
        pygame.init()
        pygame.mixer.init()

        # 全屏状态
        self.fullscreen = False

        # 创建窗口
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.RESIZABLE)
        pygame.display.set_caption("Super Mario Bros - 超级马里奥兄弟")

        # 创建缩放表面
        self.game_surface = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))

        # 时钟
        self.clock = pygame.time.Clock()

        # 游戏状态
        self.state = STATE_PLAYING

        # 摄像机
        self.camera_x = 0

        # 当前关卡
        self.current_world = 1
        self.current_stage = 1

        # 关卡
        self.level = Level(self.current_world, self.current_stage)

        # 玩家
        self.player = Mario(self.level.player_start_x, self.level.player_start_y)
        self.player.theme = self.level.theme

        # 分数
        self.score = 0
        self.coins = 0
        self.lives = 3
        self.time = LEVEL_TIME
        self.time_timer = 0

        # 字体
        self.font = pygame.font.Font(None, 16)
        self.font_large = pygame.font.Font(None, 32)
        self.font_title = pygame.font.Font(None, 48)

        # 音效系统
        self.sound_manager = SoundManager()

        # 标题画面动画
        self.title_timer = 0
        self.title_mario_x = 20
        self.title_mario_frame = 0
        self.title_coin_frame = 0
        self.title_cloud_x = [50, 150, 220]

        # 暂停状态
        self.paused = False

        # 选关界面
        self.world_select_open = False
        self.world_select_cursor = 0
        self.worlds_completed = set()  # 已通关的关卡

        # 关卡过渡动画
        self.transition_timer = 0
        self.transition_phase = 'none'  # 'fadeout', 'show_level', 'fadein'
        self.transition_world = 1
        self.transition_stage = 1

        # 视觉效果系统
        self.effects = EffectsManager()
        self.prev_tile_count = len(self.level.tiles)

    def toggle_fullscreen(self):
        """切换全屏模式"""
        self.fullscreen = not self.fullscreen
        if self.fullscreen:
            self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        else:
            self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT), pygame.RESIZABLE)

    def run(self):
        """运行游戏"""
        running = True

        while running:
            # 处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        if self.fullscreen:
                            self.toggle_fullscreen()
                        else:
                            running = False
                    elif event.key == pygame.K_F11:
                        self.toggle_fullscreen()
                    elif event.key == pygame.K_RETURN:
                        if self.state == STATE_GAMEOVER:
                            self.restart_game()
                        elif self.state == STATE_TITLE:
                            self.state = STATE_PLAYING
                            self.sound_manager.play_music('overworld')
                    elif event.key == pygame.K_m:
                        self.sound_manager.toggle_music()
                    elif event.key == pygame.K_F5:
                        # F5重新开始
                        self.restart_game()
                    elif event.key == pygame.K_p:
                        # P键暂停
                        if self.state == STATE_PLAYING:
                            self.state = STATE_PAUSED
                        elif self.state == STATE_PAUSED:
                            self.state = STATE_PLAYING
                    elif event.key == pygame.K_w:
                        # W键打开选关界面
                        if self.state == STATE_PLAYING or self.state == STATE_TITLE:
                            self.state = STATE_WORLD_SELECT
                            self.world_select_open = True
                        elif self.state == STATE_WORLD_SELECT:
                            self.state = STATE_PLAYING
                            self.world_select_open = False
                    # 选关界面导航
                    elif self.state == STATE_WORLD_SELECT:
                        if event.key == pygame.K_LEFT:
                            self.world_select_cursor = max(0, self.world_select_cursor - 1)
                        elif event.key == pygame.K_RIGHT:
                            self.world_select_cursor = min(31, self.world_select_cursor + 1)
                        elif event.key == pygame.K_UP:
                            self.world_select_cursor = max(0, self.world_select_cursor - 4)
                        elif event.key == pygame.K_DOWN:
                            self.world_select_cursor = min(31, self.world_select_cursor + 4)
                        elif event.key == pygame.K_RETURN:
                            # 进入选中的关卡
                            world = self.world_select_cursor // 4 + 1
                            stage = self.world_select_cursor % 4 + 1
                            self.load_level(world, stage)
                            self.world_select_open = False
                        elif event.key == pygame.K_ESCAPE or event.key == pygame.K_w:
                            self.state = STATE_PLAYING
                            self.world_select_open = False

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

        pygame.quit()
        sys.exit()

    def update(self):
        """更新游戏状态"""
        if self.state == STATE_TITLE:
            self.title_timer += 1
            # 更新标题动画
            self.title_mario_x += 0.5
            if self.title_mario_x > SCREEN_WIDTH:
                self.title_mario_x = -16
            self.title_mario_frame = (self.title_mario_frame + 1) % 12
            self.title_coin_frame = (self.title_coin_frame + 1) % 24
            # 云朵移动
            for i in range(len(self.title_cloud_x)):
                self.title_cloud_x[i] -= 0.3
                if self.title_cloud_x[i] < -30:
                    self.title_cloud_x[i] = SCREEN_WIDTH + 20
            return

        if self.state == STATE_GAMEOVER:
            return

        if self.state == STATE_WORLD_SELECT:
            return

        if self.state == STATE_PAUSED:
            return

        if self.state == STATE_DEAD:
            self.update_dead()
            return

        if self.state == STATE_LEVEL_COMPLETE:
            self.update_level_complete()
            return

        if self.state == STATE_TRANSITION:
            self.update_transition()
            return

        # 记录之前的状态
        prev_jumping = self.player.jumping
        prev_coins = self.coins
        prev_tile_count = len(self.level.tiles)
        prev_transforming = self.player.transforming

        # 更新玩家
        self.player.update(self.level.tiles, self.level.enemies, self.level.items)

        # 播放跳跃音效
        if self.player.jumping and not prev_jumping:
            self.sound_manager.play_jump()

        # 检测砖块碎裂 - 生成碎片粒子
        current_tile_count = len(self.level.tiles)
        if current_tile_count < prev_tile_count:
            # 有砖块被破坏，在玩家位置上方生成碎片效果
            bx = self.player.rect.centerx
            by = self.player.rect.top - 8
            self.effects.spawn_brick_debris(bx - 8, by)

        # 变身特效
        if self.player.transforming and not prev_transforming:
            self.effects.spawn_transform_flash(self.player)

        # 检查金币收集 - 生成飘字和飞行动画
        for item in list(self.level.items):
            if hasattr(item, 'collected') and item.collected:
                if isinstance(item, Coin) or (hasattr(item, 'item_type') and item.item_type == ITEM_COIN):
                    if self.coins == prev_coins:  # 防止重复计数
                        self.coins += 1
                        self.score += SCORE_COIN
                        self.sound_manager.play_coin()
                        # 生成金币飞向分数栏特效
                        self.effects.spawn_coin_fly(item.rect.x, item.rect.y)
                        # 生成+200分数飘字
                        self.effects.spawn_score_popup(
                            item.rect.x, item.rect.y - 8, SCORE_COIN
                        )

        # 问号方块星光粒子
        for tile in self.level.tiles:
            if tile.tile_type == TILE_QUESTION and not tile.used:
                if hasattr(tile, 'glow_timer') and tile.glow_timer % 8 == 0:
                    self.effects.spawn_question_sparkle(tile.rect.x, tile.rect.y)

        # 更新关卡（传入玩家引用用于食人花位置检测）
        self.level.update(self.camera_x, self.player)

        # 更新视觉效果
        self.effects.update()

        # 更新摄像机
        self.update_camera()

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

        # 更新时间
        self.time_timer += 1
        if self.time_timer >= 60:  # 每秒
            self.time_timer = 0
            self.time -= 1
            if self.time <= 100 and self.time % 10 == 0:
                self.sound_manager.play_sound('time_warning')
            if self.time <= 0:
                self.player.die()

    def update_camera(self):
        """更新摄像机"""
        # 摄像机跟随玩家
        target_x = self.player.rect.centerx - SCREEN_WIDTH // 3

        # 平滑跟随
        self.camera_x += (target_x - self.camera_x) * 0.1

        # 限制摄像机范围
        if self.camera_x < 0:
            self.camera_x = 0
        if self.camera_x > self.level.width - SCREEN_WIDTH:
            self.camera_x = self.level.width - SCREEN_WIDTH

        # 防止玩家回到已通过的区域
        if self.player.rect.x < self.camera_x:
            self.player.rect.x = self.camera_x
            self.player.x = self.camera_x

    def update_dead(self):
        """更新死亡状态"""
        self.death_timer += 1
        self.player.update(None, None, None)

        if self.death_timer >= 120:  # 2秒后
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

        # 通关后加分
        if self.level_complete_timer == 1:
            # 时间加分
            time_bonus = self.time * 50
            self.score += time_bonus

        if self.level_complete_timer >= 180:  # 3秒后
            self.next_level()

    def next_level(self):
        """进入下一关"""
        # 记录已通关的关卡
        self.worlds_completed.add((self.current_world, self.current_stage))

        self.current_stage += 1
        if self.current_stage > 4:
            self.current_stage = 1
            self.current_world += 1
            if self.current_world > 8:
                # 通关！回到1-1
                self.current_world = 1
                self.current_stage = 1

        # 使用过渡动画
        self.start_transition(self.current_world, self.current_stage)

    def load_level(self, world, stage):
        """加载指定关卡"""
        self.state = STATE_PLAYING
        self.camera_x = 0
        self.current_world = world
        self.current_stage = stage
        self.level = Level(world, stage)
        self.player = Mario(self.level.player_start_x, self.level.player_start_y)
        self.player.theme = self.level.theme
        self.time = LEVEL_TIME
        self.prev_tile_count = len(self.level.tiles)
        self.effects = EffectsManager()  # 重置特效
        self.sound_manager.play_music('overworld')

    def draw(self):
        """绘制游戏"""
        if self.state == STATE_TITLE:
            self.draw_title()
            return

        if self.state == STATE_WORLD_SELECT:
            self.draw_world_select()
            return

        if self.state == STATE_TRANSITION:
            self.draw_transition()
            return

        # 绘制背景（根据关卡主题选择背景色）
        self.game_surface.fill(self._get_theme_bg_color())

        # 绘制关卡
        self.level.draw(self.game_surface, self.camera_x)

        # 绘制玩家
        self.player.draw(self.game_surface, self.camera_x)

        # 绘制视觉效果（粒子、飘字等）
        self.effects.draw(self.game_surface, self.camera_x)

        # 绘制UI
        self.draw_ui()

        # 绘制死亡画面
        if self.state == STATE_DEAD:
            self.draw_death()

        # 绘制游戏结束画面
        if self.state == STATE_GAMEOVER:
            self.draw_gameover()

        # 绘制通关画面
        if self.state == STATE_LEVEL_COMPLETE:
            self.draw_level_complete()

        # 绘制暂停画面
        if self.state == STATE_PAUSED:
            self.draw_pause()

        # 缩放到窗口大小
        if self.fullscreen:
            # 全屏模式 - 保持比例缩放
            screen_w, screen_h = self.screen.get_size()
            scale_x = screen_w / SCREEN_WIDTH
            scale_y = screen_h / SCREEN_HEIGHT
            scale = min(scale_x, scale_y)
            new_w = int(SCREEN_WIDTH * scale)
            new_h = int(SCREEN_HEIGHT * scale)
            scaled = pygame.transform.scale(self.game_surface, (new_w, new_h))
            # 居中显示
            x = (screen_w - new_w) // 2
            y = (screen_h - new_h) // 2
            self.screen.fill(BLACK)
            self.screen.blit(scaled, (x, y))
        else:
            scaled = pygame.transform.scale(self.game_surface, (WINDOW_WIDTH, WINDOW_HEIGHT))
            self.screen.blit(scaled, (0, 0))

        pygame.display.flip()

    def draw_title(self):
        """绘制标题画面 - 增强版"""
        self.game_surface.fill(SKY_BLUE)

        # 绘制地面
        pygame.draw.rect(self.game_surface, GROUND_COLOR, (0, 200, SCREEN_WIDTH, 40))
        pygame.draw.rect(self.game_surface, BROWN, (0, 200, SCREEN_WIDTH, 2))

        # 绘制云朵
        for x in self.title_cloud_x:
            self.draw_cloud(x, 30)
            self.draw_cloud(x + 80, 50)

        # 绘制砖块平台
        for x in range(40, 200, 16):
            pygame.draw.rect(self.game_surface, BRICK_COLOR, (x, 184, 16, 16))
            pygame.draw.rect(self.game_surface, BRICK_DARK, (x, 184, 16, 16), 1)

        # 绘制问号方块
        question_x = 100 + int(self.title_timer * 0.05) % 2
        pygame.draw.rect(self.game_surface, QUESTION_COLOR, (question_x, 168, 16, 16))
        pygame.draw.rect(self.game_surface, GOLD, (question_x, 168, 16, 16), 1)
        q_text = self.font.render("?", True, WHITE)
        self.game_surface.blit(q_text, (question_x + 4, 169))

        # 绘制金币旋转动画
        coin_frames = [4, 8, 12, 8]  # 模拟旋转
        coin_width = coin_frames[self.title_coin_frame % 4]
        pygame.draw.ellipse(self.game_surface, GOLD, (90, 150, coin_width, 14))
        pygame.draw.ellipse(self.game_surface, ORANGE, (90, 150, coin_width, 14), 1)

        # 绘制管道
        pygame.draw.rect(self.game_surface, PIPE_GREEN, (180, 184, 32, 16))
        pygame.draw.rect(self.game_surface, PIPE_DARK_GREEN, (180, 184, 32, 16), 2)
        pygame.draw.rect(self.game_surface, PIPE_GREEN, (184, 174, 24, 10))

        # 绘制行走的马里奥
        mario_y = 188
        if self.title_mario_frame < 6:
            self.draw_mario_sprite(self.title_mario_x, mario_y, 'walk1')
        else:
            self.draw_mario_sprite(self.title_mario_x, mario_y, 'walk2')

        # 绘制标题文字（带阴影）
        # 阴影
        title_shadow = self.font_title.render("SUPER MARIO", True, DARK_BROWN)
        self.game_surface.blit(title_shadow, (42, 42))
        # 正文
        title_text = self.font_title.render("SUPER MARIO", True, RED)
        self.game_surface.blit(title_text, (40, 40))

        # BROS标题
        title_bros = self.font_large.render("BROS.", True, ORANGE)
        self.game_surface.blit(title_bros, (140, 65))

        # TM标记
        tm_text = self.font.render("TM", True, WHITE)
        self.game_surface.blit(tm_text, (200, 45))

        # 副标题
        subtitle = self.font_large.render("超级马里奥兄弟", True, WHITE)
        self.game_surface.blit(subtitle, (50, 90))

        # 闪烁的 PRESS ENTER 提示
        if self.title_timer % 60 < 40:
            prompt = self.font_large.render("PRESS ENTER", True, WHITE)
            self.game_surface.blit(prompt, (65, 130))

        # 按W选关提示
        if self.title_timer % 80 < 60:
            select_text = self.font.render("PRESS W TO SELECT WORLD", True, GOLD)
            self.game_surface.blit(select_text, (45, 155))

        # 版权信息
        copyright_text = self.font.render("©1985 NINTENDO", True, WHITE)
        self.game_surface.blit(copyright_text, (75, 220))

        # 版本信息
        version_text = self.font.render("v1.0 PYTHON EDITION", True, WHITE)
        self.game_surface.blit(version_text, (55, 230))

    def draw_cloud(self, x, y):
        """绘制云朵"""
        # 云朵由多个圆形组成
        pygame.draw.circle(self.game_surface, WHITE, (int(x), y), 8)
        pygame.draw.circle(self.game_surface, WHITE, (int(x) + 8, y - 4), 10)
        pygame.draw.circle(self.game_surface, WHITE, (int(x) + 16, y), 8)
        pygame.draw.circle(self.game_surface, WHITE, (int(x) + 8, y + 2), 6)

    def draw_mario_sprite(self, x, y, frame='idle'):
        """绘制马里奥精灵（简化版）"""
        x = int(x)
        # 帽子
        pygame.draw.rect(self.game_surface, MARIO_RED, (x + 2, y, 12, 4))
        # 脸
        pygame.draw.rect(self.game_surface, MARIO_SKIN, (x + 2, y + 4, 10, 6))
        # 胡子
        pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 8, y + 6, 6, 2))
        # 身体
        pygame.draw.rect(self.game_surface, MARIO_RED, (x + 1, y + 10, 14, 8))
        # 裤子
        pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 1, y + 14, 14, 4))

        if frame == 'walk1':
            # 走路姿势1
            pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 1, y + 18, 5, 6))
            pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 10, y + 18, 5, 4))
        elif frame == 'walk2':
            # 走路姿势2
            pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 3, y + 18, 5, 4))
            pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 8, y + 18, 5, 6))
        else:
            # 站立
            pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 2, y + 18, 5, 6))
            pygame.draw.rect(self.game_surface, MARIO_BROWN, (x + 9, y + 18, 5, 6))

    def draw_ui(self):
        """绘制UI"""
        # MARIO标签和分数
        mario_label = self.font.render("MARIO", True, WHITE)
        self.game_surface.blit(mario_label, (16, 8))

        score_text = self.font.render(f"{self.score:06d}", True, WHITE)
        self.game_surface.blit(score_text, (16, 16))

        # 金币（支持收集时闪烁）
        coin_color = self.effects.coin_flash.get_color() or WHITE
        coin_text = self.font.render(f"×{self.coins:02d}", True, coin_color)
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
        # 淡入黑色
        alpha = min(255, self.death_timer * 4)
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, alpha))
        self.game_surface.blit(overlay, (0, 0))

    def draw_gameover(self):
        """绘制游戏结束画面"""
        self.game_surface.fill(BLACK)

        # GAME OVER
        gameover_text = self.font_large.render("GAME OVER", True, WHITE)
        self.game_surface.blit(gameover_text, (60, 100))

        # 提示
        prompt_text = self.font.render("PRESS ENTER TO CONTINUE", True, WHITE)
        self.game_surface.blit(prompt_text, (40, 150))

    def draw_level_complete(self):
        """绘制通关画面"""
        # 通关提示
        complete_text = self.font.render("LEVEL COMPLETE!", True, WHITE)
        self.game_surface.blit(complete_text, (70, 30))

        # 分数
        score_text = self.font.render(f"SCORE: {self.score}", True, WHITE)
        self.game_surface.blit(score_text, (70, 50))

        # 时间加分
        time_bonus = self.time * 50
        bonus_text = self.font.render(f"TIME BONUS: {time_bonus}", True, WHITE)
        self.game_surface.blit(bonus_text, (70, 70))

    def restart_level(self):
        """重新开始关卡"""
        self.load_level(self.current_world, self.current_stage)

    def restart_game(self):
        """重新开始游戏"""
        self.state = STATE_PLAYING
        self.score = 0
        self.coins = 0
        self.lives = 3
        self.current_world = 1
        self.current_stage = 1
        self.restart_level()

    def draw_world_select(self):
        """绘制选关界面"""
        self.game_surface.fill(BLACK)

        # 标题
        title = self.font_large.render("SELECT WORLD", True, WHITE)
        self.game_surface.blit(title, (55, 15))

        # 绘制8x4网格
        grid_start_x = 30
        grid_start_y = 50
        cell_width = 48
        cell_height = 30

        for world in range(8):
            for stage in range(4):
                x = grid_start_x + stage * cell_width
                y = grid_start_y + world * cell_height
                index = world * 4 + stage

                # 选中的单元格高亮
                if index == self.world_select_cursor:
                    pygame.draw.rect(self.game_surface, GOLD, (x - 2, y - 2, cell_width, cell_height), 2)

                # 绘制单元格背景
                pygame.draw.rect(self.game_surface, (50, 50, 50), (x, y, cell_width - 4, cell_height - 4))
                pygame.draw.rect(self.game_surface, WHITE, (x, y, cell_width - 4, cell_height - 4), 1)

                # 关卡文本
                level_text = self.font.render(f"{world + 1}-{stage + 1}", True, WHITE)
                self.game_surface.blit(level_text, (x + 10, y + 6))

                # 已通关标记
                if (world + 1, stage + 1) in self.worlds_completed:
                    check_text = self.font.render("✓", True, GREEN)
                    self.game_surface.blit(check_text, (x + 34, y + 6))

        # 绘制光标（马里奥帽子）
        cursor_x = grid_start_x + (self.world_select_cursor % 4) * cell_width - 10
        cursor_y = grid_start_y + (self.world_select_cursor // 4) * cell_height + 5
        pygame.draw.rect(self.game_surface, MARIO_RED, (cursor_x, cursor_y, 8, 6))
        pygame.draw.rect(self.game_surface, MARIO_SKIN, (cursor_x, cursor_y + 6, 8, 4))

        # 操作提示
        help_text = self.font.render("ARROWS:MOVE  ENTER:SELECT  ESC:BACK", True, WHITE)
        self.game_surface.blit(help_text, (20, 210))

        # 当前选中关卡预览
        preview_world = self.world_select_cursor // 4 + 1
        preview_stage = self.world_select_cursor % 4 + 1
        preview_text = self.font_large.render(f"WORLD {preview_world}-{preview_stage}", True, GOLD)
        self.game_surface.blit(preview_text, (70, 225))

    def draw_pause(self):
        """绘制暂停画面"""
        # 半透明黑色遮罩
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        overlay.fill((0, 0, 0, 150))
        self.game_surface.blit(overlay, (0, 0))

        # PAUSED大字
        pause_text = self.font_title.render("PAUSED", True, WHITE)
        text_x = (SCREEN_WIDTH - pause_text.get_width()) // 2
        self.game_surface.blit(pause_text, (text_x, 70))

        # 分隔线
        pygame.draw.line(self.game_surface, WHITE, (60, 100), (196, 100), 2)

        # 当前分数
        score_label = self.font_large.render("SCORE", True, GOLD)
        self.game_surface.blit(score_label, (75, 110))
        score_value = self.font_large.render(f"{self.score:06d}", True, WHITE)
        self.game_surface.blit(score_value, (75, 135))

        # 生命数
        lives_label = self.font_large.render("LIVES", True, GOLD)
        self.game_surface.blit(lives_label, (75, 155))
        lives_value = self.font_large.render(f"× {self.lives}", True, WHITE)
        self.game_surface.blit(lives_value, (75, 180))

        # 继续提示
        if self.title_timer % 60 < 40:
            resume_text = self.font.render("PRESS P TO RESUME", True, WHITE)
            self.game_surface.blit(resume_text, (65, 210))

    def start_transition(self, world, stage):
        """开始关卡过渡动画"""
        self.transition_world = world
        self.transition_stage = stage
        self.transition_timer = 0
        self.transition_phase = 'fadeout'
        self.state = STATE_TRANSITION

    def update_transition(self):
        """更新过渡动画"""
        self.transition_timer += 1

        if self.transition_phase == 'fadeout':
            # 淡出60帧
            if self.transition_timer >= 60:
                self.transition_phase = 'show_level'
                self.transition_timer = 0

        elif self.transition_phase == 'show_level':
            # 显示关卡名60帧
            if self.transition_timer >= 60:
                self.transition_phase = 'fadein'
                self.transition_timer = 0
                # 实际加载关卡
                self.load_level(self.transition_world, self.transition_stage)
                self.state = STATE_TRANSITION  # load_level会改变状态，需要恢复

        elif self.transition_phase == 'fadein':
            # 淡入60帧
            if self.transition_timer >= 60:
                self.transition_phase = 'none'
                self.state = STATE_PLAYING

    def _get_theme_bg_color(self):
        """获取当前主题的背景色"""
        theme_bg = {
            THEME_OVERWORLD: SKY_BLUE,
            THEME_UNDERGROUND: UNDERGROUND_BG,
            THEME_UNDERWATER: UNDERWATER_BG,
            THEME_CASTLE: CASTLE_BG,
            THEME_ATHLETIC: ATHLETIC_BG,
        }
        return theme_bg.get(self.level.theme, SKY_BLUE)

    def draw_transition(self):
        """绘制过渡动画"""
        bg_color = self._get_theme_bg_color()

        if self.transition_phase == 'fadeout':
            # 淡出：从当前画面变黑
            alpha = min(255, self.transition_timer * 4)
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, alpha))
            # 绘制游戏画面作为底层
            self.game_surface.fill(bg_color)
            self.game_surface.blit(overlay, (0, 0))

        elif self.transition_phase == 'show_level':
            # 显示关卡名
            self.game_surface.fill(BLACK)
            world_text = self.font_title.render(f"WORLD {self.transition_world}-{self.transition_stage}", True, WHITE)
            text_x = (SCREEN_WIDTH - world_text.get_width()) // 2
            self.game_surface.blit(world_text, (text_x, 90))

            # 生命显示
            lives_text = self.font_large.render(f"× {self.lives}", True, WHITE)
            self.game_surface.blit(lives_text, (110, 130))

            # 马里奥小图标
            pygame.draw.rect(self.game_surface, MARIO_RED, (90, 125, 12, 8))
            pygame.draw.rect(self.game_surface, MARIO_SKIN, (90, 133, 12, 8))

        elif self.transition_phase == 'fadein':
            # 淡入：从黑变到游戏画面
            alpha = max(0, 255 - self.transition_timer * 4)
            overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
            overlay.fill((0, 0, 0, alpha))
            # 绘制游戏画面
            self.game_surface.fill(bg_color)
            self.level.draw(self.game_surface, self.camera_x)
            self.game_surface.blit(overlay, (0, 0))


def main():
    """主函数"""
    try:
        game = Game()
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
