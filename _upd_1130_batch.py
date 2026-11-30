# -*- coding: utf-8 -*-
"""11-30 大批次：14 张新卡 + 腾氏 11-29 同源合并（写入通威 11-27 卡）
锚点唯一已验证；标签配平 + 幂等守卫。"""
import re
from pathlib import Path

P = Path('鳜鱼鲈鱼价格看板.html')
S = P.read_text(encoding='utf-8')

TAGS = ["div","table","thead","tbody","tr","td","th","h3","span","a","b","section","sup","li"]
def balance(x):
    return {t: (len(re.findall(r'<'+t+r'(?=[\s>])', x)), len(re.findall(r'</'+t+r'>', x))) for t in TAGS}

def insert_before(anchor, card, label):
    global S
    n = S.count(anchor)
    if n != 1:
        raise SystemExit(f'[FATAL] 锚点 {label} count={n}')
    S = S.replace(anchor, card + anchor, 1)
    print(f'  [ok] 插入 {label}')

def rep(old, new, label):
    global S
    n = S.count(old)
    if n != 1:
        raise SystemExit(f'[FATAL] 替换 {label} count={n}')
    S = S.replace(old, new, 1)
    print(f'  [ok] 替换 {label}')

def card(head, body):
    return f'<div class="card" style="margin-top:14px">\n  <h3>{head}</h3>\n{body}\n</div>\n\n'

# ============ 守卫串（14 新卡 + 同源合并）============
GUARDS = [
 '🐟 通威农牧 · 一周鱼价行情 2026-11-27',
 '📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-11-30》',
 '📰 2026-11-25 · 水产前沿《加州鲈周报》第 46 期',
 '🌊 2026-11-27 · 淡水渔业 分市场批发价',
 '🐟 11月27日 · 海大农牧 水产一线',
 '预报 📅 渔知识指导 ·《明日水产行情预报 2026-11-29》',
 '🐟 绿色水产技术 · 渔飞鱼《加州鲈每日行情播报》11-30',
 '📰 2026-11-25 · 水产养殖网（强渔）· 加州鲈专题：',
 '🐟 鳜康泰特约 · 全国鳜鱼报价（2026-11-29',
 '预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 11月27日 15:09',
 '🐟 11月28日 · 渔有福水产 鳜鱼塘口报价',
 '🌊 2026-11-27 · 科学养鱼 分市场批发价（鳜鱼',
 '🎬 11月30日 · 视频号「水产养殖服务于老师」全国参考塘口价',
 '🛒 2026.11.30 · 无锡盛阳食品城',
 '腾氏 11-29 同源（一周鱼价行情播报）',
]
LINKS = [
 'YJ2dqS3osoW18Be8Nwtzyg','f49pXYrEozUv7mMiNIZQ7g','IC2ooJxuZVYb5hffE3A--w',
 'o5WvpI5IahmhnLZvjyAC4w','7lWHsJfKEBfnqrdbrFaxMA','YOlnRtZUT-csXipo-CCIcQ',
 'fev_dQ7J2lbGx7GUIjJ1Tw','i1EvEqrIvwByyLPjxMDCrQ','e0xpxAZvuiiEXFXjHLYHZg',
 'ihwgEhJN1EUrFNCFgl81PA','SfLrpecNnRLlNLxwveJS4w','o1taaGFc5g-vWB-l_7sT5Q',
 'SfLrpecNnRLlNLxwveJS4w',
]

# 幂等守卫：全部存在=skip，部分存在=拒绝
present = [g for g in GUARDS if g in S]
if present:
    if len(present) == len(GUARDS):
        print('[SKIP] 全部守卫已存在，本批已注入')
        raise SystemExit(0)
    raise SystemExit(f'[FATAL] 部分守卫存在({len(present)}/{len(GUARDS)})，拒绝重跑: {present}')

before = balance(S)
assert all(a==b for a,b in before.values()), f'注入前标签不平: {before}'

# ============ 卡 1：通威农牧 11-27（含腾氏 11-29 同源合并）============
# species_first 4 列主表，江苏 1 斤 9.5 为 v2 KPI local 锚点
c1 = card(
 '🐟 通威农牧 · 一周鱼价行情 2026-11-27（全国塘口均价 · 鳜鱼环比 -4.3% / 加州鲈 +1.2% · 元/斤）',
 '''<div class="csub">「通威农牧」2026-11-27 20:15 发布《这些水产品供应偏紧，价格逆势上涨！｜一周鱼价行情》，数据来源「通威农发市场一线行情报价组」。<b>本周全国塘口均价：鳜鱼 22.0 元/斤（环比 -4.3%、同比 -13%、周跌 1.0、上周 23.0、去年同期 24.0）、加州鲈 9.9 元/斤（环比 +1.2%、同比 -3%、上周 9.5、去年同期 10.4）</b>。分省：加州鲈广东 1斤上占 9 成统货 9.7、江苏苏州 1斤 9.5、浙江 1斤 9.2（较上周跌 0.6）、四川 1斤 10.5~11；鳜鱼广东肇庆 1.3斤 22（较上周跌 1）。<b>本卡只列鳜鱼 / 加州鲈两类</b>，同篇草鱼、鲫鱼、叉尾鮰、生鱼、黄颡、牛蛙、虾蟹等按约定不录入。</div>
 <table><thead><tr><th>品种</th><th>产区 · 规格</th><th>塘口价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="spec spec-s">全国 · 塘口均价</span></td><td class="price"><b>9.9</b></td><td style="font-size:12px">环比 +1.2%，同比 -3%</td></tr>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="spec spec-s">广东 · 1斤上占9成统货</span></td><td class="price"><b>9.7</b></td><td style="font-size:12px">供需失衡、价格相对稳定</td></tr>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="spec spec-s">江苏苏州 · 1斤</span></td><td class="price"><b>9.5</b></td><td style="font-size:12px">行情低迷、养户出鱼少</td></tr>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="spec spec-s">浙江 · 1斤</span></td><td class="price"><b>9.2</b></td><td style="color:#12a150;font-size:12px">新鱼上市、跌 0.6</td></tr>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="spec spec-s">四川 · 1斤</span></td><td class="price"><b>10.5~11</b></td><td style="font-size:12px">市场流通稳定</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td><span class="spec spec-s">全国 · 塘口均价</span></td><td class="price"><b>22.0</b></td><td style="font-size:12px">环比 -4.3%，同比 -13%</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td><span class="spec spec-s">广东肇庆 · 1.3斤</span></td><td class="price"><b>22</b></td><td style="color:#12a150;font-size:12px">饲料鳜陆续出鱼、跌 1</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>跨期核校 / 口径说明：</b>① 与 11-20 同号同系列周报<b>同口径（全国塘口均价，元/斤）</b>：11-20 鳜 23.0 / 鲈 9.5 与本期「上周」列<b>逐项同值</b>，本期原文逐项标注周涨跌（鳜 -1.0 / 鲈 +0.4），<b>按原文照录、不自行相减、不取区间中值互减</b>。② 本卡为<b>全国 / 分省塘口均价周报</b>，与塘口价（鳜康泰 11-29 江苏标鳜 24、渔有福 11-28）、分市场批发（淡水渔业 11-27、科学养鱼 11-27 元/公斤）、白沙洲批发、盛阳 11-30、视频号 11-30 全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>。③ 江苏苏州 1斤 9.5 为环太湖本地锚点，V2「加州鲈 · 出塘价」KPI 据此更新；加州鲈四川 10.5~11 为原文区间，<b>不取中值冒充实测价</b>。④ <b>同源合并（腾氏 11-29 一周鱼价行情播报）：</b>腾氏水产商务网 2026-11-29 13:06《涨势来袭！牛蛙冲上12元/斤，河蟹暴涨8元/斤、生鱼、黄颡鱼同步走强｜一周鱼价行情播报》原文自述「数据来源：通威农发市场一线行情报价组」；其鳜鱼 22.0（环比 -4.3% / 同比 -13%）、加州鲈 9.9（环比 +1.2% / 同比 -3%）及分省 4 行（粤 9.7 / 苏 9.5 / 浙 9.2 / 川 10.5~11）、肇庆鳜鱼 22 与本卡<b>逐项同值</b>，判为<b>同一份报价的两个发布渠道 / 新一周期间的转载</b>，合并一卡双出处留痕（腾氏 11-29 同源（一周鱼价行情播报）链接见下方 legend），<b>保留原 h3、不重复计数、不作两期比较</b>；两号标题不同但数值口径一致，按数据周期归期。</div>
 <div class="legend">来源：微信公众号「通威农牧」2026-11-27 20:15《这些水产品供应偏紧，价格逆势上涨！｜一周鱼价行情》· <a class="plink" href="https://mp.weixin.qq.com/s/YJ2dqS3osoW18Be8Nwtzyg" target="_blank" rel="noopener">📄 阅读原文（通威 11-27 周报）</a> · 同源双出处：<a class="plink" href="https://mp.weixin.qq.com/s/YW7E_YPYYtSWWAqIz0XiYA" target="_blank" rel="noopener">📄 腾氏 11-29 一周鱼价播报</a> · 元/斤 · 全国塘口均价 · 正文文字核校录入</div>''')
