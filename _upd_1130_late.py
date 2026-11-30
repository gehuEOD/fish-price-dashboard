#!/usr/bin/env python3
"""11-30 追加批次：腾氏播报㊼（11-26 塘头价）+ 科学养鱼 OCR 11-27 刷新。

判定：
- 2RkMxu… 腾氏 11-26 鳜鱼塘头价（㊼）为新卡，插入 11-19 ㊻ 之前。
- f49pXYr… 渔飞鱼 11-30 早报、截图 15.24.07 已在上批完整录入（含加州鲈
  11.80「平（11/24 沿用）」与鮰鱼排除说明），本批不重复计数、不新增卡。
- ABu2XWF… 科学养鱼 11-27 原文图片核校 = 已录 kexue_web 同 6 市场同值；
  按用户「OCR」指令刷新 wechat_ocr_current.json（kexue 通道）到 11-27，
  并给两个通道互注同源、不重复计数。
- 1hDhkTg… 南京 11-12 月病害预报已录，且不含鳜鱼/加州鲈价格，跳过。
"""
import json
import re
import shutil

P = "鳜鱼鲈鱼价格看板.html"
S = open(P, encoding="utf-8").read()
TAGS = ["div", "table", "thead", "tbody", "tr", "td", "th", "h3",
        "span", "a", "b", "section", "sup", "li"]
GUARDS = [
    "🐟 腾氏水产 · 鳜鱼塘头价（2026-11-26 · 海南卓越联合播报㊼",
    "2RkMxu5GokBig6gpLPl3zQ",
    "11.18 → 11.26 双日期对照",
    "ABu2XWFsgr-2R3SMSdGRvw",
]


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


# ---------- 1) 腾氏 11-26 ㊼ 新卡 ----------
ANCHOR = ('<div class="card" style="margin-top:14px">\n'
          '  <h3>🐟 腾氏水产 · 鳜鱼塘头价（2026-11-19')
if S.count(ANCHOR) != 1:
    raise SystemExit(f"[FAIL] 腾氏 11-19 插入锚点命中 {S.count(ANCHOR)} 次")

CARD = '''<div class="card" style="margin-top:14px">
  <h3>🐟 腾氏水产 · 鳜鱼塘头价（2026-11-26 · 海南卓越联合播报㊼ · 广东 4~5 成中鳜 / 广西标鳜跌 1、江苏标鳜跌 0.5，湖南持平）</h3>
  <div class="csub">据「腾氏水产商务网」2026-11-26 17:16（郑思桃）《跌跌不休！鳜鱼再跌1元/斤，业内预判：元旦前或再跌1~2元｜海南卓越联合播报㊼》：原文自述全国鳜鱼供给压力叠加年底出鱼回款与终端消费疲软，行情持续走弱、跌幅 <b>0.5~1 元/斤</b>；附图《各地区鳜鱼塘头价》为 <b>11.18 → 11.26 双日期对照 + 涨跌列（9 行）</b>，按发布期 11-26 归档、表格数据基准 11.26 写明。<b>江苏标鳜 24 元/斤（较上周 ↓0.5）</b>为离宜兴官林最近的分产区口径。原文「元旦前或再跌 1~2 元」为后市预判，<b>不作为价格数据录入</b>；本篇无加州鲈条目，如实留空。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>11.26 塘口价（元/斤）</th></tr></thead><tbody>
        <tr><td>广东</td><td>1成中鳜、2成小鳜（鱼仔鳜）</td><td class="price"><b>22.5</b></td></tr>
        <tr><td>广东</td><td>1成中鳜、1成小鳜（鱼仔鳜）</td><td class="price"><b>23</b></td></tr>
        <tr><td>广东</td><td>1成小鳜、2成中鳜（鱼仔鳜）</td><td class="price"><b>22.5</b></td></tr>
        <tr><td>广东</td><td>3成中鳜（鱼仔鳜）</td><td class="price"><b>22</b></td></tr>
        <tr><td>广东</td><td>4~5成中鳜（鱼仔鳜）</td><td class="price"><b>20</b></td></tr>
        <tr><td>湖北</td><td>标鳜</td><td class="price"><b>24.5~25</b></td></tr>
        <tr><td><span class="tag tag-gui">江苏</span></td><td>标鳜</td><td class="price"><b>24</b></td></tr>
        <tr><td>广西</td><td>标鳜</td><td class="price"><b>25</b></td></tr>
        <tr><td>湖南</td><td>标鳜</td><td class="price"><b>24.5</b></td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:12px"><b>跨期核校 / 口径说明：</b>① 原文 11.18 → 11.26 对照逐项照录：广东 23→22.5（↓0.5）、23.5→23（↓0.5）、23→22.5（↓0.5）、22→22（持平）、21→20（↓1）；湖北 25→24.5~25（原文标 ↓0.5）；江苏 24.5→24（↓0.5）；广西 26→25（↓1）；湖南 24.5→24.5（持平）。<b>按原文照录，不自行相减、不取区间中值互减</b>。② 正文文字段（湖北 24.5~25 / 江苏 24 / 广西 25 / 湖南 24.5）与附图正式报价表一致，主表以附表为准。③ 与 11-19「㊻」/ 11-12「㊺」为同号同系列隔期周报，样本与基准期不同，<b>不逐条相减</b>；江苏 24 与鳜康泰 11-29 / 渔有福 11-28 江苏 24 同值但发布号与基准不同，<b>不重复计数、不推断涨跌</b>。④ 广东按鱼仔鳜成数分档报价，与「标鳜 0.8~1.5 斤」规格口径不同，<b>不可直接比较</b>。⑤ 本卡为<b>周报塘头价（元/斤）</b>，与通威 11-27 全国均价、鳜康泰 11-29 塘口报价、渔飞鱼 11-30 次日参考价、科学养鱼 / 淡水渔业分市场批发（元/公斤）、盛阳 11-30 批发<b>多口径并存、禁止互减</b>；正文「元旦前或再跌 1~2 元」属预测，不与实测互减。附图另含广告 / 分隔 / 二维码图，逐张核校后弃用。</div>
  <div class="legend">来源：微信公众号「腾氏水产商务网」2026-11-26 17:16（郑思桃）《跌跌不休！鳜鱼再跌1元/斤，业内预判：元旦前或再跌1~2元｜海南卓越联合播报㊼》· <a class="plink" href="https://mp.weixin.qq.com/s/2RkMxu5GokBig6gpLPl3zQ" target="_blank" rel="noopener">📄 阅读原文（播报㊼）</a> · 元/斤 · 塘头价 · 正文文字 + 附图逐张核校录入</div>
</div>

'''
S = S.replace(ANCHOR, CARD + ANCHOR, 1)
print("[ok] 腾氏 11-26 ㊼ 新卡插入")

