from subs.button import Button
from subs.info import Info
from subs.const import *
import pygame as pg
class Changelog:
    def __init__(self,game):
        texts=[
            "### 【新增/修改/删除内容】",
            "- 新增了一些成就",
            "- 新增了输入框的最大长度限制",
            "- 新增了消息若过长会自动换行的功能",
            "- 新增了输入框选中与未选中时的颜色变化功能",
            "- 新增了隐藏 UI 的功能",
            "- 新增了一些闪烁标语",
            "- 新增了机制：前三阶段无法使用按钮提前生成 boss",
            "- 新增了确认版本迁移提示",
            "- 新增输入框通过鼠标点击定位光标位置的功能",
            "- 新增成就的最高级难度（紫色）",
            "- 修改了下载 python 库使用的网站为清华大学镜像（速度更快）",
            "- 修改了下次自动登录的方式改为按钮",
            "- 修改了查看更多信息的按钮为 F3",
            "- 修改了字体为黑体",
            "- 修改成就的显示顺序：从易到难",
            "- 优化地板的碰撞逻辑",
            "- 优化了游戏时间计算的精确度",
            "- 完善检查库的程序",
            "### 【修复问题】",
            "- 修复了若版本迁移提示迁移失败后，当前版本号显示错误的 bug",
            "- 修复了从 [v1.0.7 beta 1] ~ [v1.0.7 beta 2] 版本迁移到版本 [v1.1.0 beta1] 后，用户数据丢失的 bug",
            "### 【备注】",
            "- 发行时间：2026/12/19"
        ]
        self.info=[pg.sprite.Group() for _ in range(10)]
        self.game=game
        self.button=pg.sprite.Group()
        self.title=cn_big.render("更新内容",True,"white")
        self.maxline=17
        self.maxpage=int((len(texts)+self.maxline-1)/self.maxline)
        for i,text in enumerate(texts):
            self.info[i//self.maxline]=Info.append_info(self.info[i//self.maxline],text,[50,70],back_color=None,spacing=3,mode="back",endl_size=750)
    def init_button(self):
        self.button.empty()
        self.button.add(Button((w-30,30),30,30,"blue",text="×",align="topright"))
    def button_handle(self):
        for bt in self.button:
            if bt.check_click():
                if bt.text=="×":
                    return True
    def draw(self):
        self.game.draw()
        window.blit(gray_img,(0,0))
        window.blit(self.title,self.title.get_rect(center=(w/2,40)))
        self.button.draw(window)
    def menu(self):
        self.init_button()
        self.button.add(Button((50,550),30,30,"blue",align="topleft",text="<-"))
        self.button.add(Button((w-50,550),30,30,"blue",align="topright",text="->"))
        index=0
        while True:
            events=self.game.event_handle()
            self.button.update(events)
            self.draw()
            self.info[index].draw(window)
            img=cn_def.render(f"第{index+1}/{self.maxpage}页",True,"white")
            window.blit(img,img.get_rect(center=(w/2,565)))
            if self.button_handle():
                return
            for bt in self.button:
                if bt.check_click() and bt.rect.y!=30:
                    if bt.text=="<-":
                        if index>0:
                            index-=1
                    elif bt.text=="->":
                        if index<self.maxpage-1:
                            index+=1
            for ev in events:
                if ev.type==pg.KEYDOWN:
                    if ev.key==pg.K_LEFT:
                        if index>0:
                            index-=1
                    elif ev.key==pg.K_RIGHT:
                        if index<self.maxpage-1:
                            index+=1
                    elif ev.key==pg.K_ESCAPE:
                        return True
            pg.display.update()
            clock.tick(60)