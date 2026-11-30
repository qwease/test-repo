# -*- coding: utf-8 -*-
LABELS = {"running": "执行中"}

def describe(state):
    return LABELS.get(state, "未知")