# ---------- 2) 科学养鱼 kexue_web 卡：补真实链接 + 改同源说明 ----------
rep(
    '<div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>科学养鱼正文图片表格（元/公斤）</b>，走 kexue_web 通道，<b>不覆盖科学养鱼 App 截图 OCR 通道（kexue，仍为 11-20）</b>；日期不回写 App OCR 快照。',
    '<div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>科学养鱼正文图片表格（元/公斤）</b>，走 kexue_web 通道；上方「科学养鱼公众号 全国水产品批发价（OCR）」走 kexue 通道，<b>两者同为 11-27 原文同一篇文章的同一 6 市场报价</b>，2026-11-30 15:27 据原文图片逐张核校后把 OCR 通道同步到 11-27，<b>同源同值、不重复计数</b>，两处并列仅保留通道留痕。',
    "kexue_web callout 改同源说明",
)
rep(
    '<div class="legend">来源：微信公众号「科学养鱼」2026-11-27《11月27日最新全国水产品批发价》正文图片表 · '
    '用户截图核校录入（截屏2026-11-30 11.32.01.png，本批未提供原文链接） · 元/公斤</div>',
    '<div class="legend">来源：微信公众号「科学养鱼」2026-11-27 16:30《11月27日最新全国水产品批发价》正文图片表 · '
    '<a class="plink" href="https://mp.weixin.qq.com/s/ABu2XWFsgr-2R3SMSdGRvw" target="_blank" rel="noopener">📄 阅读原文（科学养鱼 11-27）</a> · '
    '用户截图 + 原文报价图片逐张核校录入 · 元/公斤</div>',
    "kexue_web 补真实原文链接",
)
b = balance(S)
bad = {k: v for k, v in b.items() if v[0] != v[1]}
if bad:
    raise SystemExit(f"[FAIL] 标签不配平: {bad}")
for g in GUARDS:
    if g not in S:
        raise SystemExit(f"[FAIL] 守卫缺失: {g}")
open(P, "w", encoding="utf-8").write(S)
print("[ok] 标签配平 / 5 守卫全在")

# ---------- 3) 归档旧 OCR 快照并刷新真源 ----------
shutil.copyfile("wechat_ocr_current.json", "wechat_ocr_prices_20261120.json")
print("[ok] 归档 wechat_ocr_prices_20261120.json")

rows = [
    ("乌鲁木齐北园春果业经营有限责任公司", "500≤条重<750", 120.00),
    ("云南华潮水产品批发市场", "条重≥750", 120.00),
    ("安徽省合肥市周谷堆水产品批发市场", "250≤条重<500", 65.00),
    ("江苏凌家塘市场发展有限公司", "500≤条重<750", 54.00),
    ("江苏省苏州市南环桥农副产品批发市场", "250≤条重<500", 50.50),
    ("攀枝花攀达水产批发市场有限公司", "500≤条重<750", 40.00),
]
data = {"科学养鱼": [
    {"source": "科学养鱼", "article_date": "2026-11-27", "price_date": "2026-11-27",
     "species": "鳜鱼（桂花鱼）", "market": m, "spec": sp, "price": p,
     "unit": "元/千克", "vs": "—", "note": "原文图片 OCR 核校（11-27 期）",
     "vs_header": "涨跌（原文未给）"}
    for m, sp, p in rows
]}
with open("wechat_ocr_current.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=1)
    f.write("\n")
print("[ok] wechat_ocr_current.json → 2026-11-27（鳜鱼 6 市场，无加州鲈条目）")

M = "data_sources_manifest.json"
m = open(M, encoding="utf-8").read()
for old, new, label in [
    ('"tengshi_gui": "2026-11-19"', '"tengshi_gui": "2026-11-26"', "manifest tengshi_gui"),
    ('"kexue": "2026-11-20"', '"kexue": "2026-11-27"', "manifest kexue"),
    ("本期 2026-11-12 为播报㊺", "本期 2026-11-26 为播报㊼", "manifest 源说明"),
]:
    if m.count(old) != 1:
        raise SystemExit(f"[FAIL] {label}: 命中 {m.count(old)} 次")
    m = m.replace(old, new, 1)
open(M, "w", encoding="utf-8").write(m)
print("[ok] manifest 源日期与说明已同步")
print(f"[done] 看板字节 {len(S.encode('utf-8'))}")
