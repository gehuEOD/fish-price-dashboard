#!/usr/bin/env python3
"""12-01 批次：5 个新链接全部为有效新期次，插入 5 张新卡。

核校判定：
1. iBWQ_oXU… 渔无忧在线 12-01 15:34 预报（次日 12/2 预测口径）
   → 加州鲈白沙洲 9.50→9.40-9.65 ↑+2.7%、<500g 9.00、赣榆产地 12.25、
     眉山东坡 15.00、一亩田 12.20；原文无鳜鱼条目，如实留空。
2. dGvTyf8T… 强渔 11-30 16:54 周报
   → 鳜鱼 6 档（广东鱼仔鳜 21-24 / 饲料鳜 17-21、江苏标鱼 25.5、
     安徽 23、湖南 24.5、湖北 24.5）+ 加州鲈 8 档（江苏 8.5-9.5 等）。
3. zFg2gcbs… 全国渔业价格 11-30 18:00 发 12-01 早报
   → 本期表格无鳜鱼行（如实留空）、加州鲈产地均价 11.80「平（11/24）」沿用；
     与 11-30 期不同期，不重复计数。
4. o_JKWC7O… 腾氏看上上报价㊼ 11-30 20:11
   → 加州鲈广东 1斤上 9.3、9成 9.2-9.3、6-7成 9、4-5成 8.5；
     环太湖平 9两 0.9 元/两（另一口径）、平打 1.2斤 ≤9.5；
     华容 9（-0.5）、武汉 9.5 持平、成都 10.5-11 持平；原文无鳜鱼。
5. Td_2AEMMo… 科学养鱼 12-01 16:30 图片表
   → 08 号鳜鱼（桂花鱼）7 市场（北京大红门 72 / 兰州 68 / 凌家塘 54 /
     华潮 90 / 周谷堆 65 / 黄沙 56 / 马王堆 53，元/千克）；
     14 号花鲈为海水鲈、非加州鲈，不录入。走 kexue_web 通道，
     不动 kexue（App OCR 仍 11-27）。
"""
import json
import re

P = "鳜鱼鲈鱼价格看板.html"
S = open(P, encoding="utf-8").read()
TAGS = ["div", "table", "thead", "tbody", "tr", "td", "th", "h3",
        "span", "a", "b", "section", "sup", "li"]
GUARDS = [
    "预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 12月1日 15:34",
    "📰 2026-11-30 · 水产养殖网（强渔）· 特水鱼周报",
    "📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-12-01》",
    "🔥 11月30日 · 腾氏水产商务网「高端水产 · 看上上报价㊼」",
    "🌊 2026-12-01 · 科学养鱼 分市场批发价",
    "iBWQ_oXUnzOWATSnur3mYw",
    "dGvTyf8TTWPGcIQwIC2JUA",
    "zFg2gcbsIEZSORT4NoZU5Q",
    "o_JKWC7OE6ixJR9sjx7s_g",
    "Td_2AEMMo-owJAYYWmC2qQ",
]


def balance(x):
    return {t: (len(re.findall(r"<" + t + r"(?=[\s>])", x)),
                len(re.findall(r"</" + t + r">", x))) for t in TAGS}


def insert_before(anchor, card, label):
    global S
    n = S.count(anchor)
    if n != 1:
        raise SystemExit(f"[FAIL] {label}: 锚点命中 {n} 次，应为 1")
    S = S.replace(anchor, card + anchor, 1)
    print(f"[ok] {label} 插入")


# ---------- 1) 渔无忧在线 12-01 15:34 预报（次日 12/2 预测） ----------
A1 = ('<div class="card" style="margin-top:14px">\n'
      '  <h3>预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 11月27日')
