# -*- coding: utf-8 -*-
"""先观察新分支头，再在当前固定检出上运行旧版本断言。"""

import json
import os
import time
import urllib.request
from urllib.parse import quote

address="https://api.github.com/repos/"+os.environ["REPO"]+"/git/ref/heads/"+quote(os.environ["BRANCH"],safe="/")
for _ in range(120):
    req=urllib.request.Request(address+"?at="+str(time.time_ns()),headers={"User-Agent":"parcel-invoice-acceptance"})
    with urllib.request.urlopen(req,timeout=12) as stream:
        head=json.load(stream)["object"]["sha"]
    if head!=os.environ["EXPECTED"]:
        print("已观测新的分支头",head)
        break
    time.sleep(5)
else:
    raise RuntimeError("未观察到新分支头，旧提交迟到验收未发生")