insert_before('🐟 通威农牧 · 一周鱼价行情 2026-11-20', c1, '通威 11-27')

# ============ 卡 2：全国渔业价格 11-30 早报 ============
c2 = card(
 '📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-11-30》（发布 11-29 22:50 · 次日 11/30 周一早报参考价 · 鳜鱼大鱼回涨 29.50 / 小规格续跌 22.25 / 加州鲈 11.80 平）',
 '''<div class="csub">「全国渔业价格」2026-11-29 22:50 发布 11-30 期《渔飞鱼水产行情日报》，原文标注「11月30日 星期一 · 全国水产品行情早报」，通篇为<b>次日（11/30）出鱼参考价与行情预判口径</b>，非 11-30 实测成交。原文自述「<b>白鲢一天跳涨2毛、鳜鱼大鱼回涨、小鱼再跌5毛</b>」：<b>鳜鱼大鱼 29.50 元/斤（回涨 0.25）、小规格 22.25 元/斤（续跌 0.50）</b>、<b>加州鲈产地均价 11.80 元/斤，原文标「平（11/24）」</b>。原文 02 表「鮰鱼 两湖绿谷 500-1000 10.00」为斑点叉尾鮰，<b>非鳜鱼，按红线不录入</b>。</div>
 <table><thead><tr><th>品种</th><th>渠道 · 规格</th><th>11-30 早报参考价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>大鱼（白沙洲 ≥750g）</td><td class="price"><b>29.50</b></td><td style="color:#dc2626;font-size:12px">回涨 +0.25</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>小规格</td><td class="price"><b>22.25</b></td><td style="color:#12a150;font-size:12px">续跌 -0.50</td></tr>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td>产地均价 · 鲜活</td><td class="price"><b>11.80</b></td><td style="font-size:12px">平（11/24 沿用）</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>次日（11-30 周一）早报参考价 / 预判口径</b>（11-29 22:50 发布），与实测成交价、塘口价、视频号全国区间、渔无忧次日预测价<b>多口径并存、禁止互减</b>；<b>参考价 / 预测价与实测成交价禁止互减、不作命中率评价</b>。② 与 11-24 期日报（鳜大鱼 30.25 / 加州鲈 11.80 / 鲈 9.68）为<b>同号隔期</b>：鳜鱼大鱼 30.25→29.50、小规格未给前值，<b>按原文照录、不作两期数值相减、不推断统一涨跌</b>；加州鲈 11.80 同值且原文标「平（11/24）」，为<b>沿用值、不重复计数、不当日新采价</b>。③ 03 段「白沙洲 60.50 元/公斤（＝29.50 元/斤）、宜昌 66.00 元/公斤」为<b>分市场销地价</b>，与塘口价口径不同，<b>不与其他口径互减</b>。④ 原文 02 表「鮰鱼 两湖绿谷 10.00」经截图核校确认为<b>斑点叉尾鮰</b>，非本看板跟踪品种，<b>不录入</b>；白鲢、草鱼、花鲢、黄颡、泥鳅、虾蟹、河蟹等亦按约定不录入。</div>
 <div class="legend">来源：微信公众号「全国渔业价格」2026-11-29 22:50《渔飞鱼水产行情日报（2026年11月30日）》· <a class="plink" href="https://mp.weixin.qq.com/s/f49pXYrEozUv7mMiNIZQ7g" target="_blank" rel="noopener">📄 阅读原文（11-30 早报）</a> · 元/斤 · 次日早报参考价 · 正文 + 截图核校录入</div>''')
insert_before('📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-11-24》', c2, '全国渔业 11-30 早报')