C1 = '''<div class="card" style="margin-top:14px">
  <h3>预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 12月1日 15:34 · 次日 12/2 周三预测口径 · 加州鲈白沙洲 9.50 反弹 +2.7% · 原文无鳜鱼条目）</h3>
  <div class="csub">「渔无忧在线」2026-12-01 15:34 发布《最新水产行情预报》，原文标注「明日节点 周三 · 周中走货」，通篇为<b>次日（12/2）预测参考口径</b>，非实测成交。与本看板跟踪品种相关：原文核心要点称<b>加州鲈单日反弹 2.7%</b>——白沙洲鲈鱼 ≥500g 由 18.50 回升至 19.00 元/公斤（÷2＝<b>9.50 元/斤</b>），<b>明日预测 9.40-9.65（↑ 反弹）</b>；<500g 由 17.50 升至 18.00 元/公斤（＝<b>9.00 元/斤</b>），明日 8.95-9.15。<b>连云港赣榆产地 12.25 元/斤（持平，预测 12.1-12.4）</b>、眉山东坡 15.00（持平）、一亩田鲈鱼综合均价 12.20（持平，预测 12.1-12.3）。原文强调「销区反弹属技术修复、产区未跟涨」。<b>本期原文 29 品种表与五个重点品种均未给鳜鱼条目，如实留空</b>。</div>
  <table><thead><tr><th>品种</th><th>渠道 · 规格</th><th>基准价（元/斤）</th><th>明日预测（元/斤）</th><th>原文标注</th></tr></thead><tbody>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>白沙洲 ≥500g</td><td class="price"><b>9.50</b></td><td class="price">9.40-9.65</td><td style="color:#dc2626;font-size:12px">↑ +2.7% 反弹（19.00 元/公斤 ÷2）</td></tr>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>白沙洲 &lt;500g</td><td class="price"><b>9.00</b></td><td class="price">8.95-9.15</td><td style="color:#dc2626;font-size:12px">↑ 跟涨（18.00 元/公斤 ÷2）</td></tr>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>连云港赣榆产地</td><td class="price"><b>12.25</b></td><td class="price">12.1-12.4</td><td style="font-size:12px">→ 持平 · 产区未跟涨</td></tr>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>眉山东坡</td><td class="price"><b>15.00</b></td><td class="price">—</td><td style="font-size:12px">→ 持平（原文核心要点）</td></tr>
  <tr><td><span class="tag tag-lu">鲈鱼</span></td><td>一亩田综合均价</td><td class="price"><b>12.20</b></td><td class="price">12.1-12.3</td><td style="font-size:12px">→ 持平</td></tr>
  <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>—</td><td class="price">—</td><td class="price">—</td><td style="font-size:12px">本期原文未给，如实留空</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>次日（12/2 周三）预测价 / 参考口径</b>（12-01 15:34 发布），与实测成交价、塘口价、分市场批发、视频号全国区间<b>多口径并存、禁止互减</b>；<b>预测价与实测成交价禁止互减、不作命中率评价</b>。② 同为「白沙洲鲈鱼 ≥500g」，本卡基准 9.50 为原文 19.00 元/公斤 ÷2 换算并对比 11/29 的 18.50（原文自述 +2.7%），与全国渔业 12-01 早报速览的 9.50「涨 0.13」<b>各自照录原文涨跌词，不互减、不统一涨跌口径</b>。③ 赣榆产地 12.25、眉山 15.00、一亩田 12.20 与白沙洲 9.50 为<b>不同渠道 · 不同规格口径</b>，原文明确指出「与赣榆鲜活 12.25 元/斤不可直接比价」，照录不互减。④ 本期原文<b>未给鳜鱼条目</b>，按红线如实留空、不推算；河蟹、对虾、黄颡、草鱼、白鲢等非目标品种按约定不录入。⑤ 与渔知识指导 11-29 预报、渔无忧 11-27 预报为<b>不同预测日 / 隔期</b>，隔期并列、不作两期比较。</div>
  <div class="legend">来源：微信公众号「渔无忧在线」2026-12-01 15:34《最新水产行情预报》· <a class="plink" href="https://mp.weixin.qq.com/s/iBWQ_oXUnzOWATSnur3mYw" target="_blank" rel="noopener">📄 阅读原文（12-01 预报）</a> · 元/斤 · 次日预测口径 · 正文核校录入</div>
</div>

'''
insert_before(A1, C1, "渔无忧 12-01 预报")

# ---------- 2) 强渔 11-30 16:54 周报（双 tbody：鳜鱼 + 加州鲈） ----------
A2 = ('<div class="card" style="margin-top:14px">\n'
      '  <h3>📰 2026-11-25 · 水产养殖网（强渔）')
