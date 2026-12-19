from subs.const import *
import pygame as pg
class Info(pg.sprite.Sprite):
    def __init__(self,text,font,fst_pos,pos,color,align,time,back_color,len=1,max_line=114514,spacing=0):
        super().__init__()
        self.spacing=spacing
        self.align=align
        self.time=time
        self.font_size=font.get_height()
        self.image=font.render(text,True,color,back_color)
        self.fst_pos=fst_pos
        self.max_line=max_line
        self.len=len
        self.text=text
        self.w=self.image.get_width()
        self.h=self.image.get_height()
        if align=="topright":
            self.rect=pg.rect.Rect(pos[0]-self.w,pos[1],self.w,self.h)
        elif align=="topleft":
            self.rect=pg.rect.Rect(pos[0],pos[1],self.w,self.h)
        elif align=="center":
            self.rect=pg.rect.Rect(pos[0]-self.w/2,pos[1]-self.h/2,self.w,self.h)
        else:
            add_error(f"[Error:Info/__init__]align({align})不存在")
            self.rect=pg.rect.Rect(pos[0]-self.w,pos[1],self.w,self.h)
    def update(self):
        self.time-=1/60
        if self.time<=0 and self.time>-1:
            self.kill()
        if self.len>self.max_line:
            self.kill()
    @staticmethod
    def add_info(info,text,pos,align="topleft",font=cn_def,color="white",back_color="black",time=2):
        info.add(Info(text,font,pos,pos,color,align,time,back_color))
        return info
    @staticmethod
    def append_info(info,text,fst_pos,align="topleft",font=cn_def,color="white",back_color="black",time=2,spacing=0,max_line=114514,mode="front",endl_size=114514):
        def get_width(text):
            return font.render(text,True,color,back_color).get_width()
        if len(text)==1 and get_width(text)>endl_size:
            add_error(f"[Error:Info/append_info]text({text})过长，无法在endl_size({endl_size})内显示")
        elif get_width(text)>endl_size:
            lines=[]
            st=""
            for c in text:
                st+=c
                if get_width(st)>endl_size:
                    if len(st)>1:
                        st=st[:-1]
                        lines.append(st)
                        st=c
                    else:
                        lines.append(st)
            lines.append(st)
            if mode=="front":
                lines.reverse()
            for txt in lines:
                info=Info.append_info(info,txt,fst_pos,align=align,font=font,color=color,back_color=back_color,time=time,spacing=spacing,max_line=max_line,mode=mode,endl_size=endl_size)
            return info
        sum=0
        line=1
        fst_spacing=999
        fst_y=999
        for i in info:
            if i.align==align and i.fst_pos==fst_pos:
                if mode=="front":
                    i.rect.y+=i.font_size+i.spacing+spacing
                    i.len+=1
                else:
                    if i.rect.y<fst_y:
                        fst_y=i.rect.y
                        fst_spacing=i.spacing
                    sum+=i.font_size+i.spacing
                    line+=1
        if fst_spacing==999 or mode=="front":
            fst_spacing=spacing
        sum-=fst_spacing
        if mode=="back" and line<=max_line:
            info.add(Info(text,font,fst_pos,[fst_pos[0],fst_pos[1]+sum+spacing],color,align,time,back_color,len=line,max_line=max_line,spacing=spacing))
        elif mode=="front" and line<=max_line:
            info.add(Info(text,font,fst_pos,fst_pos,color,align,time,back_color,len=line,max_line=max_line,spacing=spacing))
        elif line<=max_line:
            add_error(f"[Error:Info/append_info]mode({mode})不存在")
        return info