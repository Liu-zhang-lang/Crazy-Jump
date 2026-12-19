from subs.const import *
import pygame as pg
import copy
class InputBox(pg.sprite.Sprite):
    def __init__(self,x,y,width,height,outline_color,fill_color,tip,align="topleft",text="",is_selected=False,outline_width=2,max_len=20,tip_font=cn_def,input_font=cn_def,multiple_inputs=False,hidden_string=False,selected_color="white"):
        super().__init__()
        self.is_selected=is_selected
        self.hidden_string=hidden_string
        self.multiple_inputs=multiple_inputs
        self.is_finished=False
        self.cursor_pos=0
        self.selected_color=selected_color
        self.allow_keys=[]
        self.max_len=max_len
        self.cursor_change_time=0.5
        self.cursor_is_show=False
        self.cursor_left_text_width=0
        self.cd_keys_time={}
        self.pressing_keys=[]
        self.other_keys=[pg.K_LEFT,pg.K_RIGHT,pg.K_BACKSPACE,pg.K_RETURN,pg.K_DELETE]
        self.w=width
        self.h=height
        self.outline_color=outline_color
        self.fill_color=fill_color
        self.outline_width=outline_width
        self.tip_font=tip_font
        self.input_font=input_font
        self.input_font_size=input_font.get_height()
        self.tip=tip
        self.input_text=text
        self.image=pg.Surface((self.w,self.h))
        self.image_rect=self.image.get_rect()
        self.tip_img=self.tip_font.render(tip,True,"gray")
        self.input_text_img=input_font.render(self.input_text,True,"white")
        for i in range(ord('a'),ord('z')+1):
            self.allow_keys.append(chr(i))
        for i in range(ord('A'),ord('Z')+1):
            self.allow_keys.append(chr(i))
        for i in range(ord('0'),ord('9')+1):
            self.allow_keys.append(chr(i))
        self.allow_keys.extend(['!','@','#','$','%','^','&','*','(',')','-','_','+','=','{','}','[',']','\\','|',';',':',"'",'"',',','.','/','<','>','?'])
        if align=="topright":
            x-=self.w
        elif align=="topleft":
            pass
        elif align=="center":
            x-=self.w/2
            y-=self.h/2
        else:
            add_error(f"[Error:InputBox/__init__]align({align})不存在")
        if text!="":
            if self.hidden_string:
                self.cursor_left_text_width=self.input_font.render("*"*len(text),True,"white").get_width()
            else:
                self.cursor_left_text_width=self.input_font.render(text,True,"white").get_width()
        self.rect=pg.rect.Rect(x,y,self.w,self.h)
        self.draw_picture()
    def draw_picture(self):
        self.image.fill(self.fill_color)
        if not self.is_selected:
            pg.draw.rect(self.image,self.outline_color,self.image_rect,self.outline_width)
        else:
            pg.draw.rect(self.image,self.selected_color,self.image_rect,self.outline_width)
        if self.input_text=="":
            self.input_text_img=self.input_font.render(self.input_text,True,"white")
            self.image.blit(self.tip_img,self.tip_img.get_rect(center=(self.w/2,self.h/2)))
        else:
            if self.hidden_string:
                self.input_text_img=self.input_font.render("*"*len(self.input_text),True,"white")
            else:
                self.input_text_img=self.input_font.render(self.input_text,True,"white")
            self.image.blit(self.input_text_img,self.input_text_img.get_rect(center=(self.w//2,self.h//2)))
        if self.cursor_is_show:
            input_text_left=self.input_text_img.get_rect(center=(self.w/2,self.h/2)).x
            if self.hidden_string:
                input_text_left=self.input_font.render("*"*len(self.input_text),True,"white").get_rect(center=(self.w/2,self.h/2)).x
            cursor_x=input_text_left+self.cursor_left_text_width
            pg.draw.line(self.image,"white",(cursor_x,self.h/2-self.input_font_size/2),(cursor_x,self.h/2+self.input_font_size/2),2)
    def handle_key(self,key):
        is_valid=True
        if key==pg.K_RETURN:
            self.is_selected=False
            self.is_finished=True
            self.cursor_is_show=False
            self.cursor_change_time=0.5
        elif key==pg.K_BACKSPACE:
            if self.input_text!="" and self.cursor_pos>0:
                img=self.input_font.render(self.input_text[self.cursor_pos-1],True,"white")
                if self.hidden_string:
                    img=self.input_font.render("*",True,"white")
                self.cursor_left_text_width-=img.get_width()
                self.input_text=self.input_text[:self.cursor_pos-1]+self.input_text[self.cursor_pos:]
                self.cursor_pos-=1
        elif key==pg.K_DELETE:
            if self.cursor_pos<len(self.input_text):
                self.input_text=self.input_text[:self.cursor_pos]+self.input_text[self.cursor_pos+1:]
        elif key==pg.K_LEFT:
            if self.cursor_pos>0:
                img=self.input_font.render(self.input_text[self.cursor_pos-1],True,"white")
                if self.hidden_string:
                    img=self.input_font.render("*",True,"white")
                self.cursor_left_text_width-=img.get_width()
                self.cursor_pos-=1
        elif key==pg.K_RIGHT:
            if self.cursor_pos<len(self.input_text):
                img=self.input_font.render(self.input_text[self.cursor_pos],True,"white")
                if self.hidden_string:
                    img=self.input_font.render("*",True,"white")
                self.cursor_left_text_width+=img.get_width()
                self.cursor_pos+=1
        else:
            is_valid=False
        return is_valid
    def update(self,events):
        if self.is_finished and not self.multiple_inputs:
            return
        for ev in events:
            if ev.type==pg.MOUSEBUTTONDOWN:
                if self.rect.collidepoint(ev.pos):
                    msx=ev.pos[0]-self.rect.x
                    self.is_selected=True
                    self.cursor_pos=len(self.input_text)
                    self.cursor_is_show=True
                    self.cursor_change_time=0.5
                    if self.hidden_string:
                        self.cursor_left_text_width=self.input_font.render("*"*len(self.input_text),True,"white").get_width()
                    else:
                        self.cursor_left_text_width=self.input_font.render(self.input_text,True,"white").get_width()
                    left=self.input_text_img.get_rect(center=(self.w/2,self.h/2)).x
                    if msx<left:
                        self.cursor_pos=0
                        self.cursor_left_text_width=0
                    elif msx>left+self.cursor_left_text_width:
                        pass
                    else:
                        if self.hidden_string:
                            text="*"*len(self.input_text)
                        else:
                            text=self.input_text
                        width=0
                        idx=0
                        for c in text:
                            left+=get_width(self.input_font,c)
                            if msx<left:
                                self.cursor_pos=idx
                                self.cursor_left_text_width=width
                                break
                            width+=get_width(self.input_font,c)
                            idx+=1
                else:
                    self.is_selected=False
                    self.cursor_is_show=False
                    self.cursor_change_time=0.5
        if not self.is_selected:
            self.draw_picture()
            return
        self.cursor_change_time-=1/60
        if self.cursor_change_time<=0:
            self.cursor_change_time=0.5
            self.cursor_is_show=not self.cursor_is_show
        keys=pg.key.get_pressed()
        backup_cd_keys_time=copy.deepcopy(self.cd_keys_time)
        for key in backup_cd_keys_time:
            if keys[key]:
                self.cd_keys_time[key]-=1/60
                if self.cd_keys_time[key]<=0:
                    self.pressing_keys.append(key)
                    self.cd_keys_time.pop(key)
            else:
                self.cd_keys_time.pop(key)
        backup_pressing_keys=copy.deepcopy(self.pressing_keys)
        for key in backup_pressing_keys:
            if keys[key]:
                if 32<=key<=126:
                    if len(self.input_text)+1<=self.max_len:
                        self.input_text=self.input_text[:self.cursor_pos]+chr(key)+self.input_text[self.cursor_pos:]
                        if self.hidden_string:
                            key=ord("*")
                        self.cursor_pos+=1
                        img=self.input_font.render(chr(key),True,"white")
                        self.cursor_left_text_width+=img.get_width()
                else:
                    self.handle_key(key)
            else:
                self.pressing_keys.remove(key)
        for ev in events:
            if ev.type==pg.KEYDOWN:
                is_valid=False
                if ev.unicode and (ev.key not in self.other_keys) and ev.unicode in self.allow_keys:
                    if len(self.input_text)+1<=self.max_len:
                        self.input_text=self.input_text[:self.cursor_pos]+ev.unicode+self.input_text[self.cursor_pos:]
                        if self.hidden_string:
                            ev.unicode="*"
                        self.cursor_pos+=1
                        img=self.input_font.render(ev.unicode,True,"white")
                        self.cursor_left_text_width+=img.get_width()
                        is_valid=True
                elif ev.key in self.other_keys:
                    is_valid=self.handle_key(ev.key)
                if is_valid:
                    self.cd_keys_time[ev.key]=0.5
        self.draw_picture()
    def get_input_text(self):
        return self.input_text
    def check_finished(self):
        return self.is_finished