# ============ 卡 3：水产前沿加州鲈周报第46期 ============
c3 = card(
 '📰 2026-11-25 · 水产前沿《加州鲈周报》第 46 期：佛山 1斤上跌破 10 元、江苏吴江跌 1 元（11.18 vs 11.25 · 杰大饲料特约 · 元/斤）',
 '''<div class="csub">「水产前沿」2026-11-25 18:51 发布第 46 期《加州鲈周报》（杰大饲料特约），全国 7 大主产区塘头价对比 11.18 → 11.25：<b>佛山 1斤上 10.2-10.3→9.7-9.8（跌 0.5）、浙江 8成统货 10.5-11→10-10.5（跌 0.5）、江苏 9两上 9.5-10.5→8.5-9.5（跌 1）</b>，河南 1斤上 10.5→10.5 持平（正文另述 1.3 斤以上 10.5-10.8），四川 / 湖南 / 湖北持稳。原文：广东集中出鱼冲击鲈价、外省多地存塘见底、部分产区新鱼上市但规格偏小。</div>
 <table><thead><tr><th>地区</th><th>规格（每尾）</th><th>11.18 塘头价</th><th>11.25 塘头价</th><th>环比</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">广东佛山</span></td><td><span class="spec spec-m">1斤上</span></td><td class="price">10.2-10.3</td><td class="price"><b>9.7-9.8</b></td><td style="color:#12a150;font-weight:600">0.5↓</td></tr>
 <tr><td><span class="tag tag-lu">浙江</span></td><td><span class="spec spec-m">8成统货</span></td><td class="price">10.5-11</td><td class="price"><b>10-10.5</b></td><td style="color:#12a150;font-weight:600">0.5↓</td></tr>
 <tr><td><span class="tag tag-lu">江苏</span></td><td><span class="spec spec-m">9两上</span></td><td class="price">9.5-10.5</td><td class="price"><b>8.5-9.5</b></td><td style="color:#12a150;font-weight:600">1↓</td></tr>
 <tr><td><span class="tag tag-lu">四川</span></td><td><span class="spec spec-m">9两上</span></td><td class="price">10.5</td><td class="price"><b>10.5</b></td><td style="color:#64748b;font-weight:600">→</td></tr>
 <tr><td><span class="tag tag-lu">四川</span></td><td><span class="spec spec-m">1斤上</span></td><td class="price">11</td><td class="price"><b>11</b></td><td style="color:#64748b;font-weight:600">→</td></tr>
 <tr><td><span class="tag tag-lu">湖南</span></td><td><span class="spec spec-m">9两上</span></td><td class="price">10.5</td><td class="price"><b>10.5</b></td><td style="color:#64748b;font-weight:600">→</td></tr>
 <tr><td><span class="tag tag-lu">湖北</span></td><td><span class="spec spec-m">8.5两上</span></td><td class="price">10.5</td><td class="price"><b>10.5</b></td><td style="color:#64748b;font-weight:600">→</td></tr>
 <tr><td><span class="tag tag-lu">河南</span></td><td><span class="spec spec-m">1斤上</span></td><td class="price">10.5</td><td class="price"><b>10.5</b></td><td style="color:#64748b;font-weight:600">→</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本期为<b>水产前沿「加州鲈周报」系列第 46 期</b>（杰大饲料特约，与《特水鱼周报》同号不同系列，专注鲈鱼），与第 45 期卡（11.11→11.18）时间口径不同，<b>不作两期数值相减、不推断统一涨跌</b>；8 两上 / 7 两上 / 6 两上规格本期未给报价，<b>如实留空</b>。② 江苏 9两上 8.5-9.5 与通威 11-27 江苏 1斤 9.5、强渔 11-25 江苏吴江 1斤 9.5 <b>规格 · 时间口径不同，并列照录、不互减</b>。③ 塘头价口径，与盛阳 11-30 批发 25-32（鳜）/ 10-14（鲈）、白沙洲、视频号 11-30 全国区间 8.0-10.5<b>多口径并存、禁止互减</b>。</div>
 <div class="legend">来源：微信公众号「水产前沿」2026-11-25 18:51《再下调！广东集中出鱼冲击鲈价，全国价差拉大｜杰大饲料特约·加州鲈周报2026第46期》· <a class="plink" href="https://mp.weixin.qq.com/s/IC2ooJxuZVYb5hffE3A--w" target="_blank" rel="noopener">📄 阅读原文（第46期）</a> · 元/斤 · 塘头价 · 正文表格核校录入</div>''')
insert_before('📰 11月18日 · 水产前沿《加州鲈周报》第45期', c3, '水产前沿第46期')

print('[info] 前 3 张卡完成，继续后续')

# ============ 卡 4：淡水渔业 11-27 分市场批发价 ============
c4 = card(
 '🌊 2026-11-27 · 淡水渔业 分市场批发价（鳜鱼 8 市场 + 加州鲈 8 市场 · 元/公斤）',
 '''<div class="csub">「淡水渔业」2026-11-27 16:55 发布《11月27日黄颡鱼、鳜鱼、加州鲈、黄鳝、乌鳢、泥鳅、斑点叉尾鮰批发价格》，正文文字表格汇总全国多地主流市场当日报价。<b>鳜鱼 8 市场：上海江杨 100.00（500~750g）最高、北京大红门 72.00 / 福州名成 72.00（≥750g）、中国供销上饶 60.00、湖北白沙洲 59.50（≥750g）/ 57.50（500~750g）/ 46.50（250~500g）、长沙马王堆 53.00</b>；<b>加州鲈 ≥500g：重庆三亚湾 28.50 最高、广州黄沙 26.00、山西太原 24.00、湖州菱湖 23.00（&lt;500g 20.60）、南昌 / 上海江阳 22.00、安徽蚌埠 21.00</b>。黄颡 / 黄鳝 / 乌鳢 / 泥鳅 / 鮰鱼等非目标品种按约定不录入。</div>
 <table><thead><tr><th>鳜鱼 市场</th><th>规格（条重 g）</th><th>11-27 批发价</th><th>备注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-gui">上海江杨</span></td><td><span class="spec spec-s">500~750</span></td><td class="price"><b>100.00 元/公斤</b></td><td style="font-size:12px">本表最高 · 销区口径</td></tr>
 <tr><td><span class="tag tag-gui">北京大红门</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>72.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-gui">福州名成</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>72.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-gui">中国供销上饶</span></td><td><span class="spec spec-s">500~750</span></td><td class="price"><b>60.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-gui">武汉白沙洲</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>59.50 元/公斤</b></td><td style="font-size:12px">同市场分规格见下两行</td></tr>
 <tr><td><span class="tag tag-gui">武汉白沙洲</span></td><td><span class="spec spec-s">500~750</span></td><td class="price"><b>57.50 元/公斤</b></td><td style="font-size:12px">规格价差，不与 ≥750 行互减</td></tr>
 <tr><td><span class="tag tag-gui">长沙马王堆</span></td><td><span class="spec spec-s">500~750</span></td><td class="price"><b>53.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-gui">武汉白沙洲</span></td><td><span class="spec spec-s">250~500</span></td><td class="price"><b>46.50 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 </tbody></table>
 <table style="margin-top:8px"><thead><tr><th>加州鲈 市场</th><th>规格</th><th>11-27 批发价</th><th>备注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">重庆三亚湾</span></td><td><span class="spec spec-s">≥500g</span></td><td class="price"><b>28.50 元/公斤</b></td><td style="font-size:12px">本表最高 · 销区口径</td></tr>
 <tr><td><span class="tag tag-lu">广州黄沙</span></td><td><span class="spec spec-s">≥500g</span></td><td class="price"><b>26.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-lu">山西太原五龙口</span></td><td><span class="spec spec-s">≥500g</span></td><td class="price"><b>24.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-lu">湖州菱湖乌板桥</span></td><td><span class="spec spec-s">≥500g</span></td><td class="price"><b>23.00 元/公斤</b></td><td style="font-size:12px">同市场 &lt;500g 另报 20.60</td></tr>
 <tr><td><span class="tag tag-lu">江西南昌</span></td><td><span class="spec spec-s">≥500g</span></td><td class="price"><b>22.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-lu">上海江阳</span></td><td><span class="spec spec-s">≥500g</span></td><td class="price"><b>22.00 元/公斤</b></td><td style="font-size:12px">与「上海江杨」近似市场名不同，不作同点比较</td></tr>
 <tr><td><span class="tag tag-lu">安徽蚌埠城南</span></td><td><span class="spec spec-s">≥500g</span></td><td class="price"><b>21.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-lu">湖州菱湖乌板桥</span></td><td><span class="spec spec-s">&lt;500g</span></td><td class="price"><b>20.60 元/公斤</b></td><td style="font-size:12px">规格价差，不与 ≥500g 行互减</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>多口径说明：</b>① 市场名近似但不同（上海江阳 vs 上海江杨）、不同规格档（250~500 / 500~750 / ≥750）<b>均不作同点比较、不逐条相减</b>；原文未给涨跌列，<b>不推断涨跌</b>。② 本卡为<b>分市场批发价（元/公斤）</b>，与塘口价（鳜康泰 11-29 / 渔有福 11-28 元/斤）、通威 11-27 全国均价（元/斤）、白沙洲批发、盛阳 11-30、视频号 11-30 全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>。③ 本期鳜鱼 8 市场与科学养鱼 11-27 分市场表<b>同日不同市场集合、不同采集通道</b>，各自照录、不重复计数、不互相订正。</div>
 <div class="legend">来源：微信公众号「淡水渔业」2026-11-27 16:55《11月27日黄颡鱼、鳜鱼、加州鲈…批发价格》· <a class="plink" href="https://mp.weixin.qq.com/s/o5WvpI5IahmhnLZvjyAC4w" target="_blank" rel="noopener">📄 阅读原文（11-27 分市场）</a> · 元/公斤 · 正文文字表格核校录入</div>''')