C2 = '''<div class="card" style="margin-top:14px">
  <h3>📰 2026-11-30 · 水产养殖网（强渔）· 特水鱼周报：鳜鱼低探 17 元、加州鲈逼近成本线（塘口价 · 元/斤）</h3>
  <div class="csub">「水产养殖网 / 强渔」2026-11-30 16:54 发布周报。原文自述<b>鳜鱼跌幅明显</b>：广东新鱼集中上市，饲料鳜低位报 17 元/斤，江苏等地蟹塘套养鳜鱼陆续起捕分流市场；<b>加州鲈多地同步下行 0.5-1 元/斤</b>，部分塘口跌穿成本线，广东秋新鱼集中上市、终端走货偏慢。本看板只跟踪鳜鱼 / 加州鲈两段，黑鱼、黄颡、鮰鱼、麦鲮鱼等按约定不录入。原文注「<b>受规格卖相等因素影响较大，仅供参考</b>」。</div>
  <table><thead><tr><th>鳜鱼 产区</th><th>规格</th><th>11-30 塘口价（元/斤）</th><th>原文要点</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">广东</span></td><td><span class="spec spec-s">鱼仔鳜</span></td><td class="price"><b>21-24</b></td><td style="font-size:12px">新鱼集中上市</td></tr>
        <tr><td><span class="tag tag-gui">广东</span></td><td><span class="spec spec-s">饲料鳜</span></td><td class="price"><b>17-21</b></td><td style="font-size:12px">低位 17，条形好可到 20</td></tr>
        <tr><td><span class="tag tag-gui">江苏</span></td><td><span class="spec spec-s">标鱼</span></td><td class="price"><b>25.5</b></td><td style="font-size:12px">蟹塘套养陆续起捕</td></tr>
        <tr><td><span class="tag tag-gui">安徽</span></td><td><span class="spec spec-s">标鱼</span></td><td class="price"><b>23</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td><span class="tag tag-gui">湖南</span></td><td><span class="spec spec-s">标鱼</span></td><td class="price"><b>24.5</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td><span class="tag tag-gui">湖北</span></td><td><span class="spec spec-s">标鱼</span></td><td class="price"><b>24.5</b></td><td style="font-size:12px">按原文照录</td></tr>
  </tbody></table>
  <table><thead><tr><th>加州鲈 产区</th><th>规格</th><th>11-30 塘口价（元/斤）</th><th>原文要点</th></tr></thead><tbody>
        <tr><td><span class="tag tag-lu">广东佛山</span></td><td><span class="spec spec-s">8 两起</span></td><td class="price"><b>9.5</b></td><td style="font-size:12px">秋新鱼集中上市、稳中有跌</td></tr>
        <tr><td><span class="tag tag-lu">广东佛山</span></td><td><span class="spec spec-s">1 斤以上</span></td><td class="price"><b>9.7</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td><span class="tag tag-lu">四川成都</span></td><td><span class="spec spec-s">1 斤起</span></td><td class="price"><b>10.5-11</b></td><td style="font-size:12px">全国高位区</td></tr>
        <tr><td><span class="tag tag-lu">湖北</span></td><td><span class="spec spec-s">9 两起</span></td><td class="price"><b>10</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td><span class="tag tag-lu">湖南华容</span></td><td><span class="spec spec-s">8 两起</span></td><td class="price"><b>9.5</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td><span class="tag tag-lu">河南郑州</span></td><td><span class="spec spec-s">1 斤起</span></td><td class="price"><b>10.3</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td><span class="tag tag-lu">江苏</span></td><td><span class="spec spec-s">1 斤起</span></td><td class="price"><b>8.5-9.5</b></td><td style="font-size:12px">同步下行 0.5-1；离官林最近的分产区口径</td></tr>
        <tr><td><span class="tag tag-lu">浙江湖州</span></td><td><span class="spec spec-s">统货</span></td><td class="price"><b>9.5</b></td><td style="font-size:12px">按原文照录</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>分产区塘口价（元/斤）</b>，与通威 11-27 全国均价、水产前沿第 46 期、海大 11-27 塘头、白沙洲分市场批发、盛阳 11-30 本地批发、视频号 11-30 全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>。② 原文「鳜鱼跌幅明显」「加州鲈同步下行 0.5-1 元」为<b>定性区间描述</b>，<b>按原文照录，不自行与前值相减、不推断逐项涨跌</b>；与 11-23 强渔周报（鳜鱼广东鱼仔鳜 22.5-23、饲料鳜 19-20、江苏标鱼见前卡）为<b>同号隔期周报</b>，样本不同、不逐条相减。③ 江苏标鱼 25.5 与鳜康泰 11-29 / 渔有福 11-28 / 腾氏㊼ 11-26 江苏 24 为<b>不同发布号 · 不同基准期 · 不同规格表述</b>，并列照录、不重复计数、不推断涨跌。④ 江苏 1斤起 8.5-9.5 与通威 11-27 苏州 1斤 9.5、水产前沿第 46 期苏 8.5-9.5 为<b>区间与单点、不同来源口径</b>，不可互减。⑤ 鳜鱼「元/公斤 → 元/斤」、加州鲈「元/两」等均<b>不折算、不互减</b>；原文无「元/两」报价段。</div>
  <div class="legend">来源：微信公众号「水产养殖网（强渔）」2026-11-30 16:54《消费收紧！鳜鱼低探17元，加州鲈逼近成本线…》· <a class="plink" href="https://mp.weixin.qq.com/s/dGvTyf8TTWPGcIQwIC2JUA" target="_blank" rel="noopener">📄 阅读原文（强渔 11-30 周报）</a> · 元/斤 · 塘口价 · 正文核校录入</div>
</div>

'''
insert_before(A2, C2, "强渔 11-30 周报")

