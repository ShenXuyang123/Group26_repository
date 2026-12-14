import json   #课外内容 用于保存
import os    #课外内容 告诉你当前是 Windows
import sys    #课外内容 输出是打在真的终端窗口上，还是被重定向到了文件里

COL_INDEX = 4
COL_NAME=18   #目标名称
COL_SUBJECT = 12  #科目
COL_HOURS = 8  # 计划 / 已学 / 剩余 三列共用
COL_PERCENT = 7  #进度的百分比
LINE_WIDTH = (1+COL_INDEX+2+COL_NAME+2+COL_SUBJECT+2+COL_HOURS+2+COL_PERCENT)
SUBJECT_LINE_WIDTH = (1+COL_INDEX+2+COL_NAME+2+COL_SUBJECT+2+COL_HOURS+2+COL_PERCENT)
DATA_FILE_NAME = "goals.json"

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
    return paint(char * LINE_WIDTH,C_BORDER)

def _subject_line(char="-"):  #绿色直线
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

    @property
    def planned_hours(self):
        return self._planned_hours

    @planned_hours.setter
    def planned_hours(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError(f"计划时长必须是数字，收到的是 {type(value).__name__}")
        if value <= 0:
            raise ValueError(f"计划时长必须大于 0，收到的是 {value}")
        if value > 500:
            raise ValueError(f"计划时长不能超过 500 小时，收到的是 {value}")
        self._planned_hours = float(value)

    @property
    def done_hours(self):
        return self._done_hours

    @property
    def progress(self):
        percent = self._done_hours / self._planned_hours * 100
        if percent > 100.0:
            percent = 100.0
        return percent

    @property
    def status(self):
        if self.is_finished():
            return "已达成"
        elif self._done_hours == 0:
            return "未开始"
        else:
            return "进行中"

    def log_hours(self, amount):
        if not isinstance(amount, (int, float)) or isinstance(amount, bool):
            raise ValueError(f"学习时长必须是数字，收到的是 {type(amount).__name__}")
        if amount <= 0:
            raise ValueError(f"学习时长必须大于 0，收到的是 {amount}")
        self._done_hours = self._done_hours + amount
        return self._done_hours

    def remaining_hours(self):
        left = self._planned_hours - self._done_hours
        if left < 0:
            left = 0.0
        return left

    def is_finished(self):
        return self._done_hours >= self._planned_hours

    def is_started(self):
        return self._done_hours > 0

    def to_dict(self):
        data = {
            "name": self._name,
            "subject": self._subject,
            "planned_hours": self._planned_hours,
            "done_hours": self._done_hours,
        }
        return data

    def __str__(self):
        text = (f"《{self._name}》[{self._subject}]  "
                + f"{self._done_hours:.1f}/{self._planned_hours:.1f} 小时  "
                + f"{self.progress:>5.1f}%  {self.status}")
        return text