insert_before('🌊 2026-11-20 · 淡水渔业 分市场批发价', c4, '淡水渔业 11-27')

# ============ 卡 5：海大农牧 11-27 ============
c5 = card(
 '🐟 11月27日 · 海大农牧 水产一线「全球最新塘头价」：加州鲈多产区（湖州统货跌 0.3~0.5 · 元/斤）',
 '''<div class="csub">据「海大农牧 水产一线」2026-11-27 17:36《鱼价行情 | 年底出鱼潮来袭！局部回暖难掩整体承压，多条鱼冰火两重天，后市看什么？11月27日全球最新塘头价》：全国鱼价行情<b>每周五更新</b>，「以下数据及行情分析仅供参考」。正文「主要特种鱼」文字段列加州鲈 / 生鱼 / 黄颡 / 鮰鱼 / 海鲈，<b>本期文字段未列鳜鱼</b>，按红线不臆造鳜鱼条目。加州鲈文字段：浙江湖州平打 1 斤大统货 8.8-9 元/斤（下调 0.3-0.5）、河南万邦 1.3 斤以上 10.3 元/斤、湖北武汉平 1.1 斤以上 9.5 元封顶。</div>
 <table><thead><tr><th>产区</th><th>规格 · 口径</th><th>塘头价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">浙江湖州</span></td><td><span class="spec spec-s">平打 1斤大统货</span></td><td class="price"><b>8.8-9</b></td><td style="color:#12a150;font-size:12px">下调 0.3-0.5、出鱼节奏放缓</td></tr>
 <tr><td><span class="tag tag-lu">河南万邦</span></td><td><span class="spec spec-s">标鱼 1.3斤以上</span></td><td class="price"><b>10.3</b></td><td style="font-size:12px">受外来鲈鱼冲击、再次下滑</td></tr>
 <tr><td><span class="tag tag-lu">湖北武汉</span></td><td><span class="spec spec-s">平 1.1斤以上</span></td><td class="price"><b>9.5</b></td><td style="font-size:12px">本周稳定、以统货为主（封顶价）</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本期正文文字段为<b>塘头发价 / 统货区间描述</b>，与 11-20 同号附图的「11.13→11.20 分规格双日期对照表」<b>口径不同（文字段 vs 表格、统货区间 vs 分规格）</b>，只看方向、不逐条相减。② <b>本期文字段未给鳜鱼条目</b>，如实留空、不以 11-20 鳜鱼佛山 3 点数据沿用填充。③ 加州鲈湖州 8.8-9 / 河南 10.3 / 武汉 9.5 与通威 11-27 分省（苏 9.5 / 浙 9.2）、水产前沿第46期（苏 8.5-9.5 / 浙 10-10.5）、强渔 11-25（吴江 9.5 / 湖州 8.8-9.3）<b>时间 · 规格口径不同，并列照录、不互减</b>；与盛阳 11-30 批发 10-14<b>多口径并存、禁止互减</b>。</div>
 <div class="legend">来源：微信公众号「海大农牧 水产一线」2026-11-27 17:36《鱼价行情 | 年底出鱼潮来袭！…11月27日全球最新塘头价》· <a class="plink" href="https://mp.weixin.qq.com/s/7lWHsJfKEBfnqrdbrFaxMA" target="_blank" rel="noopener">📄 阅读原文（11-27 塘头价）</a> · 元/斤 · 正文文字段核校录入</div>''')
insert_before('🐟 11月20日 · 海大农牧 水产一线', c5, '海大农牧 11-27')

# ============ 卡 6：渔知识指导 11-29 明日预报 ============
c6 = card(
 '预报 📅 渔知识指导 ·《明日水产行情预报 2026-11-29》（发布 11-29 14:38 · 数据基准 11/27-28 · 次日预测口径 · 加州鲈白沙洲 9.75 跌 1.3%）',
 '''<div class="csub">「渔知识指导」2026-11-29 14:38 发布《明日水产行情预报 2026年11月29日》，原文标注「数据基准：11月27-28日 · 覆盖29个品种」，通篇为<b>次日（11/30）预测参考口径</b>，非实测成交。与本看板跟踪品种相关：<b>加州鲈 白沙洲 ≥500g 基准价 9.75 元/斤，明日预测 9.65~9.80（-1.3%）</b>；<b>海鲈 珠海斗门（11/26）13.17 元/斤，明日预测 13.0~13.3（30日持平）</b>。<b>本期原文未给鳜鱼条目，如实留空</b>。生鱼、黄颡、河蟹、虾类等非目标品种按约定不录入。</div>
 <table><thead><tr><th>品种</th><th>渠道 · 规格</th><th>基准价（元/斤）</th><th>明日预测（元/斤）</th><th>方向</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td>白沙洲 ≥500g</td><td class="price"><b>9.75</b></td><td class="price">9.65~9.80</td><td style="color:#12a150;font-size:12px">↓ -1.3%</td></tr>
 <tr><td>海鲈</td><td>珠海斗门（11/26 iFinD）</td><td class="price"><b>13.17</b></td><td class="price">13.0~13.3</td><td style="font-size:12px">→ 30日持平</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>—</td><td class="price">—</td><td class="price">—</td><td style="font-size:12px">本期原文未给，如实留空</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>次日（11/30）预测价 / 参考口径</b>（11-29 14:38 发布，数据基准 11/27-28），与实测成交价、塘口价、分市场批发、白沙洲当日实测、视频号 11-30 全国区间<b>多口径并存、禁止互减</b>；<b>预测价与实测成交价禁止互减、不作命中率评价</b>。② 与渔无忧在线 11-27 预报（次日 11/28）为<b>不同发布号、不同预测日</b>，各自照录、不重复计数、不作两期比较。③ 加州鲈白沙洲 9.75 与 11-24 日报 9.68 为<b>不同数据基准日（11/27 vs 11/16）</b>，按原文照录、不自行相减。④ 原文「菜篮子」指数、水产指数、河蟹 / 虾类 / 草鱼 / 鲫鱼 / 黄颡等品种按约定不录入。</div>
 <div class="legend">来源：微信公众号「渔知识指导」2026-11-29 14:38《明日水产行情预报 2026年11月29日》· <a class="plink" href="https://mp.weixin.qq.com/s/YOlnRtZUT-csXipo-CCIcQ" target="_blank" rel="noopener">📄 阅读原文（11-29 预报）</a> · 元/斤 · 次日预测口径 · 正文表格核校录入</div>''')
insert_before('预报 📅 渔知识指导 ·《明日水产行情预报 2026-11-22》', c6, '渔知识 11-29 预报')

print('[info] 卡 4-6 完成，继续')

