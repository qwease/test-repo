# -*- coding: utf-8 -*-
LABELS = {
    "running": "执行中",
    "completed": "已完成",
    "paused": "已暂停"
}

def describe(state):
    return LABELS.get(state, "未知")
