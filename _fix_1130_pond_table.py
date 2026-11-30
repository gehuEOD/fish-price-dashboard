#!/usr/bin/env python3
"""11-30 批次补丁：把鳜康泰 11-29 / 渔有福 11-28 鳜鱼塘口表改成桥接器要求的 3 列主表。

原表为「产区·规格 / 塘口价 / 原文标注」，sync_v2_from_v1.build_pond_gui()
按「产区 / 规格 / 价格」读第 1~3 列，导致 first_num('左右') 取不到价格、
鳜鱼 KPI 退回到 11-24。这里只调整主表列序，「左右 / 领跑 / 离官林最近」
等原文修饰语移入 callout，不丢原文信息、不改价格、不改涨跌口径。
"""
import re

P = "鳜鱼鲈鱼价格看板.html"
S = open(P, encoding="utf-8").read()
TAGS = ["div", "table", "thead", "tbody", "tr", "td", "th", "h3",
        "span", "a", "b", "section", "sup", "li"]


def balance(x):
    return {t: (len(re.findall(r"<" + t + r"(?=[\s>])", x)),
                len(re.findall(r"</" + t + r">", x))) for t in TAGS}


def rep(old, new, label):
    global S
    n = S.count(old)
    if n != 1:
        raise SystemExit(f"[FAIL] {label}: 命中 {n} 次，应为 1")
    S = S.replace(old, new, 1)
    print(f"[ok] {label}")


ANCHORS = [
    ("🐟 鳜康泰特约 · 全国鳜鱼报价（2026-11-29", "鳜康泰 11-29",
     "原文各档报价均标注「左右」，按原文照录；主表只保留绝对价数值，修饰语不作精确值处理。"),
    ("🐟 11月28日 · 渔有福水产 鳜鱼塘口报价", "渔有福 11-28",
     "原文各档报价均标注「左右」（江西另标「领跑」、江苏另标「离宜兴官林最近的分产区口径」），按原文照录；主表只保留绝对价数值，修饰语不作精确值处理。"),
]

for anchor, label, note in ANCHORS:
    if S.count(anchor) != 1:
        raise SystemExit(f"[FAIL] 锚点 {label}: 命中 {S.count(anchor)} 次")
    i = S.find(anchor)
    t = S.find("<table", i)
    e = S.find("</table>", t) + len("</table>")
    if t < 0 or e < len("</table>"):
        raise SystemExit(f"[FAIL] {label}: 未找到表格")
    old = S[t:e]
    rows = re.findall(
        r'<tr><td>(.*?)</td><td class="price"><b>(.*?)</b></td>'
        r'<td style="font-size:12px">(.*?)</td></tr>', old, re.S)
    if len(rows) != 8:
        raise SystemExit(f"[FAIL] {label}: 原表行数 {len(rows)}，应为 8")
    lines = ['<table><thead><tr><th>产区</th><th>规格</th>'
             '<th>塘口价（元/斤）</th></tr></thead><tbody>']
    for first, price, _note in rows:
        m = re.match(r'(<span class="tag tag-gui">.*?</span>)\s*(.*)', first, re.S)
        if not m:
            raise SystemExit(f"[FAIL] {label}: 产区列无法拆分 -> {first}")
        lines.append(f'<tr><td>{m.group(1)}</td><td>{m.group(2)}</td>'
                     f'<td class="price"><b>{price}</b></td></tr>')
    lines.append('</tbody></table>')
    new = "\n ".join(lines[:1]) + "\n " + "\n ".join(lines[1:])
    rep(old, new, f"{label} 主表改 3 列")

    # 把被移走的原文字段写进 callout，避免口径丢失
    # 精确定位该卡 callout 的结束：用紧随表格之后的第一个 callout
    cs = S.find('<div class="callout" style="margin-top:10px">', t)
    ce = S.find("</div>", cs)
    if cs < 0 or ce < 0:
        raise SystemExit(f"[FAIL] {label}: 未找到 callout")
    S = S[:ce] + "④ " + note + S[ce:]

# 科学养鱼 11-27 数据来自用户截图，未提供本批原文链接；不得挂上一批链接冒充原文
rep(
    '<div class="legend">来源：微信公众号「科学养鱼」2026-11-27《11月27日最新全国水产品批发价》正文图片表 · '
    '<a class="plink" href="https://mp.weixin.qq.com/s/o1taaGFc5g-vWB-l_7sT5Q" '
    'target="_blank" rel="noopener">📄 参考原文（科学养鱼，正文图核校）</a> · '
    '元/公斤 · 用户截图逐张核校录入</div>',
    '<div class="legend">来源：微信公众号「科学养鱼」2026-11-27《11月27日最新全国水产品批发价》正文图片表 · '
    '用户截图核校录入（截屏2026-11-30 11.32.01.png，本批未提供原文链接） · 元/公斤</div>',
    "科学养鱼 11-27 去除上一批错误原文链接",
)

b = balance(S)
bad = {k: v for k, v in b.items() if v[0] != v[1]}
if bad:
    raise SystemExit(f"[FAIL] 标签不配平: {bad}")
print("[ok] 标签配平")
open(P, "w", encoding="utf-8").write(S)
print(f"[done] 写入 {P}，字节 {len(S.encode('utf-8'))}")