# ============ 卡 7：绿色水产技术 11-30 ============
c7 = card(
 '🐟 绿色水产技术 · 渔飞鱼《加州鲈每日行情播报》11-30（佛山 / 湖州 / 成都 三产区 · 三规格周跌 0.1 · 元/斤）',
 '''<div class="csub">「绿色水产技术」2026-11-30 08:19 发布《渔飞鱼水产 鱼虾蟹每日行情报价 2026年11月30日》，【加州鲈·今日重点】：<b>广东佛山 1斤上 9.7 元/斤（周跌 0.1）、浙江湖州 9.2 元/斤（周跌 0.1）、四川成都 10.2 元/斤（周跌 0.1）</b>；冷空气持续稳水改底，够规格鱼分批出塘、防小瓜虫。<b>本期原文加州鲈段未给鳜鱼条目，如实留空</b>。</div>
 <table><thead><tr><th>产区</th><th>规格</th><th>今日价（元/斤）</th><th>周涨跌</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">广东佛山</span></td><td><span class="spec spec-s">1斤上</span></td><td class="price"><b>9.7</b></td><td style="color:#12a150;font-size:12px">周跌 0.1</td></tr>
 <tr><td><span class="tag tag-lu">浙江湖州</span></td><td><span class="spec spec-s">—</span></td><td class="price"><b>9.2</b></td><td style="color:#12a150;font-size:12px">周跌 0.1</td></tr>
 <tr><td><span class="tag tag-lu">四川成都</span></td><td><span class="spec spec-s">—</span></td><td class="price"><b>10.2</b></td><td style="color:#12a150;font-size:12px">周跌 0.1</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>—</td><td class="price">—</td><td style="font-size:12px">本期原文未给，如实留空</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>每日行情播报（元/斤）</b>，佛山 9.7 与水产前沿第46期佛山 1斤上 9.7-9.8、通威 11-27 广东统货 9.7 <b>数值接近但发布号 · 口径不同，并列照录、不互减</b>。② 原文「周跌 0.1」为原文自述，<b>按原文照录、不自行与前值相减</b>；湖州 / 成都规格原文未细分，如实留空规格栏。③ 与塘口价、分市场批发、白沙洲、盛阳 11-30、视频号 11-30 全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>。④ 原文白鲢花鲢、罗氏沼虾、对虾、河蟹等非目标品种按约定不录入。</div>
 <div class="legend">来源：微信公众号「绿色水产技术」2026-11-30 08:19《渔飞鱼水产 鱼虾蟹每日行情报价 2026年11月30日》· <a class="plink" href="https://mp.weixin.qq.com/s/fev_dQ7J2lbGx7GUIjJ1Tw" target="_blank" rel="noopener">📄 阅读原文（11-30 加州鲈）</a> · 元/斤 · 正文文字段核校录入</div>''')
insert_before('🐟 绿色水产技术 · 渔飞鱼《加州鲈每日行情播报》11-22', c7, '绿色水产 11-30')

# ============ 卡 8：强渔 11-25 加州鲈专题 ============
c8 = card(
 '📰 2026-11-25 · 水产养殖网（强渔）· 加州鲈专题：多地跌破 9 元/斤、江苏吴江再跌 0.5（塘口价 · 元/斤）',
 '''<div class="csub">「水产养殖网」2026-11-25 16:55 发布强渔《加州鲈多地跌破9元/斤，养户清塘回款压力陡增！节前行情能指望吗？》，分析文含主产区塘口报价：广东 8两上 9~10、1斤上 10.3，珠海金湾 1斤 8.8 / 1.3斤 9.1；福建漳州 0.8~1.5斤 10.8（跌 0.5）、龙岩 8两/9两上 10~11 稳；<b>江苏吴江 1斤约 9.5（较上周再跌 0.5）</b>、<b>浙江湖州平打 9两~1斤统货 8.8~9.3（下调 0.5~0.8）</b>；湖南 8两 10、湖北武汉平 1.1斤以上 9.5 / 大鱼 1.4斤以上 10.5；四川 1斤 10.5~11、河南 1.3斤以上 10.5~10.8。<b>本期原文无鳜鱼塘口段，如实留空</b>。</div>
 <table><thead><tr><th>产区</th><th>规格 · 口径</th><th>塘口价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">广东</span></td><td><span class="spec spec-s">8两上</span></td><td class="price"><b>9~10</b></td><td style="font-size:12px">新口鱼上市</td></tr>
 <tr><td><span class="tag tag-lu">广东</span></td><td><span class="spec spec-s">1斤上</span></td><td class="price"><b>10.3</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-lu">广东珠海金湾</span></td><td><span class="spec spec-s">1斤</span></td><td class="price"><b>8.8</b></td><td style="font-size:12px">大规格靓鱼稀缺、1.3斤 9.1</td></tr>
 <tr><td><span class="tag tag-lu">福建漳州</span></td><td><span class="spec spec-s">0.8~1.5斤</span></td><td class="price"><b>10.8</b></td><td style="color:#12a150;font-size:12px">跌 0.5</td></tr>
 <tr><td><span class="tag tag-lu">江苏吴江</span></td><td><span class="spec spec-s">1斤</span></td><td class="price"><b>9.5</b></td><td style="color:#12a150;font-size:12px">较上周再跌 0.5</td></tr>
 <tr><td><span class="tag tag-lu">浙江湖州</span></td><td><span class="spec spec-s">平打 9两~1斤统货</span></td><td class="price"><b>8.8~9.3</b></td><td style="color:#12a150;font-size:12px">下调 0.5~0.8</td></tr>
 <tr><td><span class="tag tag-lu">湖北武汉</span></td><td><span class="spec spec-s">平 1.1斤以上</span></td><td class="price"><b>9.5</b></td><td style="font-size:12px">大鱼 1.4斤以上 10.5</td></tr>
 <tr><td><span class="tag tag-lu">四川</span></td><td><span class="spec spec-s">1斤</span></td><td class="price"><b>10.5~11</b></td><td style="font-size:12px">全国高位区</td></tr>
 <tr><td><span class="tag tag-lu">河南</span></td><td><span class="spec spec-s">1.3斤以上</span></td><td class="price"><b>10.5~10.8</b></td><td style="font-size:12px">终端消费低迷</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>—</td><td class="price">—</td><td style="font-size:12px">本期原文未给，如实留空</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>加州鲈专题分析文附塘口报价（元/斤）</b>，与同号「特水鱼周报」（11-23）为<b>同号不同系列</b>；江苏吴江 1斤 9.5、浙江湖州统货 8.8~9.3 与海大 11-27（湖州 8.8-9）、水产前沿第46期（苏 8.5-9.5 / 浙 10-10.5）<b>时间 · 规格口径不同，并列照录、不互减</b>。② 原文「跌 0.5 / 下调 0.5~0.8」为原文自述，<b>按原文照录、不自行与前值相减</b>。③ 本卡为塘口价，与分市场批发（淡水渔业 11-27）、盛阳 11-30 批发 10-14、视频号 11-30 全国区间 8.0-10.5、渔无忧次日预测<b>多口径并存、禁止互减</b>。④ <b>本卡不含「特水鱼周报」字样</b>，不会被 v2「加州鲈·出塘价」KPI 候选误选；鳜鱼段原文未给，如实留空。</div>
 <div class="legend">来源：微信公众号「水产养殖网（强渔）」2026-11-25 16:55《加州鲈多地跌破9元/斤，养户清塘回款压力陡增！节前行情能指望吗？》· <a class="plink" href="https://mp.weixin.qq.com/s/i1EvEqrIvwByyLPjxMDCrQ" target="_blank" rel="noopener">📄 阅读原文（11-25 加州鲈专题）</a> · 元/斤 · 正文文字段核校录入</div>''')
insert_before('📰 2026-11-23 · 水产养殖网（强渔）· 特水鱼周报', c8, '强渔 11-25 加州鲈专题')