# ---------- 3) 全国渔业价格 12-01 早报 ----------
A3 = ('<div class="card" style="margin-top:14px">\n'
      '  <h3>📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-11-30》')
C3 = '''<div class="card" style="margin-top:14px">
  <h3>📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-12-01》（发布 11-30 18:00 · 次日 12/1 周一早报参考价 · 本期表格无鳜鱼行 · 加州鲈 11.80「平（11/24）」沿用）</h3>
<div class="csub">「全国渔业价格」2026-11-30 18:00 发布 12-01 期《渔飞鱼水产行情日报》，原文标注「12月1日 星期二 · 全国水产品行情早报」，通篇为<b>次日（12/1）出鱼参考价与行情预判口径</b>，非 12-01 实测成交。本期 02 表<b>无鳜鱼行</b>，如实留空；<b>加州鲈产地均价 11.80 元/斤，原文标「平（11/24）」</b>，为沿用值、非当日新采价。原文 02 速览「鲈鱼 9.50 涨 0.13」对应白沙洲 ≥500g，与渔无忧 12-01 预报基准同值，但本期 02 表未列鲈鱼行，按原文位置照录于说明、不补进表格。</div>
 <table><thead><tr><th>品种</th><th>渠道 · 规格</th><th>12-01 早报参考价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td>产地均价 · 鲜活</td><td class="price"><b>11.80</b></td><td style="font-size:12px">平（11/24 沿用）</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>—</td><td class="price">—</td><td style="font-size:12px">本期 02 表未列，如实留空</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>次日（12/1 周二）早报参考价 / 预判口径</b>（11-30 18:00 发布），与实测成交价、塘口价、视频号全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>；<b>参考价 / 预测价与实测成交价禁止互减、不作命中率评价</b>。② 与 11-30 期日报（发布 11-29 22:50，鳜鱼大鱼 29.50 / 加州鲈 11.80 平（11/24））为<b>同号连续不同期</b>：本期表格<b>无鳜鱼行</b>，<b>不沿用上期鳜鱼值填空</b>；加州鲈 11.80 同值且原文仍标「平（11/24）」，为<b>沿用值、不重复计数、不当日新采价</b>，两期并列、不作两期比较。③ 速览「鲈鱼 9.50 涨 0.13」为原文白沙洲 ≥500g 口径，本期 02 表未列该行，<b>按原文位置照录，不补造表格行</b>；与渔无忧 12-01 预报白沙洲 9.50「↑ +2.7%」<b>各自照录原文涨跌词、不互减、不统一涨跌口径</b>。④ 原文「鮰鱼 两湖绿谷 500-1000 9.90（-0.10）」为斑点叉尾鮰，<b>非鳜鱼，按红线不录入</b>；河蟹、黄颡、白鲢、草鱼、虾类等非目标品种按约定不录入。</div>
 <div class="legend">来源：微信公众号「全国渔业价格」2026-11-30 18:00《渔飞鱼水产行情日报（2026年12月1日）》· <a class="plink" href="https://mp.weixin.qq.com/s/zFg2gcbsIEZSORT4NoZU5Q" target="_blank" rel="noopener">📄 阅读原文（12-01 早报）</a> · 元/斤 · 次日早报参考价 · 正文核校录入</div>
</div>

'''
insert_before(A3, C3, "全国渔业 12-01 早报")

