"""
Super Mario Bros - Level System
关卡加载和管理
"""

import pygame
import math
import random
pygame.init()

from settings import *
from tiles import *
from enemies import *
from items import *

class Level:
    """关卡类"""

    def __init__(self, world=1, stage=1):
        self.world = world
        self.stage = stage
        self.width = 0
        self.height = SCREEN_HEIGHT

        # 关卡主题（默认地上主题）
        self.theme = THEME_OVERWORLD

        # 装饰物数据
        self.clouds = []
        self.hills = []
        self.bushes = []
        self.water_bubbles = []  # 水下气泡装饰
        self.lava_particles = []  # 城堡岩浆粒子

        # 瓦片地图
        self.tiles = pygame.sprite.Group()
        self.enemies = pygame.sprite.Group()
        self.items = pygame.sprite.Group()
        self.coins = pygame.sprite.Group()
        self.fireballs = pygame.sprite.Group()

        # 特殊对象
        self.flagpole = None
        self.flag = None
        self.castle = None

        # 玩家起始位置（在地面上方，避免与地面重叠）
        self.player_start_x = 40
        self.player_start_y = 208 - 16  # 地面y=208，小马里奥高16像素

        # 加载关卡
        self.load_level(world, stage)

    def load_world_1_1(self):
        """加载 World 1-1"""
        # 关卡宽度 (瓦片数)
        self.width = 224 * TILE_SIZE

        # 地面高度 (像素)
        ground_y = 208

        # ==================== 地面 ====================
        # 地面区域 (起始x, 结束x)
        ground_sections = [
            (0, 69),      # 第一段地面
            (71, 86),     # 第二段地面
            (89, 153),    # 第三段地面
            (155, 224),   # 第四段地面
        ]

        for start, end in ground_sections:
            for x in range(start, end):
                self.tiles.add(Ground(x * TILE_SIZE, ground_y))
                self.tiles.add(Ground(x * TILE_SIZE, ground_y + TILE_SIZE))

        # ==================== 问号砖块 ====================
        question_blocks = [
            # (x, y, item_type)
            (16, ground_y - TILE_SIZE * 3, ITEM_COIN),      # 第一个问号砖
            (20, ground_y - TILE_SIZE * 3, ITEM_MUSHROOM),  # 蘑菇问号砖
            (21, ground_y - TILE_SIZE * 7, ITEM_COIN),      # 高处问号砖
            (22, ground_y - TILE_SIZE * 3, ITEM_COIN),      # 第三个问号砖
            (23, ground_y - TILE_SIZE * 3, ITEM_FIRE_FLOWER),  # 火花问号砖
            (24, ground_y - TILE_SIZE * 3, ITEM_COIN),      # 第五个问号砖
            (78, ground_y - TILE_SIZE * 3, ITEM_MUSHROOM),  # 蘑菇问号砖
            (94, ground_y - TILE_SIZE * 3, ITEM_COIN),      # 问号砖
            (106, ground_y - TILE_SIZE * 3, ITEM_COIN),     # 问号砖
            (109, ground_y - TILE_SIZE * 3, ITEM_COIN),     # 问号砖
            (109, ground_y - TILE_SIZE * 7, ITEM_MUSHROOM), # 蘑菇问号砖
            (112, ground_y - TILE_SIZE * 3, ITEM_COIN),     # 问号砖
            (129, ground_y - TILE_SIZE * 3, ITEM_COIN),     # 问号砖
            (130, ground_y - TILE_SIZE * 3, ITEM_COIN),     # 问号砖
            (170, ground_y - TILE_SIZE * 3, ITEM_COIN),     # 问号砖
        ]

        for x, y, item_type in question_blocks:
            self.tiles.add(QuestionBlock(x * TILE_SIZE, y, item_type))

        # ==================== 砖块 ====================
        brick_positions = [
            (20, ground_y - TILE_SIZE * 3),
            (22, ground_y - TILE_SIZE * 3),
            (24, ground_y - TILE_SIZE * 3),
            (77, ground_y - TILE_SIZE * 3),
            (79, ground_y - TILE_SIZE * 3),
            (80, ground_y - TILE_SIZE * 7),
            (81, ground_y - TILE_SIZE * 7),
            (82, ground_y - TILE_SIZE * 7),
            (83, ground_y - TILE_SIZE * 7),
            (84, ground_y - TILE_SIZE * 7),
            (85, ground_y - TILE_SIZE * 7),
            (86, ground_y - TILE_SIZE * 7),
            (87, ground_y - TILE_SIZE * 7),
            (91, ground_y - TILE_SIZE * 7),
            (92, ground_y - TILE_SIZE * 7),
            (93, ground_y - TILE_SIZE * 7),
            (94, ground_y - TILE_SIZE * 7),
            (100, ground_y - TILE_SIZE * 3),
            (101, ground_y - TILE_SIZE * 3),
            (118, ground_y - TILE_SIZE * 3),
            (121, ground_y - TILE_SIZE * 3),
            (122, ground_y - TILE_SIZE * 3),
            (123, ground_y - TILE_SIZE * 3),
            (128, ground_y - TILE_SIZE * 7),
            (129, ground_y - TILE_SIZE * 7),
            (130, ground_y - TILE_SIZE * 7),
            (131, ground_y - TILE_SIZE * 7),
            (168, ground_y - TILE_SIZE * 3),
            (169, ground_y - TILE_SIZE * 3),
            (171, ground_y - TILE_SIZE * 3),
        ]

        for x, y in brick_positions:
            self.tiles.add(Brick(x * TILE_SIZE, y))

        # ==================== 管道 ====================
        pipe_positions = [
            # (x, height_in_tiles)
            (28, 2),   # 小管道
            (38, 3),   # 中管道
            (46, 4),   # 大管道
            (57, 4),   # 大管道
            (163, 2),  # 小管道
            (179, 2),  # 小管道
        ]

        for pipe_x, pipe_height in pipe_positions:
            # 管道顶部
            self.tiles.add(Pipe(pipe_x * TILE_SIZE, ground_y - pipe_height * TILE_SIZE, "top_left"))
            self.tiles.add(Pipe((pipe_x + 1) * TILE_SIZE, ground_y - pipe_height * TILE_SIZE, "top_right"))

            # 管道身体
            for h in range(pipe_height - 1):
                y = ground_y - (pipe_height - 1 - h) * TILE_SIZE
                self.tiles.add(Pipe(pipe_x * TILE_SIZE, y, "body_left"))
                self.tiles.add(Pipe((pipe_x + 1) * TILE_SIZE, y, "body_right"))

        # ==================== 阶梯 ====================
        # 旗杆前的阶梯
        stair_x = 134
        for i in range(8):
            for j in range(i + 1):
                self.tiles.add(HardBlock((stair_x + i) * TILE_SIZE, ground_y - (j + 1) * TILE_SIZE))

        # 另一个阶梯
        stair_x = 148
        for i in range(8):
            for j in range(i + 1):
                self.tiles.add(HardBlock((stair_x + i) * TILE_SIZE, ground_y - (j + 1) * TILE_SIZE))

        # 下降阶梯
        stair_x = 155
        for i in range(8):
            for j in range(8 - i):
                self.tiles.add(HardBlock((stair_x + i) * TILE_SIZE, ground_y - (j + 1) * TILE_SIZE))

        # ==================== 旗杆 ====================
        flagpole_x = 198
        self.flagpole = Flagpole(flagpole_x * TILE_SIZE, ground_y - 9 * TILE_SIZE, is_top=True)
        self.tiles.add(self.flagpole)

        for i in range(8):
            self.tiles.add(Flagpole(flagpole_x * TILE_SIZE, ground_y - (8 - i) * TILE_SIZE))

        # 旗帜
        self.flag = Flag(flagpole_x * TILE_SIZE + 2, ground_y - 9 * TILE_SIZE + 16)

        # ==================== 城堡 ====================
        # TODO: 添加城堡

        # ==================== 敌人 ====================
        enemy_positions = [
            # (x, y, type)
            (22, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (40, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (51, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (52, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (80, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (82, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (97, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (98, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (107, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (114, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (115, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (124, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (125, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (128, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (129, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (174, ground_y - TILE_SIZE, ENEMY_GOOMBA),
            (175, ground_y - TILE_SIZE, ENEMY_GOOMBA),
        ]

        koopa_positions = [
            (107, ground_y - TILE_SIZE * 2),
        ]

        for x, y, enemy_type in enemy_positions:
            if enemy_type == ENEMY_GOOMBA:
                self.enemies.add(Goomba(x * TILE_SIZE, y))

        for x, y in koopa_positions:
            self.enemies.add(Koopa(x * TILE_SIZE, y))

        # ==================== 食人花 ====================
        piranha_positions = [
            (28, 2),   # 小管道
            (38, 3),   # 中管道
            (46, 4),   # 大管道
            (57, 4),   # 大管道
        ]

        for pipe_x, pipe_height in piranha_positions:
            piranha_y = ground_y - pipe_height * TILE_SIZE - 24
            self.enemies.add(PiranhaPlant(pipe_x * TILE_SIZE, piranha_y, pipe_x * TILE_SIZE))

        # ==================== 金币 ====================
        coin_positions = [
            (14, ground_y - TILE_SIZE * 5),
            (15, ground_y - TILE_SIZE * 5),
            (16, ground_y - TILE_SIZE * 5),
            (34, ground_y - TILE_SIZE * 5),
            (35, ground_y - TILE_SIZE * 5),
            (36, ground_y - TILE_SIZE * 5),
            (91, ground_y - TILE_SIZE * 5),
            (92, ground_y - TILE_SIZE * 5),
            (93, ground_y - TILE_SIZE * 5),
            (94, ground_y - TILE_SIZE * 5),
            (128, ground_y - TILE_SIZE * 5),
            (129, ground_y - TILE_SIZE * 5),
            (130, ground_y - TILE_SIZE * 5),
            (131, ground_y - TILE_SIZE * 5),
        ]

        for x, y in coin_positions:
            coin = Coin(x * TILE_SIZE, y)
            self.coins.add(coin)
            self.items.add(coin)  # 添加到items组以便检测碰撞

        # ==================== 装饰物 ====================
        # 云朵
        self.clouds = []
        cloud_positions = [
            (8, 40, 1),
            (19, 30, 1),
            (27, 40, 1),
            (36, 30, 1),
            (56, 40, 1),
            (67, 30, 1),
            (75, 40, 1),
            (84, 30, 1),
            (104, 40, 1),
            (115, 30, 1),
            (123, 40, 1),
            (132, 30, 1),
            (152, 40, 1),
            (163, 30, 1),
            (171, 40, 1),
            (180, 30, 1),
        ]

        for x, y, size in cloud_positions:
            self.clouds.append((x * TILE_SIZE, y, size))

        # 山丘
        self.hills = []
        hill_positions = [
            (0, ground_y - 24, 1),
            (16, ground_y - 16, 2),
            (48, ground_y - 24, 1),
            (64, ground_y - 16, 2),
            (96, ground_y - 24, 1),
            (112, ground_y - 16, 2),
            (144, ground_y - 24, 1),
            (160, ground_y - 16, 2),
            (192, ground_y - 24, 1),
        ]

        for x, y, size in hill_positions:
            self.hills.append((x, y, size))

        # 灌木
        self.bushes = []
        bush_positions = [
            (11, ground_y - 16, 1),
            (23, ground_y - 16, 1),
            (41, ground_y - 16, 1),
            (59, ground_y - 16, 1),
            (73, ground_y - 16, 1),
            (89, ground_y - 16, 1),
            (105, ground_y - 16, 1),
            (121, ground_y - 16, 1),
            (137, ground_y - 16, 1),
            (153, ground_y - 16, 1),
            (169, ground_y - 16, 1),
            (185, ground_y - 16, 1),
        ]

        for x, y, size in bush_positions:
            self.bushes.append((x, y, size))

    def load_level(self, world, stage):
        """加载指定关卡"""
        try:
            # 尝试从levels包加载
            from levels import get_level
            level_data = get_level(world, stage)
            self._load_from_data(level_data)
        except (ImportError, ValueError, FileNotFoundError) as e:
            print(f"无法加载 World {world}-{stage}: {e}")
            print("使用默认 World 1-1")
            self.load_world_1_1()

    def _load_from_data(self, data):
        """从关卡数据字典加载"""
        # 初始化装饰物
        self.clouds = []
        self.hills = []
        self.bushes = []
        self.water_bubbles = []
        self.lava_particles = []

        # 设置关卡主题（支持字符串和整数格式）
        if 'background' in data:
            bg = data['background']
            if isinstance(bg, int):
                self.theme = bg
            elif isinstance(bg, str):
                # 字符串主题映射到整数常量
                theme_map = {
                    'overworld': THEME_OVERWORLD,
                    'underground': THEME_UNDERGROUND,
                    'underwater': THEME_UNDERWATER,
                    'castle': THEME_CASTLE,
                    'athletic': THEME_ATHLETIC,
                }
                self.theme = theme_map.get(bg.lower(), THEME_OVERWORLD)
            else:
                self.theme = THEME_OVERWORLD
        else:
            self.theme = THEME_OVERWORLD

        # 设置关卡宽度
        if 'width' in data:
            self.width = data['width'] * TILE_SIZE
        else:
            self.width = 224 * TILE_SIZE

        # 加载瓦片
        if 'tiles' in data:
            for tile_info in data['tiles']:
                tile_type = tile_info.get('type', TILE_GROUND)
                x = tile_info.get('x', 0) * TILE_SIZE
                y = tile_info.get('y', 0) * TILE_SIZE

                if tile_type == TILE_GROUND:
                    self.tiles.add(Ground(x, y))
                elif tile_type == TILE_BRICK:
                    self.tiles.add(Brick(x, y))
                elif tile_type == TILE_QUESTION:
                    item_type = tile_info.get('item', ITEM_COIN)
                    self.tiles.add(QuestionBlock(x, y, item_type))
                elif tile_type == TILE_HARD:
                    self.tiles.add(HardBlock(x, y))
                elif tile_type in [TILE_PIPE_TL, TILE_PIPE_TR, TILE_PIPE_BL, TILE_PIPE_BR]:
                    part = tile_info.get('part', 'top_left')
                    self.tiles.add(Pipe(x, y, part))

        # 加载敌人
        if 'enemies' in data:
            for enemy_info in data['enemies']:
                enemy_type = enemy_info.get('type', ENEMY_GOOMBA)
                x = enemy_info.get('x', 0) * TILE_SIZE
                y = enemy_info.get('y', 0) * TILE_SIZE

                if enemy_type == ENEMY_GOOMBA:
                    self.enemies.add(Goomba(x, y))
                elif enemy_type == ENEMY_KOOPA:
                    self.enemies.add(Koopa(x, y))
                elif enemy_type == ENEMY_PIRANHA:
                    pipe_x = enemy_info.get('pipe_x', x)
                    self.enemies.add(PiranhaPlant(x, y, pipe_x))

        # 加载金币（支持'coins'或'items'键）
        coins_data = data.get('coins', data.get('items', []))
        for coin_info in coins_data:
            x = coin_info.get('x', 0) * TILE_SIZE
            y = coin_info.get('y', 0) * TILE_SIZE
            coin = Coin(x, y)
            self.coins.add(coin)
            self.items.add(coin)

        # 设置玩家起始位置
        if 'start_pos' in data:
            self.player_start_x = data['start_pos'][0] * TILE_SIZE
            self.player_start_y = data['start_pos'][1] * TILE_SIZE

        # 设置旗杆位置
        if 'flagpole_pos' in data:
            fp_x = data['flagpole_pos'][0] * TILE_SIZE
            fp_y = data['flagpole_pos'][1] * TILE_SIZE
            self.flagpole = Flagpole(fp_x, fp_y, is_top=True)
            self.tiles.add(self.flagpole)
            for i in range(1, 10):
                self.tiles.add(Flagpole(fp_x, fp_y + i * TILE_SIZE))
            self.flag = Flag(fp_x + 8, fp_y + 8)

    def draw(self, screen, camera_x):
        """绘制关卡"""
        # 绘制背景装饰
        self.draw_decorations(screen, camera_x)

        # 绘制瓦片
        for tile in self.tiles:
            tile.draw(screen, camera_x)

        # 绘制金币
        for coin in self.coins:
            coin.draw(screen, camera_x)

        # 绘制道具
        for item in self.items:
            item.draw(screen, camera_x)

        # 绘制敌人
        for enemy in self.enemies:
            enemy.draw(screen, camera_x)

        # 绘制火球
        for fireball in self.fireballs:
            fireball.draw(screen, camera_x)

        # 绘制旗帜
        if self.flag:
            self.flag.draw(screen, camera_x)

    def draw_decorations(self, screen, camera_x):
        """根据主题绘制背景装饰"""
        if self.theme == THEME_OVERWORLD:
            self._draw_overworld(screen, camera_x)
        elif self.theme == THEME_UNDERGROUND:
            self._draw_underground(screen, camera_x)
        elif self.theme == THEME_UNDERWATER:
            self._draw_underwater(screen, camera_x)
        elif self.theme == THEME_CASTLE:
            self._draw_castle(screen, camera_x)
        elif self.theme == THEME_ATHLETIC:
            self._draw_athletic(screen, camera_x)
        else:
            self._draw_overworld(screen, camera_x)

    def _draw_overworld(self, screen, camera_x):
        """绘制地上主题：蓝天、白云、山丘、灌木"""
        sprite_sheet = SpriteSheet()

        # 绘制山丘
        for x, y, size in self.hills:
            draw_x = x - camera_x * 0.3
            if -100 < draw_x < SCREEN_WIDTH + 100:
                hill = sprite_sheet.get_hill(size)
                screen.blit(hill, (draw_x, y))

        # 绘制云朵
        for x, y, size in self.clouds:
            draw_x = x - camera_x * 0.2
            if -50 < draw_x < SCREEN_WIDTH + 50:
                cloud = sprite_sheet.get_cloud(size)
                screen.blit(cloud, (draw_x, y))

        # 绘制灌木
        for x, y, size in self.bushes:
            draw_x = x - camera_x * 0.5
            if -50 < draw_x < SCREEN_WIDTH + 50:
                bush = sprite_sheet.get_bush(size)
                screen.blit(bush, (draw_x, y))

    def _draw_underground(self, screen, camera_x):
        """绘制地下主题：黑色背景、灰暗色调"""
        screen.fill(UNDERGROUND_BG)

        # 绘制灰暗的砖块纹理线条
        for y in range(0, SCREEN_HEIGHT, TILE_SIZE * 2):
            pygame.draw.line(screen, (40, 40, 40), (0, y), (SCREEN_WIDTH, y))
        for x_offset in range(0, SCREEN_WIDTH, TILE_SIZE * 2):
            pygame.draw.line(screen, (40, 40, 40), (x_offset, 0), (x_offset, SCREEN_HEIGHT))

    def _draw_underwater(self, screen, camera_x):
        """绘制水下主题：深蓝背景、水草、气泡"""
        screen.fill(UNDERWATER_BG)

        # 绘制水草（从底部生长）
        ground_y = 208
        seaweed_positions = []
        # 根据关卡宽度生成水草位置
        num_seaweeds = max(10, self.width // (TILE_SIZE * 12))
        for i in range(num_seaweeds):
            sx = i * TILE_SIZE * 12 + random.Random(i * 37).randint(0, TILE_SIZE * 4)
            seaweed_positions.append(sx)

        for sx in seaweed_positions:
            draw_x = sx - camera_x * 0.6
            if -20 < draw_x < SCREEN_WIDTH + 20:
                # 绘制摇曳的水草（3-5段）
                segments = 3 + random.Random(sx).randint(0, 2)
                base_y = ground_y + TILE_SIZE * 2
                sway = math.sin(pygame.time.get_ticks() * 0.002 + sx * 0.1) * 4
                for seg in range(segments):
                    seg_y = base_y - seg * 10
                    seg_x = draw_x + sway * (seg + 1) * 0.3
                    seg_width = max(2, 6 - seg)
                    green_shade = (0, 100 + seg * 15, 0)
                    pygame.draw.line(screen, green_shade,
                                     (int(seg_x), int(seg_y)),
                                     (int(seg_x + sway * 0.5), int(seg_y - 10)),
                                     seg_width)

        # 绘制装饰性气泡（背景中漂浮的气泡）
        for bx, by, bvel, blife in self.water_bubbles:
            draw_bx = int(bx - camera_x * 0.4)
            draw_by = int(by)
            pygame.draw.circle(screen, (150, 200, 255), (draw_bx, draw_by), 2, 1)

    def _draw_castle(self, screen, camera_x):
        """绘制城堡主题：黑色背景、岩浆、火焰"""
        screen.fill(CASTLE_BG)

        # 绘制岩浆效果（底部）
        lava_y = SCREEN_HEIGHT - 24
        for x in range(0, SCREEN_WIDTH, 8):
            # 岩浆波浪
            wave = math.sin((x + pygame.time.get_ticks() * 0.005) * 0.15) * 4
            lava_h = 20 + wave
            # 渐变岩浆颜色
            for dy in range(int(lava_h)):
                t = dy / lava_h
                r = 255
                g = int(100 * (1 - t))
                b = 0
                pygame.draw.line(screen, (r, g, b),
                                 (x, lava_y + dy), (x + 8, lava_y + dy))

        # 绘制火焰粒子
        for fx, fy, flife in self.lava_particles:
            draw_fx = int(fx - camera_x * 0.3)
            draw_fy = int(fy)
            alpha_ratio = flife / 30.0
            r = 255
            g = int(165 * alpha_ratio)
            b = 0
            size = max(1, int(3 * alpha_ratio))
            pygame.draw.circle(screen, (r, g, b), (draw_fx, draw_fy), size)

        # 绘制石柱装饰
        for x in range(0, self.width, TILE_SIZE * 16):
            draw_x = x - camera_x * 0.5
            if -30 < draw_x < SCREEN_WIDTH + 30:
                # 石柱
                pillar_color = (60, 60, 60)
                pillar_dark = (40, 40, 40)
                pygame.draw.rect(screen, pillar_color,
                                 (draw_x, 0, 16, SCREEN_HEIGHT - 24))
                pygame.draw.rect(screen, pillar_dark,
                                 (draw_x + 2, 0, 12, SCREEN_HEIGHT - 24))
                # 柱顶装饰
                pygame.draw.rect(screen, (80, 80, 80),
                                 (draw_x - 4, 0, 24, 8))

    def _draw_athletic(self, screen, camera_x):
        """绘制高空主题：蓝天、平台、云朵"""
        # 使用较浅的蓝天背景
        screen.fill(ATHLETIC_BG)

        sprite_sheet = SpriteSheet()

        # 绘制更多的云朵（高空云海）
        for x, y, size in self.clouds:
            draw_x = x - camera_x * 0.15  # 更慢的视差
            if -80 < draw_x < SCREEN_WIDTH + 80:
                cloud = sprite_sheet.get_cloud(size)
                screen.blit(cloud, (draw_x, y))

        # 额外添加底层云海
        for i in range(8):
            cx = i * TILE_SIZE * 20 + random.Random(i * 53).randint(0, TILE_SIZE * 10)
            draw_x = cx - camera_x * 0.08  # 极慢视差
            if -100 < draw_x < SCREEN_WIDTH + 100:
                cloud_y = SCREEN_HEIGHT - 30 + random.Random(i * 71).randint(-10, 10)
                cloud = sprite_sheet.get_cloud(1)
                screen.blit(cloud, (draw_x, cloud_y))

    def spawn_item(self, x, y, item_type):
        """从问号砖块生成道具"""
        if item_type == ITEM_MUSHROOM:
            item = Mushroom(x, y)
        elif item_type == ITEM_FIRE_FLOWER:
            item = FireFlower(x, y)
        elif item_type == ITEM_STAR:
            item = Star(x, y)
        elif item_type == ITEM_1UP:
            item = OneUpMushroom(x, y)
        elif item_type == ITEM_COIN:
            item = CoinItem(x, y)
        else:
            # 默认生成金币
            item = CoinItem(x, y)

        # 设置弹出动画
        item.emerging = True
        item.emerge_timer = 0
        item.y = y
        item.rect.y = y

        self.items.add(item)

    def update(self, camera_x, player=None):
        """更新关卡中的所有对象"""
        # 更新瓦片
        for tile in self.tiles:
            tile.update()

        # 更新敌人（传入玩家引用用于食人花位置检测）
        for enemy in self.enemies:
            enemy.update(self.tiles, camera_x, player)

        # 更新道具
        for item in self.items:
            item.update(self.tiles)

        # 更新金币
        for coin in self.coins:
            coin.update()

        # 更新火球
        for fireball in self.fireballs:
            fireball.update(self.tiles, self.enemies)

        # 更新旗帜
        if self.flag:
            self.flag.update()

        # 更新主题装饰物粒子
        self._update_theme_particles()

    def _update_theme_particles(self):
        """更新主题装饰粒子（水下气泡、城堡火焰）"""
        if self.theme == THEME_UNDERWATER:
            # 生成水下背景气泡
            if random.random() < 0.15:
                bx = random.randint(0, self.width)
                by = SCREEN_HEIGHT - 20
                bvel = -random.uniform(0.3, 0.8)
                self.water_bubbles.append([bx, by, bvel, 60])

            # 更新气泡位置
            new_bubbles = []
            for bx, by, bvel, blife in self.water_bubbles:
                by += bvel
                bx += random.uniform(-0.2, 0.2)
                blife -= 1
                if blife > 0 and by > -10:
                    new_bubbles.append([bx, by, bvel, blife])
            self.water_bubbles = new_bubbles

        elif self.theme == THEME_CASTLE:
            # 生成岩浆火焰粒子
            if random.random() < 0.3:
                fx = random.randint(0, SCREEN_WIDTH)
                fy = SCREEN_HEIGHT - 24 - random.randint(0, 10)
                self.lava_particles.append([fx, fy, 30])

            # 更新火焰粒子
            new_particles = []
            for fx, fy, flife in self.lava_particles:
                fy -= random.uniform(0.5, 1.5)
                fx += random.uniform(-0.5, 0.5)
                flife -= 1
                if flife > 0:
                    new_particles.append([fx, fy, flife])
            self.lava_particles = new_particles

    def check_flagpole(self, player):
        """检查是否碰到旗杆"""
        if self.flagpole and not player.level_complete:
            if player.rect.colliderect(self.flagpole.rect):
                player.start_flag_slide(self.flagpole.rect.x)
                if self.flag:
                    self.flag.start_slide(self.flagpole.rect.y + 128)
                return True
        return False