# ============ 卡 9：鳜康泰 11-29 ============
c9 = card(
 '🐟 鳜康泰特约 · 全国鳜鱼报价（2026-11-29 · 元/斤 · 8 项 · 小鳜 19.5 / 标鳜 22.5、原文自述鳜价持稳）',
 '''<div class="csub">「兴渔派-鳜鱼通」2026-11-29 18:03 发布鳜康泰特约《11月29日鳜鱼价格行情》，原文「11月29日，鳜价持稳」：<b>小鳜（0.8斤以下）19.5、标鳜（0.8~1.5斤）22.5、中鳜（1.5~2斤）18 元/斤</b>；五省标鳜 湖北 24.5、安徽 23、江西 25、湖南 24.5、<b>江苏 24</b>。与 11-23 期（小鳜 20 / 中鳜 19）部分规格数值不同但原文定性「持稳」，<b>按原文照录、不推断统一涨跌</b>。</div>
 <table><thead><tr><th>产区 · 规格</th><th>塘口价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-gui">广东</span> 小鳜（0.8斤以下）</td><td class="price"><b>19.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">广东</span> 标鳜（0.8~1.5斤）</td><td class="price"><b>22.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">广东</span> 中鳜（1.5~2斤）</td><td class="price"><b>18</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">湖北</span> 标鳜</td><td class="price"><b>24.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">安徽</span> 标鳜</td><td class="price"><b>23</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">江西</span> 标鳜</td><td class="price"><b>25</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">湖南</span> 标鳜</td><td class="price"><b>24.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">江苏</span> 标鳜</td><td class="price"><b>24</b></td><td style="font-size:12px">左右 · 离宜兴官林最近的分产区口径</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 与 11-23 期（同号，小鳜 20 / 标鳜 22.5 / 中鳜 19 / 湖北 24.5 / 安徽 23.5 / 江西 25.5 / 湖南 24.5 / 江苏 24）为<b>同号隔期</b>，部分规格数值不同但原文定性「持稳」且未逐项给涨跌，<b>按原文照录、不作两期数值相减、不推断统一涨跌</b>；江苏 24 与上期同值，<b>如实并列、不重复计数</b>。② 与渔有福 11-28（小鳜 20 / 标鳜 22.5 / 中鳜 18 / 江苏 24）为<b>不同发布号、相邻期次</b>，各自照录、不重复计数、不作两期比较。③ 本卡为<b>塘口报价（元/斤）</b>，与通威 11-27 全国均价、水产前沿第46期（塘头价）、分市场批发（淡水渔业 / 科学养鱼 11-27 元/公斤）、盛阳 11-30 批发、视频号 11-30 全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>。</div>
 <div class="legend">来源：微信公众号「兴渔派-鳜鱼通」2026-11-29 18:03《11月29日鳜鱼价格行情丨鳜康泰特约·全国鳜鱼报价》· <a class="plink" href="https://mp.weixin.qq.com/s/e0xpxAZvuiiEXFXjHLYHZg" target="_blank" rel="noopener">📄 阅读原文（鳜康泰 11-29）</a> · 元/斤 · 塘口价 · 正文文字核校录入</div>''')
insert_before('🐟 鳜康泰特约 · 全国鳜鱼报价（2026-11-23', c9, '鳜康泰 11-29')

# ============ 卡 10：渔无忧 11-27 预报 ============
c10 = card(
 '预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 11月27日 15:09 · 次日 11月28日 周六预测口径 · 加州鲈白沙洲 9.88 持平）',
 '''<div class="csub">「渔无忧在线」2026-11-27 15:09 发布《最新水产行情预报》，原文标注「明日节点 周六 · 半日市走货前移」，通篇为<b>次日（11/28）预测参考口径</b>，非实测成交。与本看板跟踪品种相关：<b>加州鲈 白沙洲 ≥500g 基准价 9.88 元/斤，明日预测 9.8~9.9（→ 持平）</b>；<b>加州鲈 佛山产地 12.00 元/斤，明日预测 11.9~12.1（→ 平稳）</b>。原文数据基准 11/26 全国日报 + 11/27 惠农 / 一亩田产地报价。<b>本期原文未给鳜鱼条目，如实留空</b>。</div>
 <table><thead><tr><th>品种</th><th>渠道 · 规格</th><th>基准价（元/斤）</th><th>明日预测（元/斤）</th><th>方向</th></tr></thead><tbody>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td>白沙洲 ≥500g</td><td class="price"><b>9.88</b></td><td class="price">9.8~9.9</td><td style="font-size:12px">→ 持平</td></tr>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td>佛山产地</td><td class="price"><b>12.00</b></td><td class="price">11.9~12.1</td><td style="font-size:12px">→ 平稳</td></tr>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>—</td><td class="price">—</td><td class="price">—</td><td style="font-size:12px">本期原文未给，如实留空</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>次日（11/28 周六）预测价 / 参考口径</b>（11-27 15:09 发布），与实测成交价、塘口价、分市场批发、白沙洲当日实测、视频号 11-30 全国区间<b>多口径并存、禁止互减</b>；<b>预测价与实测成交价禁止互减、不作命中率评价</b>。② 与渔知识指导 11-29 预报（次日 11/30）为<b>不同发布号、不同预测日</b>，各自照录、不重复计数、不作两期比较；与 11-23 期渔无忧预报（次日 11/24）为同号隔期，原文未给鳜鱼条目均如实留空。③ 佛山产地 12.00 与塘口价（强渔 11-25 广东 1斤上 10.3、通威 11-27 广东统货 9.7）<b>渠道口径不同，不互减</b>。④ 原文河蟹、对虾、草鱼、鲫鱼、黄颡等非目标品种按约定不录入。</div>
 <div class="legend">来源：微信公众号「渔无忧在线」2026-11-27 15:09《最新水产行情预报》· <a class="plink" href="https://mp.weixin.qq.com/s/ihwgEhJN1EUrFNCFgl81PA" target="_blank" rel="noopener">📄 阅读原文（11-27 预报）</a> · 元/斤 · 次日预测口径 · 正文表格核校录入</div>''')
insert_before('预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 11月23日 16:05', c10, '渔无忧 11-27')

print('[info] 卡 7-10 完成，继续')