# ---------- 4) 腾氏看上上报价㊼ 11-30 20:11 ----------
A4 = ('<div class="card" style="margin-top:14px">\n'
      '  <h3>🔥 11月23日 · 腾氏水产商务网「高端水产 · 看上上报价㊻」')
C4 = '''<div class="card" style="margin-top:14px">
  <h3>🔥 11月30日 · 腾氏水产商务网「高端水产 · 看上上报价㊼」：广东 1 斤上 9.3、多地跌 0.5（元/斤）</h3>
  <div class="csub">「腾氏水产商务网」2026-11-30 20:11 发布看上上报价第 47 期（加州鲈塘口专题；与 11-23 ㊻ 期为<b>连续期次</b>）。<b>广东 1 斤上 9.3、9 成 1 斤上 9.2-9.3、6-7 成 1 斤上 9、4-5 成 1 斤上最多 8.5</b>（要求条形好，按鱼头 / 大鱼比例发价）；流通商称「按现在价出鱼基本都是亏本」，年底清塘付饲料款、外省鱼多、消费疲软。<b>环太湖平 9 两打样价 0.9 元/两左右、平打 1.2 斤实际成交不超过 9.5</b>（按鱼头大小 / 条形 / 均重定价）。<b>湖南华容 9 两起 9（较上周跌 0.5）、湖北武汉 9 两上 9.5 持平、四川成都 1 斤上 10.5-11 持平</b>。本卡为加州鲈塘口专题，<b>无鳜鱼条目，如实留空</b>。</div>
  <table><thead><tr><th>加州鲈 产区</th><th>规格</th><th>11-30 塘口价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
        <tr><td><span class="tag tag-lu">广东</span></td><td><span class="spec spec-s">1 斤上</span></td><td class="price"><b>9.3</b></td><td style="font-size:12px">标题：再跌 0.5 元/斤</td></tr>
        <tr><td><span class="tag tag-lu">广东</span></td><td><span class="spec spec-s">9 成 1 斤上</span></td><td class="price"><b>9.2-9.3</b></td><td style="font-size:12px">按条形 / 鱼头发价</td></tr>
        <tr><td><span class="tag tag-lu">广东</span></td><td><span class="spec spec-s">6-7 成 1 斤上</span></td><td class="price"><b>9</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td><span class="tag tag-lu">广东</span></td><td><span class="spec spec-s">4-5 成 1 斤上</span></td><td class="price"><b>8.5</b></td><td style="font-size:12px">最多开到，要求条形好</td></tr>
        <tr><td><span class="tag tag-lu">环太湖</span></td><td><span class="spec spec-s">平 9 两打样</span></td><td class="price">—</td><td style="font-size:12px">原文「0.9 元/两」，另一口径不折算不互减</td></tr>
        <tr><td><span class="tag tag-lu">环太湖</span></td><td><span class="spec spec-s">平打 1.2 斤</span></td><td class="price"><b>≤9.5</b></td><td style="font-size:12px">原文「实际成交价也不超过 9.5」</td></tr>
        <tr><td><span class="tag tag-lu">湖南华容</span></td><td><span class="spec spec-s">9 两起抓</span></td><td class="price"><b>9</b></td><td style="color:#12a150;font-size:12px">较上周跌 0.5</td></tr>
        <tr><td><span class="tag tag-lu">湖北武汉</span></td><td><span class="spec spec-s">9 两上起抓</span></td><td class="price"><b>9.5</b></td><td style="font-size:12px">与上周持平</td></tr>
        <tr><td><span class="tag tag-lu">四川成都</span></td><td><span class="spec spec-s">1 斤上</span></td><td class="price"><b>10.5-11</b></td><td style="font-size:12px">与上周持平</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>加州鲈塘口价（元/斤）</b>，与强渔 11-30（江苏 1 斤起 8.5-9.5）、水产前沿第 46 期、通威 11-27 全国均价、白沙洲批发、盛阳 11-30 本地批发、渔无忧次日预测<b>渠道 · 规格 · 时间三重不同，多口径并存、禁止互减</b>。② 环太湖「打样价 0.9 元/两」与「平打 1.2 斤 ≤9.5 元/斤」为同一产区并列的两种口径，<b>主表只记元/斤上限，元/两照录于说明，不折算、不互减</b>。③ 与 11-23 ㊻ 期（广东 1 斤上 9.7-9.8、华容 / 武汉 9.5、成都 10.5-11）为<b>连续期次</b>：本期广东 1 斤上 9.3、华容 9（原文标跌 0.5），<b>按原文照录本期数值与原文涨跌，不自行相减、不推断统一涨跌</b>。④ 「看上上报价」与「腾氏一周鱼价播报（通威同源）」「海南卓越联合播报」为三个不同内容系列，分源登记、不混算。⑤ 原文无鳜鱼条目，如实留空。</div>
  <div class="legend">来源：微信公众号「腾氏水产商务网」2026-11-30 20:11《广东鲈鱼再跌0.5元/斤…｜高端水产·看上上报价㊼》· <a class="plink" href="https://mp.weixin.qq.com/s/o_JKWC7OE6ixJR9sjx7s_g" target="_blank" rel="noopener">📄 阅读原文（看上上报价㊼ 11-30）</a> · 元/斤 · 塘口价，受条形均重影响仅供参考 · 正文核校录入</div>
</div>

'''
insert_before(A4, C4, "看上上报价㊼ 11-30")

