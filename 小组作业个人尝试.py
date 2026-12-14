import json
import os
import sys

from script8 import SUBJECT_LINE_WIDTH

COL_INDEX = 4
COL_NAME=18
COL_SUBJECT = 12
COL_HOURS = 8
COL_PERCENT = 7
LINE_WIDTH = (1+COL_INDEX+2+COL_NAME+2+COL_SUBJECT+2+COL_HOURS+2+COL_PERCENT)
SUBJECT_LINE_WIDTH = (1+COL_INDEX+2+COL_NAME+2+COL_SUBJECT+2+COL_HOURS+2+COL_PERCENT)
DATA_FILE_NAME = "goals.json"DATA_FILE_NAME = "goals.json"

if os.name == "nt":
    os.system("")
C_RESET = "\033[0m"
C_BORDER = "\033[36m"
C_TITLE = "\033[1;36m"
C_HEAD = "\033[1m"
C_DIM = "\033[2m"
C_OK = "\033[32m"
C_WARN = "\033[33m"
C_ERR = "\033[31m"
USE_COLOUR = sys.stdout.isatty()

def paint(text,code):
    if USE_COLOUR:
        return code+str(text)+C_RESET
    return str(text)
def _display_width(text):
    width = 0
    for ch in text:
        if ord(ch) > 127:
            width += 2
        else:
            width += 1
    return width
def _pad(text,width,align="<"):
    text = str(text)
    if _display_width(text) > width:
        if width < 3:
            return " "*width
        cut = " "
        used=0
        for ch in text:
            if ord(ch) > 127:
                step=2
            else:
                step=1
            if used+step > width - 2:
                break
            cut = cut + ch
            used = used + step
        text = cut + "..."
    gap = width - _display_width(text)
    if gap < 0 :
        gap = 0
    if align == ">":
        return " "*gap + text
    elif align =="^":
        left = gap//2
        return " "*left + text + " "*(gap - left)
    else:
        return text + " "*gap
def _line(char="-"):
    return paint(chair * LINE_WIDTH,C_BORDER)
def _subject_line(char="-"):
    return paint(char*SUBJECT_LINE_WIDTH,C_BORDER)
class Goal:
    def __init__(self,name,subject,planned_hours):
        self.name = name
        self.subject = subject
        self.planned_hours = planned_hours
        self._done_hours = 0.0
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,value):
        if not isinstance(value,str):
            raise ValueError(f"目标名称必须是字符串，收到的是{type(value).__name__}")
        value = value.strip()
        if len(value) == 0:
            raise ValueError("目标名称不能是空的")
        if len(value) > 30:
            raise ValueError(f"目标名称最多30个字，现在有{len(value)}个")
        self._name = value
        到第234行，下次继续