# ============ 卡 11：渔有福 11-28 ============
c11 = card(
 '🐟 11月28日 · 渔有福水产 鳜鱼塘口报价（整体行情平稳 · 8 项 · 元/斤）',
 '''<div class="csub">「渔有福水产」2026-11-28 09:08 发布《11月28日鳜鱼塘口行情》，原文「今日鳜鱼整体行情平稳，各地报价波动不大」：<b>广东小鳜（0.8斤以下）20、标鳜（0.8~1.5斤）22.5、中鳜（1.5~2斤）18</b>；五省标鳜 湖北 24.5、安徽 23.5、江西 25、湖南 24.5、<b>江苏 24</b> 元/斤。原文提示规格分化、江西标鳜领跑、广东标鳜偏低。</div>
 <table><thead><tr><th>产区 · 规格</th><th>塘口价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-gui">广东</span> 小鳜（0.8斤以下）</td><td class="price"><b>20</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">广东</span> 标鳜（0.8~1.5斤）</td><td class="price"><b>22.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">广东</span> 中鳜（1.5~2斤）</td><td class="price"><b>18</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">湖北</span> 标鳜</td><td class="price"><b>24.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">安徽</span> 标鳜</td><td class="price"><b>23.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">江西</span> 标鳜</td><td class="price"><b>25</b></td><td style="font-size:12px">左右 · 领跑</td></tr>
 <tr><td><span class="tag tag-gui">湖南</span> 标鳜</td><td class="price"><b>24.5</b></td><td style="font-size:12px">左右</td></tr>
 <tr><td><span class="tag tag-gui">江苏</span> 标鳜</td><td class="price"><b>24</b></td><td style="font-size:12px">左右 · 离宜兴官林最近的分产区口径</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 与鳜康泰 11-29（小鳜 19.5 / 中鳜 18 / 安徽 23 / 江西 25 / 江苏 24）为<b>不同发布号、相邻期次</b>，8 项多数同值但未标「沿用」，<b>各自照录、如实并列、不重复计数、不作两期比较、不推断涨跌</b>；江苏 24 同值不重复计数。② 与 11-24 期（同号，小鳜 20 / 标鳜 22.5 / 中鳜 19 / 江西 25.5 / 江苏 24）为同号隔期，原文定性「整体行情平稳」未逐项给涨跌，<b>按原文照录、不作两期数值相减</b>。③ 本卡为<b>塘口报价（元/斤）</b>，与通威 11-27 全国均价、水产前沿第46期、分市场批发（淡水渔业 / 科学养鱼 11-27 元/公斤）、盛阳 11-30 批发、视频号 11-30 全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>。</div>
 <div class="legend">来源：微信公众号「渔有福水产」2026-11-28 09:08《11月28日鳜鱼塘口行情｜多产区价格持稳，标鳜价差清晰》· <a class="plink" href="https://mp.weixin.qq.com/s/SfLrpecNnRLlNLxwveJS4w" target="_blank" rel="noopener">📄 阅读原文（渔有福 11-28）</a> · 元/斤 · 塘口价 · 正文文字核校录入</div>''')
insert_before('🐟 11月24日 · 渔有福水产 鳜鱼塘口报价', c11, '渔有福 11-28')

# ============ 卡 12：科学养鱼 11-27 分市场批发价 ============
c12 = card(
 '🌊 2026-11-27 · 科学养鱼 分市场批发价（鳜鱼 6 市场 · 元/公斤 · 正文图片表格核校）',
 '''<div class="csub">「科学养鱼」2026-11-27 发布全国水产品批发价正文图片表，用户截图逐张核校（仅录入鳜鱼 / 加州鲈 / 鲈鱼目标品种）。<b>鳜鱼（桂花鱼）6 市场：乌鲁木齐北园春 120.00（500~750g）、云南华潮 120.00（≥750g）、安徽合肥周谷堆 65.00（250~500g）、江苏凌家塘 54.00（500~750g）、苏州南环桥 50.50（250~500g）、攀枝花攀达 40.00（500~750g）</b>，单位元/公斤、日期均标 11月27日。<b>本期无加州鲈 / 鲈鱼段，如实留空</b>；同表团头鲂、黄颡鱼等非目标品种按约定不录入。</div>
 <table><thead><tr><th>鳜鱼 市场</th><th>规格（条重 g）</th><th>11-27 批发价</th><th>备注</th></tr></thead><tbody>
 <tr><td><span class="tag tag-gui">乌鲁木齐北园春</span></td><td><span class="spec spec-s">500~750</span></td><td class="price"><b>120.00 元/公斤</b></td><td style="font-size:12px">远端销区 · 跨区价差须过滤</td></tr>
 <tr><td><span class="tag tag-gui">云南华潮</span></td><td><span class="spec spec-s">≥750</span></td><td class="price"><b>120.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-gui">安徽合肥周谷堆</span></td><td><span class="spec spec-s">250~500</span></td><td class="price"><b>65.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 <tr><td><span class="tag tag-gui">江苏凌家塘</span></td><td><span class="spec spec-s">500~750</span></td><td class="price"><b>54.00 元/公斤</b></td><td style="font-size:12px">江苏本地销区口径</td></tr>
 <tr><td><span class="tag tag-gui">苏州南环桥</span></td><td><span class="spec spec-s">250~500</span></td><td class="price"><b>50.50 元/公斤</b></td><td style="font-size:12px">江苏本地销区口径</td></tr>
 <tr><td><span class="tag tag-gui">攀枝花攀达</span></td><td><span class="spec spec-s">500~750</span></td><td class="price"><b>40.00 元/公斤</b></td><td style="font-size:12px">—</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>科学养鱼正文图片表格（元/公斤）</b>，走 kexue_web 通道，<b>不覆盖科学养鱼 App 截图 OCR 通道（kexue，仍为 11-20）</b>；日期不回写 App OCR 快照。② 与淡水渔业 11-27 分市场卡<b>同日不同市场集合、不同采集通道</b>，仅江苏凌家塘 54.00 与合肥周谷堆 65.00 数值接近（不同规格档需核对），其余市场不重叠，<b>各自照录、不重复计数、不互相订正、不逐条相减</b>。③ 不同规格档（250~500 / 500~750 / ≥750）<b>不作同点比较</b>；原文未给涨跌列，<b>不推断涨跌</b>。④ 本卡为分市场批发价，与塘口价（鳜康泰 11-29 / 渔有福 11-28 元/斤）、通威 11-27 全国均价、盛阳 11-30、视频号 11-30、渔无忧次日预测<b>多口径并存、禁止互减</b>。</div>
 <div class="legend">来源：微信公众号「科学养鱼」2026-11-27《11月27日最新全国水产品批发价》正文图片表 · <a class="plink" href="https://mp.weixin.qq.com/s/o1taaGFc5g-vWB-l_7sT5Q" target="_blank" rel="noopener">📄 参考原文（科学养鱼，正文图核校）</a> · 元/公斤 · 用户截图逐张核校录入</div>''')
insert_before('🌊 2026-11-23 · 科学养鱼 分市场批发价', c12, '科学养鱼 11-27')

# ============ 卡 13：视频号服务于老师 11-30 ============
c13 = card(
 '🎬 11月30日 · 视频号「水产养殖服务于老师」全国参考塘口价（封面 2026.11.30 · 鳜鱼 19~24 / 加州鲈 8.0~10.5 / 鲈鱼 6.5~9.2 · 元/斤）',
 '''<div class="csub">视频号「水产养殖服务于老师」2026-11-30 发布《2026.11.30全国鱼价 涨跌一目了然》，封面日期 11月30日，正文自述「2026年11月30日全国鱼价（塘头价），行情仅做参考，具体以塘口现场议价为准」。<b>鳜鱼 1斤上 19~24 元/斤（基本持平）、加州鲈 1斤上 8.0~10.5 元/斤（基本持平）、鲈鱼 1.5斤上 6.5~9.2 元/斤（基本持平）</b>。仅录入鳜鱼 / 加州鲈 / 鲈鱼三行，其余生鱼、黄颡、青鱼、花鲢、罗非鱼、草鱼、鲫鱼、鳊鱼、鲤鱼、白鲢等按约定不录入。</div>
 <table><thead><tr><th>品种</th><th>规格</th><th>全国参考价（元/斤）</th><th>原文涨跌</th></tr></thead><tbody>
 <tr><td><span class="tag tag-gui">鳜鱼</span></td><td><span class="spec spec-s">1斤上</span></td><td class="price"><b>19~24</b></td><td style="font-size:12px">基本持平</td></tr>
 <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="spec spec-s">1斤上</span></td><td class="price"><b>8.0~10.5</b></td><td style="font-size:12px">基本持平</td></tr>
 <tr><td>鲈鱼</td><td><span class="spec spec-s">1.5斤上</span></td><td class="price"><b>6.5~9.2</b></td><td style="font-size:12px">基本持平</td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>视频号全国参考塘口区间（元/斤）</b>，按封面归期 11-30，<b>不推断具体采集日</b>；与 11-23 期为隔期，原文均标「基本持平」，<b>按原文照录、不作两期数值相减</b>。② 全国区间为跨产区汇总，与单一产区塘口价（鳜康泰 11-29 江苏标鳜 24、渔有福 11-28 江苏 24）、全国均价（通威 11-27 鳜 22 / 鲈 9.9）、分市场批发（淡水渔业 / 科学养鱼 11-27 元/公斤）、本地批发（盛阳 11-30 鳜 25-32 / 鲈 10-14）、次日预测（渔无忧 / 渔知识）<b>多口径并存、禁止互减</b>，只看方向不看绝对值。③ 原文「行情仅做参考，具体以塘口现场议价为准」如实留痕；区间端点不取中值冒充实测价。</div>
 <div class="legend">来源：视频号「水产养殖服务于老师」2026-11-30《2026.11.30全国鱼价 涨跌一目了然》· 用户截图核校录入 · 元/斤 · 全国参考塘口价</div>''')