# ---------- 5) 科学养鱼 12-01 16:30 图片表 ----------
A5 = ('<div class="card" style="margin-top:14px">\n'
      '  <h3>🌊 2026-11-27 · 科学养鱼 分市场批发价')
C5 = '''<div class="card" style="margin-top:14px">
  <h3>🌊 2026-12-01 · 科学养鱼 分市场批发价（鳜鱼 7 市场 · 元/千克 · 正文图片表格核校）</h3>
  <div class="csub">「科学养鱼」2026-12-01 16:30 发布《12月1日最新全国水产品批发市场价格》，报价表<b>全部以图片形式嵌在正文</b>（淡水鱼类 / 海水鱼类 / 甲壳类 · <b>元/千克</b>）。逐张下载核校 25 张正文图：<b>仅 08 号为鳜鱼（桂花鱼）7 行</b>——北京大红门 72.00（条重≥750）、甘肃兰州绿色食品市场 68.00（≥750）、江苏凌家塘 54.00（500≤条重&lt;750）、云南华潮 90.00（≥750）、安徽合肥周谷堆 65.00（250≤条重&lt;500）、广州黄沙 56.00（≥750）、长沙马王堆 53.00（500≤条重&lt;750）；<b>14 号「花鲈」为海水鲈、非加州鲈 / 非本看板跟踪口径，不录入</b>；<b>本期未见加州鲈段，如实留空</b>。原文日期均标 12月1日、未给涨跌说明，只列本期绝对值与规格标注。</div>
  <table><thead><tr><th>鳜鱼 市场（原文全称）</th><th>规格（条重 g）</th><th>12-01 批发价（元/千克）</th><th>备注</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">北京大红门京深海鲜批发市场有限公司</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>72.00</b></td><td style="font-size:12px">原文照录</td></tr>
        <tr><td><span class="tag tag-gui">甘肃省兰州市绿色食品市场</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>68.00</b></td><td style="font-size:12px">原文照录</td></tr>
        <tr><td><span class="tag tag-gui">江苏凌家塘市场发展有限公司</span></td><td><span class="spec spec-s">500≤条重&lt;750</span></td><td class="price"><b>54.00</b></td><td style="font-size:12px">本看板本地销区锚点 · 与 11-27 同值</td></tr>
        <tr><td><span class="tag tag-gui">云南华潮水产品批发市场</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>90.00</b></td><td style="font-size:12px">远端销区 · 跨区价差须过滤</td></tr>
        <tr><td><span class="tag tag-gui">安徽省合肥市周谷堆水产品批发市场</span></td><td><span class="spec spec-s">250≤条重&lt;500</span></td><td class="price"><b>65.00</b></td><td style="font-size:12px">与 11-27 同值同规格</td></tr>
        <tr><td><span class="tag tag-gui">广州黄沙水产品交易市场有限公司</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>56.00</b></td><td style="font-size:12px">本期新增市场</td></tr>
        <tr><td><span class="tag tag-gui">长沙马王堆农产品股份有限公司海鲜水产批发市场</span></td><td><span class="spec spec-s">500≤条重&lt;750</span></td><td class="price"><b>53.00</b></td><td style="font-size:12px">本期新增市场</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>科学养鱼正文图片表格（元/千克）</b>，走 kexue_web 通道；上方 11-27 卡走同一通道为<b>同号隔期</b>，App 截图 OCR 通道（kexue）仍停在 11-27 快照，<b>本批未给 OCR 指令、不回写该通道</b>。② 11-27 与 12-01 两期<b>市场样本不同</b>：11-27 为乌鲁木齐北园春 / 云南华潮 / 合肥周谷堆 / 江苏凌家塘 / 苏州南环桥 / 攀枝花攀达 6 市场，本期为北京大红门 / 兰州 / 凌家塘 / 华潮 / 周谷堆 / 黄沙 / 马王堆 7 市场；仅凌家塘 54.00、周谷堆 65.00、华潮规格档可对齐，<b>同值照录、不重复计数、不逐条相减</b>。③ 不同规格档（250≤条重&lt;500 / 500≤条重&lt;750 / ≥750）<b>不作同点比较</b>；原文未给涨跌列，<b>不推断涨跌</b>。④ 本卡为分市场批发价，与塘口价（鳜康泰 11-29 / 强渔 11-30）、通威 11-27 全国均价、盛阳 11-30、视频号 11-30、渔无忧次日预测<b>多口径并存、禁止互减</b>。⑤ 14 号「花鲈」为海水鲈、非加州鲈，按红线不录入；本期未见加州鲈段，如实留空。</div>
  <div class="legend">来源：微信公众号「科学养鱼」2026-12-01 16:30《12月1日最新全国水产品批发市场价格》正文图片表 · <a class="plink" href="https://mp.weixin.qq.com/s/Td_2AEMMo-owJAYYWmC2qQ" target="_blank" rel="noopener">📄 阅读原文（科学养鱼 12-01）</a> · 原文报价图片逐张核校录入 · 元/千克</div>
</div>

'''
insert_before(A5, C5, "科学养鱼 12-01 图片表")

