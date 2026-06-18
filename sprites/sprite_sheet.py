"""
Super Mario Bros - Sprite Sheet Generator
用代码绘制所有像素精灵
"""

import pygame

class SpriteSheet:
    """生成所有游戏精灵"""

    def __init__(self):
        self.cache = {}

    def get_mario_small(self, frame=0, direction=1):
        """小马里奥精灵 (16x16)"""
        key = f"mario_small_{frame}_{direction}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 帽子 (红色)
        pygame.draw.rect(surf, (255, 0, 0), (3, 1, 10, 4))
        pygame.draw.rect(surf, (255, 0, 0), (2, 2, 1, 2))

        # 脸 (肤色)
        pygame.draw.rect(surf, (255, 200, 150), (4, 5, 7, 4))
        pygame.draw.rect(surf, (255, 200, 150), (3, 6, 1, 2))

        # 眼睛
        pygame.draw.rect(surf, (0, 0, 0), (8, 6, 2, 2))

        # 胡子
        pygame.draw.rect(surf, (139, 69, 19), (5, 8, 5, 1))

        # 身体 (红色衣服)
        pygame.draw.rect(surf, (255, 0, 0), (3, 9, 10, 3))

        # 裤子 (棕色)
        pygame.draw.rect(surf, (139, 69, 19), (3, 12, 10, 2))

        # 腿
        if frame == 0:  # 站立
            pygame.draw.rect(surf, (139, 69, 19), (3, 14, 4, 2))
            pygame.draw.rect(surf, (139, 69, 19), (9, 14, 4, 2))
        elif frame == 1:  # 行走1
            pygame.draw.rect(surf, (139, 69, 19), (2, 14, 5, 2))
            pygame.draw.rect(surf, (139, 69, 19), (10, 14, 4, 2))
        elif frame == 2:  # 行走2
            pygame.draw.rect(surf, (139, 69, 19), (4, 14, 4, 2))
            pygame.draw.rect(surf, (139, 69, 19), (8, 14, 5, 2))
        elif frame == 3:  # 跳跃
            pygame.draw.rect(surf, (139, 69, 19), (2, 13, 5, 3))
            pygame.draw.rect(surf, (139, 69, 19), (10, 14, 4, 2))

        # 鞋子 (棕色)
        if frame == 0:
            pygame.draw.rect(surf, (101, 50, 14), (2, 15, 5, 1))
            pygame.draw.rect(surf, (101, 50, 14), (9, 15, 5, 1))
        elif frame == 1:
            pygame.draw.rect(surf, (101, 50, 14), (1, 15, 6, 1))
            pygame.draw.rect(surf, (101, 50, 14), (10, 15, 4, 1))
        elif frame == 2:
            pygame.draw.rect(surf, (101, 50, 14), (4, 15, 4, 1))
            pygame.draw.rect(surf, (101, 50, 14), (8, 15, 5, 1))
        elif frame == 3:
            pygame.draw.rect(surf, (101, 50, 14), (1, 15, 6, 1))
            pygame.draw.rect(surf, (101, 50, 14), (10, 15, 4, 1))

        # 水平翻转
        if direction == -1:
            surf = pygame.transform.flip(surf, True, False)

        self.cache[key] = surf
        return surf

    def get_mario_big(self, frame=0, direction=1):
        """大马里奥精灵 (16x32)"""
        key = f"mario_big_{frame}_{direction}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 32), pygame.SRCALPHA)

        # 帽子 (红色)
        pygame.draw.rect(surf, (255, 0, 0), (3, 1, 10, 5))
        pygame.draw.rect(surf, (255, 0, 0), (2, 3, 1, 2))

        # 脸 (肤色)
        pygame.draw.rect(surf, (255, 200, 150), (4, 6, 7, 6))
        pygame.draw.rect(surf, (255, 200, 150), (3, 8, 1, 2))

        # 眼睛
        pygame.draw.rect(surf, (0, 0, 0), (8, 8, 2, 2))

        # 胡子
        pygame.draw.rect(surf, (139, 69, 19), (5, 10, 5, 1))

        # 身体 (红色衣服)
        pygame.draw.rect(surf, (255, 0, 0), (3, 12, 10, 6))

        # 裤子 (棕色)
        pygame.draw.rect(surf, (139, 69, 19), (3, 18, 10, 6))

        # 手臂
        pygame.draw.rect(surf, (255, 200, 150), (1, 14, 2, 4))
        pygame.draw.rect(surf, (255, 200, 150), (13, 14, 2, 4))

        # 腿
        if frame == 0:  # 站立
            pygame.draw.rect(surf, (139, 69, 19), (3, 24, 4, 6))
            pygame.draw.rect(surf, (139, 69, 19), (9, 24, 4, 6))
        elif frame == 1:  # 行走1
            pygame.draw.rect(surf, (139, 69, 19), (2, 24, 5, 6))
            pygame.draw.rect(surf, (139, 69, 19), (10, 24, 4, 6))
        elif frame == 2:  # 行走2
            pygame.draw.rect(surf, (139, 69, 19), (4, 24, 4, 6))
            pygame.draw.rect(surf, (139, 69, 19), (8, 24, 5, 6))
        elif frame == 3:  # 跳跃
            pygame.draw.rect(surf, (139, 69, 19), (2, 23, 5, 7))
            pygame.draw.rect(surf, (139, 69, 19), (10, 24, 4, 6))

        # 鞋子 (棕色)
        if frame == 0:
            pygame.draw.rect(surf, (101, 50, 14), (2, 29, 5, 3))
            pygame.draw.rect(surf, (101, 50, 14), (9, 29, 5, 3))
        elif frame == 1:
            pygame.draw.rect(surf, (101, 50, 14), (1, 29, 6, 3))
            pygame.draw.rect(surf, (101, 50, 14), (10, 29, 4, 3))
        elif frame == 2:
            pygame.draw.rect(surf, (101, 50, 14), (4, 29, 4, 3))
            pygame.draw.rect(surf, (101, 50, 14), (8, 29, 5, 3))
        elif frame == 3:
            pygame.draw.rect(surf, (101, 50, 14), (1, 29, 6, 3))
            pygame.draw.rect(surf, (101, 50, 14), (10, 29, 4, 3))

        # 水平翻转
        if direction == -1:
            surf = pygame.transform.flip(surf, True, False)

        self.cache[key] = surf
        return surf

    def get_goomba(self, frame=0):
        """蘑菇怪精灵 (16x16)"""
        key = f"goomba_{frame}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 头部 (棕色)
        pygame.draw.ellipse(surf, (139, 69, 19), (1, 0, 14, 10))

        # 眼睛
        pygame.draw.rect(surf, (255, 255, 255), (4, 4, 3, 3))
        pygame.draw.rect(surf, (255, 255, 255), (9, 4, 3, 3))
        pygame.draw.rect(surf, (0, 0, 0), (5, 5, 2, 2))
        pygame.draw.rect(surf, (0, 0, 0), (10, 5, 2, 2))

        # 身体 (米色)
        pygame.draw.rect(surf, (255, 200, 150), (3, 10, 10, 3))

        # 脚
        if frame == 0:
            pygame.draw.rect(surf, (0, 0, 0), (2, 13, 5, 3))
            pygame.draw.rect(surf, (0, 0, 0), (9, 13, 5, 3))
        else:
            pygame.draw.rect(surf, (0, 0, 0), (3, 13, 4, 3))
            pygame.draw.rect(surf, (0, 0, 0), (9, 13, 4, 3))

        self.cache[key] = surf
        return surf

    def get_goomba_flat(self):
        """被踩扁的蘑菇怪"""
        key = "goomba_flat"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 8), pygame.SRCALPHA)

        # 扁平的身体
        pygame.draw.ellipse(surf, (139, 69, 19), (1, 0, 14, 8))
        pygame.draw.rect(surf, (255, 200, 150), (3, 4, 10, 4))

        # 扁平的眼睛
        pygame.draw.rect(surf, (0, 0, 0), (5, 3, 2, 2))
        pygame.draw.rect(surf, (0, 0, 0), (10, 3, 2, 2))

        self.cache[key] = surf
        return surf

    def get_koopa(self, frame=0, direction=1):
        """乌龟精灵 (16x24)"""
        key = f"koopa_{frame}_{direction}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 24), pygame.SRCALPHA)

        # 头部 (绿色)
        pygame.draw.ellipse(surf, (0, 168, 0), (4, 0, 8, 8))

        # 眼睛
        pygame.draw.rect(surf, (255, 255, 255), (6, 3, 3, 3))
        pygame.draw.rect(surf, (0, 0, 0), (7, 4, 2, 2))

        # 身体/壳 (绿色)
        pygame.draw.ellipse(surf, (0, 168, 0), (2, 8, 12, 10))

        # 壳的纹理
        pygame.draw.rect(surf, (0, 112, 0), (4, 10, 8, 6))
        pygame.draw.rect(surf, (255, 200, 0), (6, 11, 4, 4))

        # 腿
        if frame == 0:
            pygame.draw.rect(surf, (255, 200, 150), (3, 18, 4, 4))
            pygame.draw.rect(surf, (255, 200, 150), (9, 18, 4, 4))
        else:
            pygame.draw.rect(surf, (255, 200, 150), (4, 18, 3, 4))
            pygame.draw.rect(surf, (255, 200, 150), (9, 18, 3, 4))

        # 鞋子
        if frame == 0:
            pygame.draw.rect(surf, (101, 50, 14), (2, 21, 5, 3))
            pygame.draw.rect(surf, (101, 50, 14), (9, 21, 5, 3))
        else:
            pygame.draw.rect(surf, (101, 50, 14), (3, 21, 4, 3))
            pygame.draw.rect(surf, (101, 50, 14), (9, 21, 4, 3))

        # 水平翻转
        if direction == -1:
            surf = pygame.transform.flip(surf, True, False)

        self.cache[key] = surf
        return surf

    def get_koopa_shell(self):
        """乌龟壳"""
        key = "koopa_shell"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 壳 (绿色)
        pygame.draw.ellipse(surf, (0, 168, 0), (2, 2, 12, 12))

        # 壳的纹理
        pygame.draw.rect(surf, (0, 112, 0), (4, 4, 8, 8))
        pygame.draw.rect(surf, (255, 200, 0), (6, 5, 4, 6))

        self.cache[key] = surf
        return surf

    def get_coin(self, frame=0):
        """金币精灵 (16x16)"""
        key = f"coin_{frame}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        if frame == 0:  # 全宽
            pygame.draw.ellipse(surf, (255, 215, 0), (3, 1, 10, 14))
            pygame.draw.ellipse(surf, (255, 255, 0), (5, 3, 6, 10))
        elif frame == 1:  # 3/4宽
            pygame.draw.ellipse(surf, (255, 215, 0), (4, 1, 8, 14))
            pygame.draw.ellipse(surf, (255, 255, 0), (6, 3, 4, 10))
        elif frame == 2:  # 1/2宽
            pygame.draw.rect(surf, (255, 215, 0), (6, 1, 4, 14))
            pygame.draw.rect(surf, (255, 255, 0), (7, 3, 2, 10))
        elif frame == 3:  # 3/4宽 (反向)
            pygame.draw.ellipse(surf, (255, 215, 0), (4, 1, 8, 14))
            pygame.draw.ellipse(surf, (255, 255, 0), (6, 3, 4, 10))

        self.cache[key] = surf
        return surf

    def get_mushroom(self):
        """蘑菇道具"""
        key = "mushroom"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 帽子 (红色)
        pygame.draw.ellipse(surf, (255, 0, 0), (1, 0, 14, 10))

        # 白点
        pygame.draw.circle(surf, (255, 255, 255), (5, 4), 2)
        pygame.draw.circle(surf, (255, 255, 255), (11, 4), 2)
        pygame.draw.circle(surf, (255, 255, 255), (8, 7), 2)

        # 茎 (白色)
        pygame.draw.rect(surf, (255, 255, 255), (4, 10, 8, 4))

        # 眼睛
        pygame.draw.rect(surf, (0, 0, 0), (5, 11, 2, 2))
        pygame.draw.rect(surf, (0, 0, 0), (9, 11, 2, 2))

        # 底部
        pygame.draw.rect(surf, (200, 200, 200), (3, 14, 10, 2))

        self.cache[key] = surf
        return surf

    def get_fire_flower(self, frame=0):
        """火花道具"""
        key = f"fire_flower_{frame}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 花瓣
        colors = [(255, 0, 0), (255, 165, 0), (255, 255, 0), (255, 0, 0)]
        color = colors[frame % 4]

        pygame.draw.circle(surf, color, (8, 4), 4)
        pygame.draw.circle(surf, color, (4, 8), 4)
        pygame.draw.circle(surf, color, (12, 8), 4)
        pygame.draw.circle(surf, color, (8, 10), 4)

        # 中心
        pygame.draw.circle(surf, (255, 255, 255), (8, 7), 3)

        # 茎
        pygame.draw.rect(surf, (0, 168, 0), (7, 11, 2, 5))

        # 叶子
        pygame.draw.ellipse(surf, (0, 168, 0), (4, 12, 4, 3))
        pygame.draw.ellipse(surf, (0, 168, 0), (10, 12, 4, 3))

        self.cache[key] = surf
        return surf

    def get_star(self, frame=0):
        """无敌星道具"""
        key = f"star_{frame}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        colors = [(255, 255, 0), (255, 215, 0), (255, 165, 0), (255, 255, 0)]
        color = colors[frame % 4]

        # 星星形状
        points = [(8, 0), (10, 6), (16, 6), (11, 10), (13, 16), (8, 12), (3, 16), (5, 10), (0, 6), (6, 6)]
        pygame.draw.polygon(surf, color, points)

        # 眼睛
        pygame.draw.rect(surf, (0, 0, 0), (6, 6, 2, 2))
        pygame.draw.rect(surf, (0, 0, 0), (10, 6, 2, 2))

        self.cache[key] = surf
        return surf

    def get_1up_mushroom(self):
        """1UP蘑菇"""
        key = "1up_mushroom"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 帽子 (绿色)
        pygame.draw.ellipse(surf, (0, 168, 0), (1, 0, 14, 10))

        # 白点
        pygame.draw.circle(surf, (255, 255, 255), (5, 4), 2)
        pygame.draw.circle(surf, (255, 255, 255), (11, 4), 2)
        pygame.draw.circle(surf, (255, 255, 255), (8, 7), 2)

        # 茎 (白色)
        pygame.draw.rect(surf, (255, 255, 255), (4, 10, 8, 4))

        # 眼睛
        pygame.draw.rect(surf, (0, 0, 0), (5, 11, 2, 2))
        pygame.draw.rect(surf, (0, 0, 0), (9, 11, 2, 2))

        # 底部
        pygame.draw.rect(surf, (200, 200, 200), (3, 14, 10, 2))

        self.cache[key] = surf
        return surf

    def get_question_block(self, frame=0):
        """问号砖块"""
        key = f"question_{frame}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 砖块背景
        if frame == 0:
            pygame.draw.rect(surf, (255, 165, 0), (0, 0, 16, 16))
        else:
            pygame.draw.rect(surf, (200, 130, 0), (0, 0, 16, 16))

        # 边框
        pygame.draw.rect(surf, (139, 90, 0), (0, 0, 16, 16), 2)

        # 问号
        font = pygame.font.Font(None, 14)
        text = font.render("?", True, (255, 255, 255))
        surf.blit(text, (5, 1))

        self.cache[key] = surf
        return surf

    def get_brick(self):
        """砖块"""
        key = "brick"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 砖块背景
        pygame.draw.rect(surf, (200, 76, 12), (0, 0, 16, 16))

        # 砖块纹理
        pygame.draw.rect(surf, (139, 69, 19), (0, 0, 16, 2))
        pygame.draw.rect(surf, (139, 69, 19), (0, 7, 16, 2))
        pygame.draw.rect(surf, (139, 69, 19), (7, 0, 2, 8))
        pygame.draw.rect(surf, (139, 69, 19), (0, 8, 2, 8))
        pygame.draw.rect(surf, (139, 69, 19), (14, 8, 2, 8))

        self.cache[key] = surf
        return surf

    def get_ground(self):
        """地面砖块"""
        key = "ground"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 地面颜色
        pygame.draw.rect(surf, (139, 90, 43), (0, 0, 16, 16))

        # 纹理
        pygame.draw.rect(surf, (101, 65, 30), (0, 0, 16, 2))
        pygame.draw.rect(surf, (101, 65, 30), (0, 7, 16, 2))
        pygame.draw.rect(surf, (101, 65, 30), (7, 0, 2, 8))
        pygame.draw.rect(surf, (101, 65, 30), (0, 8, 2, 8))
        pygame.draw.rect(surf, (101, 65, 30), (14, 8, 2, 8))

        self.cache[key] = surf
        return surf

    def get_pipe(self, part="top_left"):
        """管道精灵"""
        key = f"pipe_{part}"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        if part == "top_left":
            pygame.draw.rect(surf, (0, 168, 0), (0, 0, 16, 16))
            pygame.draw.rect(surf, (0, 112, 0), (0, 0, 16, 4))
            pygame.draw.rect(surf, (0, 200, 0), (2, 4, 12, 12))
        elif part == "top_right":
            pygame.draw.rect(surf, (0, 168, 0), (0, 0, 16, 16))
            pygame.draw.rect(surf, (0, 112, 0), (0, 0, 16, 4))
            pygame.draw.rect(surf, (0, 200, 0), (2, 4, 12, 12))
        elif part == "body_left":
            pygame.draw.rect(surf, (0, 168, 0), (0, 0, 16, 16))
            pygame.draw.rect(surf, (0, 200, 0), (2, 0, 12, 16))
        elif part == "body_right":
            pygame.draw.rect(surf, (0, 168, 0), (0, 0, 16, 16))
            pygame.draw.rect(surf, (0, 200, 0), (2, 0, 12, 16))

        self.cache[key] = surf
        return surf

    def get_flagpole(self):
        """旗杆"""
        key = "flagpole"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 杆子
        pygame.draw.rect(surf, (139, 139, 139), (7, 0, 2, 16))

        # 顶部球
        pygame.draw.circle(surf, (0, 168, 0), (8, 2), 3)

        self.cache[key] = surf
        return surf

    def get_flag(self):
        """旗帜"""
        key = "flag"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 旗帜 (三角形)
        points = [(0, 0), (12, 4), (0, 8)]
        pygame.draw.polygon(surf, (0, 168, 0), points)

        self.cache[key] = surf
        return surf

    def get_cloud(self, size=1):
        """云朵"""
        key = f"cloud_{size}"
        if key in self.cache:
            return self.cache[key]

        width = 32 * size
        surf = pygame.Surface((width, 16), pygame.SRCALPHA)

        # 云朵形状
        pygame.draw.ellipse(surf, (255, 255, 255), (0, 4, 16, 12))
        pygame.draw.ellipse(surf, (255, 255, 255), (8, 0, 16, 16))
        pygame.draw.ellipse(surf, (255, 255, 255), (16, 4, 16, 12))

        self.cache[key] = surf
        return surf

    def get_hill(self, size=1):
        """山丘"""
        key = f"hill_{size}"
        if key in self.cache:
            return self.cache[key]

        width = 48 * size
        height = 24 * size
        surf = pygame.Surface((width, height), pygame.SRCALPHA)

        # 山丘形状
        points = [(0, height), (width // 2, 0), (width, height)]
        pygame.draw.polygon(surf, (0, 168, 0), points)

        # 纹理
        pygame.draw.polygon(surf, (0, 200, 0), [(10, height - 5), (width // 2, 10), (width - 10, height - 5)])

        self.cache[key] = surf
        return surf

    def get_bush(self, size=1):
        """灌木"""
        key = f"bush_{size}"
        if key in self.cache:
            return self.cache[key]

        width = 32 * size
        surf = pygame.Surface((width, 16), pygame.SRCALPHA)

        # 灌木形状
        pygame.draw.ellipse(surf, (0, 168, 0), (0, 4, 16, 12))
        pygame.draw.ellipse(surf, (0, 168, 0), (8, 0, 16, 16))
        pygame.draw.ellipse(surf, (0, 168, 0), (16, 4, 16, 12))

        self.cache[key] = surf
        return surf

    def get_hard_block(self):
        """不可碎砖块"""
        key = "hard_block"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((16, 16), pygame.SRCALPHA)

        # 深灰色砖块
        pygame.draw.rect(surf, (100, 100, 100), (0, 0, 16, 16))
        pygame.draw.rect(surf, (80, 80, 80), (0, 0, 16, 2))
        pygame.draw.rect(surf, (80, 80, 80), (0, 7, 16, 2))
        pygame.draw.rect(surf, (80, 80, 80), (7, 0, 2, 8))
        pygame.draw.rect(surf, (80, 80, 80), (0, 8, 2, 8))
        pygame.draw.rect(surf, (80, 80, 80), (14, 8, 2, 8))

        self.cache[key] = surf
        return surf

    def get_castle(self):
        """城堡"""
        key = "castle"
        if key in self.cache:
            return self.cache[key]

        surf = pygame.Surface((48, 48), pygame.SRCALPHA)

        # 城堡主体
        pygame.draw.rect(surf, (139, 139, 139), (8, 16, 32, 32))

        # 城堡顶部
        pygame.draw.rect(surf, (139, 139, 139), (4, 8, 40, 8))

        # 城堡塔
        pygame.draw.rect(surf, (139, 139, 139), (16, 0, 16, 8))

        # 门
        pygame.draw.rect(surf, (0, 0, 0), (18, 32, 12, 16))
        pygame.draw.ellipse(surf, (0, 0, 0), (18, 28, 12, 8))

        # 窗户
        pygame.draw.rect(surf, (0, 0, 0), (12, 20, 6, 6))
        pygame.draw.rect(surf, (0, 0, 0), (30, 20, 6, 6))

        # 城垛
        for i in range(0, 40, 8):
            pygame.draw.rect(surf, (139, 139, 139), (4 + i, 4, 4, 4))

        self.cache[key] = surf
        return surf