insert_before('🎬 11月23日 · 视频号「水产养殖服务于老师」全国参考塘口价', c13, '视频号 11-30')

# ============ 卡 14：盛阳 11-30 ============
c14 = card(
 '🛒 2026.11.30 · 无锡盛阳食品城 水产类批发价（鳜鱼 25~32 / 鲈鱼 10~14 元/斤 · 当日均价）',
 '''<div class="csub">「无锡盛阳食品城」2026-11-30 水产类批发价表（当日均价、仅供参考）。<b>鳜鱼（桂鱼）25~32 元/斤、鲈鱼 10~14 元/斤</b>。本期鳜鱼栏<b>有报价</b>（与 11-23 期鳜鱼栏空白不同，11-23 的 25~32 实为「翘嘴」行，不误录）。仅录入鳜鱼 / 鲈鱼两行，其余白鱼、鲫鱼、白鲢、草鱼、花鲢、鳊鱼、青鱼、鲴鱼、虾蟹、甲鱼等非目标品种按约定不录入。</div>
 <table><thead><tr><th>品种</th><th>口径</th><th>批发价（元/斤）</th></tr></thead><tbody>
 <tr><td><span class="tag tag-gui">鳜鱼（桂鱼）</span></td><td>当日均价 · 仅供参考</td><td class="price"><b>25~32</b></td></tr>
 <tr><td><span class="tag tag-lu">鲈鱼</span></td><td>当日均价 · 仅供参考</td><td class="price"><b>10~14</b></td></tr>
 </tbody></table>
 <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本期鳜鱼 25~32 为<b>本地批发市场当日均价（元/斤）</b>，与 11-22 期 25~30 为同号隔期但未标沿用，<b>按原文照录、不作两期数值相减、不推断涨跌</b>；11-23 期鳜鱼栏为空白，本期恢复报价，<b>不以旧值沿用填充</b>。② 本卡本地批发价与塘口价（鳜康泰 11-29 江苏标鳜 24 / 渔有福 11-28 江苏 24）、全国均价（通威 11-27 鳜 22 / 鲈 9.9）、分市场批发（淡水渔业 / 科学养鱼 11-27 元/公斤）、视频号 11-30 全国区间 19~24 / 8.0~10.5、次日预测<b>多口径并存、禁止互减</b>。③ 原文区间端点不取中值冒充实测价。</div>
 <div class="legend">来源：无锡盛阳食品城 2026-11-30 水产类批发价表（当日均价、仅供参考）· 用户截图逐行核校录入 · 元/斤</div>''')
insert_before('🛒 2026.11.23 · 无锡盛阳食品城', c14, '盛阳 11-30')

print('[info] 卡 11-14 完成，开始 chip 替换')

# ============ chip 来源清单日期串更新 ============
CHIP_SUBS = [
 ('11-23日报/11-24早报）', '11-23日报/11-24早报/11-30早报）', '全国渔业 11-30'),
 ('播报11-22）', '播报11-22/11-30）', '渔飞鱼播报 11-30'),
 ('11-16/11-20）+ 通威农牧批发价', '11-16/11-20/11-27）+ 通威农牧批发价', '淡水渔业 chip 11-27'),
 ('11-19/11-20/11-21/11-23）+ 阿洁聊水产', '11-19/11-20/11-21/11-23/11-30）+ 阿洁聊水产', '视频号于老师 11-30'),
 ('11-18 加州鲈专题 / 11-23 特水鱼周报）', '11-18 加州鲈专题 / 11-23 特水鱼周报 / 11-25 加州鲈专题）', '强渔 11-25'),
 ('11-23 第40期）+ 鳜鲈前沿', '11-23 第40期）+ 鳜鲈前沿', '（占位跳过）'),
 ('11-23塘口/11-24塘口）', '11-23塘口/11-24塘口/11-28塘口）', '渔有福 11-28'),
 ('11-19/11-22/11-23）+ 腾氏一周', '11-19/11-22/11-23/11-29）+ 腾氏一周', '鳜康泰 11-29'),
 ('11-16 ㊺ / 11-23 ㊻）+ 海大农牧', '11-16 ㊺ / 11-23 ㊻）+ 海大农牧', '（占位跳过）'),
 ('11-20 鳜鲈双表）+ 盛阳食品城', '11-20 鳜鲈双表 / 11-27 加州鲈）+ 盛阳食品城', '海大 11-27'),
 ('11.22/11.23批发）+ 加州鲈周报', '11.22/11.23/11.30批发）+ 加州鲈周报', '盛阳 11-30'),
 ('第45期（11-18）/ 第36期（11-20 同源双渠道）', '第45期（11-18）/ 第46期（11-25）/ 第36期（11-20 同源双渠道）', '加州鲈周报 46'),
 ('11-16/11-20/11-23 独立期，次日预测口径）+ 科学养鱼', '11-16/11-20/11-23/11-27 独立期，次日预测口径）+ 科学养鱼', '渔无忧 11-27'),
 ('11-20App截图·OCR通道/11-23正文图）', '11-20App截图·OCR通道/11-23正文图/11-27正文图）', '科学养鱼 11-27'),
 ('11-13/11-20 塘口均价）+ 渔知识指导日报', '11-13/11-20/11-27 塘口均价）+ 渔知识指导日报', '通威 11-27 chip'),
 ('11-13/11-17/11-22预报）+ 渔飞鱼水产·明日预报', '11-13/11-17/11-22/11-29预报）+ 渔飞鱼水产·明日预报', '渔知识 11-29'),
]
for old, new, label in CHIP_SUBS:
    if old == new:
        continue
    rep(old, new, f'chip {label}')

# ============ 收尾：配平 + 写出 ============
after = balance(S)
bad = {t:v for t,v in after.items() if v[0]!=v[1]}
if bad:
    raise SystemExit(f'[FATAL] 注入后标签不平: {bad}')
for g in GUARDS:
    if g not in S:
        raise SystemExit(f'[FATAL] 守卫缺失: {g}')
P.write_text(S, encoding='utf-8')
print(f'[ok] 14 张卡注入完成，字节 {len(S.encode("utf-8"))}，标签全配平，守卫 {len(GUARDS)} 全在')