# ---------- manifest 日期更新 ----------
MP = "data_sources_manifest.json"
m = json.load(open(MP, encoding="utf-8"))
updates = {
    "yuwuyou": "2026-12-01",     # 渔无忧在线 12-01 15:34 预报
    "qiangyu": "2026-11-30",     # 强渔 11-30 16:54 周报
    "minjian": "2026-12-01",     # 全国渔业价格 12-01 早报
    "tengshi_kanss": "2026-11-30",  # 看上上报价㊼ 11-30
    "kexue_web": "2026-12-01",   # 科学养鱼正文图片表 12-01（kexue OCR 不动）
}
for k, v in updates.items():
    old = m["manual_dates"].get(k)
    if old == v:
        print(f"[skip] manifest {k} 已为 {v}")
        continue
    m["manual_dates"][k] = v
    print(f"[ok] manifest {k}: {old} -> {v}")
json.dump(m, open(MP, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("[ok] manifest 写入")

# ---------- 校验 ----------
b = balance(S)
bad = {k: v for k, v in b.items() if v[0] != v[1]}
if bad:
    raise SystemExit(f"[FAIL] 标签不配平: {bad}")
for g in GUARDS:
    if g not in S:
        raise SystemExit(f"[FAIL] 守卫缺失: {g}")
open(P, "w", encoding="utf-8").write(S)
print(f"[ok] 标签配平 / {len(GUARDS)} 守卫全在 / 字节 {len(S.encode('utf-8'))}")
