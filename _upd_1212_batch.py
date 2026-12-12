#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-12 大批次插卡：16 张新卡 + manifest 日期 + 手工 chip 串 + 守卫校验。"""
import re, json

P = '鳜鱼鲈鱼价格看板.html'
S = open(P, encoding='utf-8').read()

def insert_before(anchor, card, label):
    global S
    n = S.count(anchor)
    if n != 1:
        raise SystemExit(f'[ERR] 锚点异常 {label}: count={n}')
    S = S.replace(anchor, card + anchor, 1)
    print('[ok] 插入', label)

def rep(old, new, label):
    global S
    n = S.count(old)
    if n != 1:
        raise SystemExit(f'[ERR] 替换串异常 {label}: count={n}')
    S = S.replace(old, new, 1)
    print('[ok] 替换', label)

# ---- 锚点 ----
A_TENG = '<div class="card" style="margin-top:14px">\n  <h3>🐟 腾氏水产 · 鳜鱼塘头价（2026-11-26'
A_MINJ = '<div class="card" style="margin-top:14px">\n  <h3>📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-11-30》'
A_QIANG = '<div class="card" style="margin-top:14px">\n  <h3>📰 2026-11-30 · 水产养殖网（强渔）'
A_YUWU = '<div class="card" style="margin-top:14px">\n  <h3>预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 12月1日'
A_SHENG = '<div class="card" style="margin-top:14px">\n  <h3>🛒 2026.11.30 · 无锡盛阳食品城'
A_KEXUE_WEB = '<div class="card" style="margin-top:14px">\n  <h3>🌊 2026-12-01 · 科学养鱼 分市场批发价'
A_GUI = '<div class="card" style="margin-top:14px">\n  <h3>🐟 11月28日 · 渔有福水产 鳜鱼塘口报价'
A_HAINONG = '<div class="card" style="margin-top:14px">\n  <h3>🐟 11月27日 · 海大农牧 水产一线「全球最新塘头价」'
A_LING = '<div class="card" style="margin-top:14px">\n  <h3>📰 2026-11-23 · 水产前沿 · 特水鱼周报'
A_QIANLU = '<div class="card" style="margin-top:14px">\n  <h3>📰 2026-11-25 · 水产前沿《加州鲈周报》第 46 期'
A_DANSHUI = '<div class="card" style="margin-top:14px">\n  <h3>🌊 2026-11-27 · 淡水渔业 分市场批发价'
A_VIDEO = '<div class="card" style="margin-top:14px">\n  <h3>🎬 11月30日 · 视频号「水产养殖服务于老师」全国参考塘口价'

for k,a in [('teng',A_TENG),('minj',A_MINJ),('qiang',A_QIANG),('yuwu',A_YUWU),
            ('sheng',A_SHENG),('kexue_web',A_KEXUE_WEB),('gui',A_GUI),('hainong',A_HAINONG),
            ('ling',A_LING),('qianlu',A_QIANLU),('danshui',A_DANSHUI),('video',A_VIDEO)]:
    n=S.count(a)
    print('anchor',k,n)
    if n!=1: raise SystemExit(f'[ERR] 锚点 {k} count={n}')

# ============ 1. 腾氏㊾ 12-10 鳜鱼塘头价 ============
c_teng = '''<div class="card" style="margin-top:14px">
  <h3>🐟 腾氏水产 · 鳜鱼塘头价（2026-12-10 · 海南卓越联合播报㊾ · 广东 4~5 成中鳜涨 1、湖北/广西标鳜跌 1、江苏/湖南跌 0.5）</h3>
  <div class="csub">据「腾氏水产商务网」2026-12-10 17:23（郑思桃）《广东鳜鱼最高涨1元/斤！流通商却"开一塘亏一塘"，涨价难掩寒意｜海南卓越联合播报㊾》：<b>广东鳜鱼行情普涨 1 元/斤，湖北、广西标鳜下跌 1 元/斤，湖南标鳜小幅回落 0.5 元/斤，江苏标鳜保持平稳</b>。正文分产区文字与「各地区鳜鱼塘头价」表逐项核校；<b>江苏标鳜 24 元/斤（较上周 ↓0.5）</b>为离宜兴官林最近的分产区口径。原文「元旦前后或明显反弹」属后市预判，<b>不作为价格数据录入</b>；本篇无加州鲈条目，如实留空。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>12.10 塘口价（元/斤）</th></tr></thead><tbody>
        <tr><td>广东</td><td>1成中鳜、2成小鳜（鱼仔鳜）</td><td class="price"><b>21.5</b></td></tr>
        <tr><td>广东</td><td>1成中鳜、1成小鳜（鱼仔鳜）</td><td class="price"><b>22</b></td></tr>
        <tr><td>广东</td><td>1成小鳜、2成中鳜（鱼仔鳜）</td><td class="price"><b>21.5</b></td></tr>
        <tr><td>广东</td><td>3成中鳜（鱼仔鳜）</td><td class="price"><b>21</b></td></tr>
        <tr><td>广东</td><td>4~5成中鳜（鱼仔鳜）</td><td class="price"><b>20</b></td></tr>
        <tr><td>湖北</td><td>标鳜</td><td class="price"><b>24.5~25</b></td></tr>
        <tr><td><span class="tag tag-gui">江苏</span></td><td>标鳜</td><td class="price"><b>24</b></td></tr>
        <tr><td>湖南</td><td>标鳜</td><td class="price"><b>24</b></td></tr>
        <tr><td>广西</td><td>标鳜</td><td class="price"><b>24</b></td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:12px"><b>跨期核校 / 口径说明：</b>① 原文周环比逐项照录：广东 1成中+2成小 21.5（原文标跌）、1成中+1成小 22（原文标跌）、3成中 21（原文标跌）、4~5成中 20（原文标 <b>↑1</b>）；湖北 24.5~25（原文标 ↓1）、江苏 24（原文标 ↓0.5）、湖南 24（原文标微跌 0.5）、广西 24（原文标 ↓1）。正文「广东鳜鱼行情普涨 1 元/斤」为总量级描述，与表中分项涨跌并存，<b>按原文照录、不自行相减、不取区间中值互减</b>。② 与 11-26「㊼」为同号同系列隔期周报，样本与基准期不同，<b>不逐条相减</b>；江苏 24 与鳜康泰 12-11 江苏 23.5 不同值，<b>不重复计数、不推断涨跌</b>。③ 广东按鱼仔鳜成数分档，与「标鳜 0.8~1.5 斤」规格口径不同，<b>不可直接比较</b>。④ 本卡为<b>周报塘头价（元/斤）</b>，与分市场批发（淡水渔业 / 科学养鱼 / 凌家塘 元/公斤）、鳜鱼周报 49 期、渔飞鱼次日参考价、盛阳批发<b>多口径并存、禁止互减</b>；原文「元旦前后反弹」属预测，不与实测互减。附图另含广告 / 二维码，逐张核校后弃用。</div>
  <div class="legend">来源：微信公众号「腾氏水产商务网」2026-12-10 17:23（郑思桃）《广东鳜鱼最高涨1元/斤！流通商却"开一塘亏一塘"，涨价难掩寒意｜海南卓越联合播报㊾》· <a class="plink" href="https://mp.weixin.qq.com/s/QHgHmxZFBqS5tsHEmTStCw" target="_blank" rel="noopener">📄 阅读原文（播报㊾）</a> · 元/斤 · 塘头价 · 正文文字 + 附图逐张核校录入</div>
</div>

'''
insert_before(A_TENG, c_teng, '腾氏㊾ 12-10 鳜鱼')

# ============ 2. 渔飞鱼董小月 12-12 日报 ============
c_yufeiyu = '''<div class="card" style="margin-top:14px">
  <h3>🐟 渔飞鱼·董小月 ·《全国最新水产行情日报 2026-12-12》（发布 12-12 05:00 · 鳜鱼塘头 4 产区 25~31.5 / 加州鲈 4 产区 10.3~13.5 · 元/斤）</h3>
  <div class="csub">「全国水产价格监测」（原创 董小月）2026-12-12 05:00 发布《渔飞鱼水产行情日报（2026年12月12日）》。原文 02 速览「<b>▼鳜鱼 28.25（偏弱）、鲈鱼 9.55（持平）</b>」为销区/全国参考口径；各品种报价明细给出<b>鳜鱼塘头 4 产区：湖北武汉标鳜 1 斤上 25.4（▼0.2）、广东佛山 1 斤上 31.5（平）、江苏南通统货 26.0（平）、安徽宣城标鳜 25.0（平）</b>；<b>加州鲈塘头：广东佛山 1 斤上 10.3、江苏苏州 9 成以上 12.1、浙江湖州平打 1 斤 13.5、四川成都 1 斤上 11.0（均平）</b>。03 段鳜鱼规格价差为销区（武汉 500-750g 28.25 元/斤），与塘口价口径不同、照录不互减。</div>
  <table><thead><tr><th>品种</th><th>产区</th><th>规格</th><th>12-12 塘口价（元/斤）</th><th>周环比</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>湖北武汉</td><td>标鳜 1 斤上</td><td class="price"><b>25.4</b></td><td style="color:#12a150;font-size:12px">▼0.2</td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>广东佛山</td><td>1 斤上</td><td class="price"><b>31.5</b></td><td style="font-size:12px">平</td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td><span class="tag tag-gui">江苏南通</span></td><td>统货</td><td class="price"><b>26.0</b></td><td style="font-size:12px">平</td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>安徽宣城</td><td>标鳜</td><td class="price"><b>25.0</b></td><td style="font-size:12px">平</td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>广东佛山</td><td>1 斤上</td><td class="price"><b>10.3</b></td><td style="font-size:12px">平</td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="tag tag-lu">江苏苏州</span></td><td>9 成以上</td><td class="price"><b>12.1</b></td><td style="font-size:12px">平</td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>浙江湖州</td><td>平打 1 斤</td><td class="price"><b>13.5</b></td><td style="font-size:12px">平</td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>四川成都</td><td>1 斤上</td><td class="price"><b>11.0</b></td><td style="font-size:12px">平</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘口价（元/斤）</b>，02 速览 28.25 / 9.55 为全国/销区参考口径、03 段为武汉销区，<b>三者多口径并存、禁止互减</b>。② 江苏南通统货 26.0、江苏苏州加州鲈 12.1 为离宜兴官林最近的产区口径，与强渔 12-07 江苏 9 元/斤（1 斤起）规格不同，<b>不直接比较</b>。③ 与「全国渔业价格」12-12 早报为<b>不同发布号、不同口径体系</b>（早报为次日参考价），同值不重复计数。④ 原文「偏弱」「持平」「周环比▼0.2」按各自主语照录，<b>不自行相减、不统一涨跌口径</b>；河蟹、对虾、罗非、黄鳝等非目标品种按约定不录入。</div>
  <div class="legend">来源：微信公众号「全国水产价格监测」2026-12-12 05:00（董小月）《渔飞鱼水产行情日报（2026年12月12日）》· <a class="plink" href="https://mp.weixin.qq.com/s/BPBCzjA0T7omn95QSnbxAA" target="_blank" rel="noopener">📄 阅读原文（渔飞鱼 12-12 日报）</a> · 元/斤 · 塘口价 · 正文核校录入</div>
</div>

'''
insert_before(A_MINJ, c_yufeiyu, '渔飞鱼董小月 12-12 日报')

# ============ 3. 凌家塘 11/29~12/5 周报 ============
c_ling = '''<div class="card" style="margin-top:14px">
  <h3>🏪 江苏凌家塘市场 · 一周价格行情（2026/11/29~12/5 · 桂鱼约 27 / 鲈鱼约 12 元/斤 · 元/斤）</h3>
  <div class="csub">「江苏凌家塘市场」2026-12-05 15:24 发布《江苏凌家塘市场一周价格行情（2026/11/29~2026/12/5）》。水产类「特种水产：价格略跌」段：<b>桂鱼约 27 元/斤、鲈鱼约 12 元/斤</b>（原文未细分桂鱼/鲈鱼具体规格，按原文照录）。本看板只跟踪鳜鱼（桂鱼）/ 鲈鱼两项，蔬菜、果品、虾蟹、海鲜、荤食、粮副等按约定不录入。</div>
  <table><thead><tr><th>品种</th><th>口径</th><th>本周参考价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">桂鱼（鳜鱼）</span></td><td>水产类 · 特种水产</td><td class="price"><b>约 27</b></td><td style="color:#12a150;font-size:12px">价格略跌</td></tr>
        <tr><td>鲈鱼</td><td>水产类 · 特种水产</td><td class="price"><b>约 12</b></td><td style="color:#12a150;font-size:12px">价格略跌</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>批发市场一周参考价（元/斤）</b>，数据基准为 11/29~12/5 一周；与塘口价（腾氏㊾ 12-10 江苏 24、鳜康泰 12-11 江苏 23.5）、分市场批发（科学养鱼 12-11 凌家塘 53 元/公斤 ≈ 26.5 元/斤、淡水渔业 12-11 凌家塘 53）、全国参考价<b>多口径并存、禁止互减</b>。② 本周桂鱼约 27 与科学养鱼 12-11 凌家塘 53 元/公斤（合 26.5 元/斤）<b>口径/日期不同</b>，数值接近但各自照录、不重复计数、不推断涨跌。③ 原文「价格略跌」为本周整体定性，未逐项给涨跌值，<b>按原文照录、不自行相减</b>；「约」为非精确报价，主表保留原文修饰语。</div>
  <div class="legend">来源：微信公众号「江苏凌家塘市场」2026-12-05 15:24《江苏凌家塘市场一周价格行情（2026/11/29~2026/12/5）》· <a class="plink" href="https://mp.weixin.qq.com/s/6mqgD7iwhf9Krs3MKPWnFg" target="_blank" rel="noopener">📄 阅读原文（凌家塘周报）</a> · 元/斤 · 批发参考价 · 正文核校录入</div>
</div>

'''
insert_before(A_LING, c_ling, '凌家塘周报')

# ============ 4. 鳜鲈前沿加州鲈 39 期 12-11 ============
c_lu39 = '''<div class="card" style="margin-top:14px">
  <h3>📰 鳜鲈前沿 ·《加州鲈周报》2026 第 39 期（12-11 刊 · 佛山 8 两上 9.1 / 1 斤上 9.3 · 江苏吴江 8-9 · 元/斤）</h3>
  <div class="csub">「鳜鲈前沿」2026-12-11 16:44 发布《再跌最高0.5元/斤！广东周末备货带动走量｜加州鲈周报2026第39期》。表为 <b>12.4 → 12.11 全国 7 大产区塘头价对比（元/斤）</b>：广东佛山 8 两上 <b>9.1（↓0.2）</b>、1 斤上 <b>9.3（↓0.2）</b>；浙江湖州 8 成统货 9-9.5（→）、<b>江苏吴江 9 两上 8-9（→）</b>；四川成都 9 两上 10.5（→）、湖南华容 9 两上 9.5-10（↓0.5）、湖北武汉 8.5 两上 9-9.5（↓0.5）、河南郑州 1 斤上 10（→）。原文「统货开价 8.8-9」等为行情描述，按 callout 照录；本篇无鳜鱼条目，如实留空。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>12.11 塘头价（元/斤）</th><th>环比（原文）</th></tr></thead><tbody>
        <tr><td>广东佛山</td><td>8 两上</td><td class="price"><b>9.1</b></td><td style="color:#12a150;font-size:12px">0.2↓</td></tr>
        <tr><td>广东佛山</td><td>1 斤上</td><td class="price"><b>9.3</b></td><td style="color:#12a150;font-size:12px">0.2↓</td></tr>
        <tr><td>浙江湖州</td><td>8 成统货</td><td class="price"><b>9-9.5</b></td><td style="font-size:12px">→</td></tr>
        <tr><td><span class="tag tag-lu">江苏吴江</span></td><td>9 两上</td><td class="price"><b>8-9</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>四川成都</td><td>9 两上</td><td class="price"><b>10.5</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>湖南华容</td><td>9 两上</td><td class="price"><b>9.5-10</b></td><td style="color:#12a150;font-size:12px">0.5↓</td></tr>
        <tr><td>湖北武汉</td><td>8.5 两上</td><td class="price"><b>9-9.5</b></td><td style="color:#12a150;font-size:12px">0.5↓</td></tr>
        <tr><td>河南郑州</td><td>1 斤上</td><td class="price"><b>10</b></td><td style="font-size:12px">→</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘头价周报（元/斤）</b>，原文 12.4 → 12.11 双日期对照 + 环比列，逐项按原文照录（佛山 8 两上 9.3→9.1 标 ↓0.2、1 斤上 9.5→9.3 ↓0.2；华容 10→9.5-10 标 ↓0.5；武汉 9.5→9-9.5 标 ↓0.5；其余原文标 →），<b>不自行相减、不取区间中值互减</b>。② 江苏吴江 9 两上 8-9 为离宜兴官林最近的产区口径，与强渔 12-07 江苏 1 斤起 9 元/斤、强渔 12-09 江苏苏州 1 斤 9.5 规格不同，<b>各自照录、不重复计数</b>。③ 与鳜鲈前沿 38 期（12-04）为同号同系列隔期，样本/基准不同，不逐条相减。④ 与渔飞鱼 12-12 加州鲈（佛山 10.3、苏州 12.1）、强渔加州鲈专题、渔无忧次日预测<b>多口径并存、禁止互减</b>。</div>
  <div class="legend">来源：微信公众号「鳜鲈前沿」2026-12-11 16:44《再跌最高0.5元/斤！广东周末备货带动走量｜加州鲈周报2026第39期》· <a class="plink" href="https://mp.weixin.qq.com/s/YHwSgEwc9K1vEWG4P2b1dg" target="_blank" rel="noopener">📄 阅读原文（加州鲈周报 39 期）</a> · 元/斤 · 塘头价 · 正文表格核校录入</div>
</div>

'''
insert_before(A_QIANLU, c_lu39, '加州鲈周报 39 期')

# ============ 5. 鳜鲈前沿鳜鱼 49 期 12-09 ============
c_gui49 = '''<div class="card" style="margin-top:14px">
  <h3>📰 鳜鲈前沿 ·《鳜鱼周报》2026 第 49 期（12-09 刊 · 佛山 3 成中鳜 19 / 江苏标鳜 24 / 广西标鳜 24 · 元/斤）</h3>
  <div class="csub">「鳜鲈前沿」2026-12-09 14:58 发布《广东鳜回暖最高1元/斤！冷库走量回升｜鳜鱼周报2026第49期》。表为 <b>12.3 → 12.9 各地区鳜鱼塘头（参考）价（元/斤）</b>：广东佛山 3 成中鳜 <b>19（↑0.5）</b>、2 成中鳜 <b>20（↑0.5）</b>、1 成中+1 成小 <b>21（↑0.5-1）</b>、2 成小鳜 <b>20（↑0.5）</b>、3 成小鳜 <b>18（↑0.5）</b>；<b>江苏标鳜 24（→）</b>、湖南 23.5（↓0.5）、湖北 24-25（→）、江西 25（→）、广西 24（↓1）、安徽 22-24（→）。原文「饵料鱼土鲮 4.7 / 麦鲮 4」为饵料价格、非本看板品种，按约定不录入；本篇无加州鲈条目，如实留空。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>12.9 塘头价（元/斤）</th><th>环比（原文）</th></tr></thead><tbody>
        <tr><td>广东佛山</td><td>3 成中鳜</td><td class="price"><b>19</b></td><td style="color:#dc2626;font-size:12px">0.5↑</td></tr>
        <tr><td>广东佛山</td><td>2 成中鳜</td><td class="price"><b>20</b></td><td style="color:#dc2626;font-size:12px">0.5↑</td></tr>
        <tr><td>广东佛山</td><td>1 成中鳜 / 1 成小鳜</td><td class="price"><b>21</b></td><td style="color:#dc2626;font-size:12px">0.5-1↑</td></tr>
        <tr><td>广东佛山</td><td>2 成小鳜</td><td class="price"><b>20</b></td><td style="color:#dc2626;font-size:12px">0.5↑</td></tr>
        <tr><td>广东佛山</td><td>3 成小鳜</td><td class="price"><b>18</b></td><td style="color:#dc2626;font-size:12px">0.5↑</td></tr>
        <tr><td><span class="tag tag-gui">江苏</span></td><td>标鳜</td><td class="price"><b>24</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>湖南</td><td>标鳜</td><td class="price"><b>23.5</b></td><td style="color:#12a150;font-size:12px">0.5↓</td></tr>
        <tr><td>湖北</td><td>标鳜</td><td class="price"><b>24-25</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>江西</td><td>标鳜</td><td class="price"><b>25</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>广西</td><td>标鳜</td><td class="price"><b>24</b></td><td style="color:#12a150;font-size:12px">1↓</td></tr>
        <tr><td>安徽</td><td>标鳜</td><td class="price"><b>22-24</b></td><td style="font-size:12px">→</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘头参考价（元/斤）</b>，原文 12.3 → 12.9 双日期对照，逐项按原文涨跌列照录，<b>不自行相减、不取区间中值互减</b>。② 江苏标鳜 24 为离宜兴官林最近的产区口径，与腾氏㊾ 12-10 江苏 24、鳜康泰 12-11 江苏 23.5 为不同发布号/口径，<b>同值不重复计数、不推断涨跌</b>。③ 与鳜鲈前沿鳜鱼周报其它期、腾氏海南卓越播报、强渔特水周报、分市场批发（元/公斤）、盛阳批发<b>多口径并存、禁止互减</b>。④ 饵料鱼（土鲮/麦鲮）非本看板跟踪品种，不录入。</div>
  <div class="legend">来源：微信公众号「鳜鲈前沿」2026-12-09 14:58《广东鳜回暖最高1元/斤！冷库走量回升｜鳜鱼周报2026第49期》· <a class="plink" href="https://mp.weixin.qq.com/s/1NCJGm1OlOHKmH-309Fbmg" target="_blank" rel="noopener">📄 阅读原文（鳜鱼周报 49 期）</a> · 元/斤 · 塘头价 · 正文表格核校录入</div>
</div>

'''
insert_before(A_LING, c_gui49, '鳜鱼周报 49 期')

# ============ 6. 鳜鲈前沿加州鲈 38 期 12-04 ============
c_lu38 = '''<div class="card" style="margin-top:14px">
  <h3>📰 鳜鲈前沿 ·《加州鲈周报》2026 第 38 期（12-04 刊 · 佛山 1 斤上 9.5 / 江苏吴江 8-9 · 元/斤）</h3>
  <div class="csub">「鳜鲈前沿」2026-12-04 15:07 发布《多地跌破10元/斤！供求失衡｜加州鲈周报2026第38期》。表为 <b>11.27 → 12.4 全国 7 大产区塘头价（元/斤）</b>：广东佛山 8 两上 9.3（↓0.2）、1 斤上 9.5（↓0.3）；浙江湖州 8 成统货 9-9.5（→）；<b>江苏吴江 9 两上 8-9（↓0.5）</b>；四川成都 9 两上 10.5（→）、湖南华容 9 两上 10（→）、湖北武汉 8.5 两上 9.5（→）、河南郑州 1 斤上 10（↓0.5）。原文「统货开价 9-9.3」为行情描述、非单档报价，按原文照录于 callout。</div>
  <table><thead><tr><th>产区</th><th>规格（每尾）</th><th>12.4 塘头价（元/斤）</th><th>环比（原文）</th></tr></thead><tbody>
        <tr><td>广东佛山</td><td>8 两上</td><td class="price"><b>9.3</b></td><td style="color:#12a150;font-size:12px">0.2↓</td></tr>
        <tr><td>广东佛山</td><td>1 斤上</td><td class="price"><b>9.5</b></td><td style="color:#12a150;font-size:12px">0.3↓</td></tr>
        <tr><td>浙江湖州</td><td>8 成统货</td><td class="price"><b>9-9.5</b></td><td style="font-size:12px">→</td></tr>
        <tr><td><span class="tag tag-lu">江苏吴江</span></td><td>9 两上</td><td class="price"><b>8-9</b></td><td style="color:#12a150;font-size:12px">0.5↓</td></tr>
        <tr><td>四川成都</td><td>9 两上</td><td class="price"><b>10.5</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>湖南华容</td><td>9 两上</td><td class="price"><b>10</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>湖北武汉</td><td>8.5 两上</td><td class="price"><b>9.5</b></td><td style="font-size:12px">→</td></tr>
        <tr><td>河南郑州</td><td>1 斤上</td><td class="price"><b>10</b></td><td style="color:#12a150;font-size:12px">0.5↓</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘头价（元/斤）</b>，原文 11.27 → 12.4 双日期对照，逐项按原文涨跌列照录，<b>不自行相减、不取区间中值互减</b>。② 江苏吴江 9 两上 8-9 为离宜兴官林最近的产区口径，与加州鲈 39 期（吴江 8-9 → 持平）、强渔 12-07 江苏 1 斤起 9、渔飞鱼 12-12 苏州 12.1 为不同基准日/规格，<b>各自照录、不重复计数</b>。③ 与 39 期为同号同系列隔期周报，样本与基准不同，不逐条相减。④ 与渔无忧次日预测、白沙洲批发、分市场批发（元/公斤）<b>多口径并存、禁止互减</b>。</div>
  <div class="legend">来源：微信公众号「鳜鲈前沿」2026-12-04 15:07《多地跌破10元/斤！供求失衡｜加州鲈周报2026第38期》· <a class="plink" href="https://mp.weixin.qq.com/s/z7KVgfJe0kjaBQhwnu--Vg" target="_blank" rel="noopener">📄 阅读原文（加州鲈周报 38 期）</a> · 元/斤 · 塘头价 · 正文表格核校录入</div>
</div>

'''
insert_before(A_QIANLU, c_lu38, '加州鲈周报 38 期')

# ============ 7. 淡水渔业 12-11 分市场批发 ============
c_danshui = '''<div class="card" style="margin-top:14px">
  <h3>🌊 2026-12-11 · 淡水渔业 分市场批发价（鳜鱼 8 市场 + 加州鲈 8 市场 · 元/公斤）</h3>
  <div class="csub">「淡水渔业」2026-12-11 17:06 发布《12月11日黄颡鱼、鳜鱼、加州鲈、黄鳝、乌鳢、泥鳅、斑点叉尾鮰批发价格》。本看板只录入<b>鳜鱼（桂花鱼）8 市场 + 加州鲈 8 市场</b>，原文单位 <b>元/公斤</b>（1 公斤=2 斤）；黄颡、黄鳝、乌鳢、泥鳅、鮰鱼等按约定不录入。原文未给涨跌列，不推断涨跌。</div>
  <table><thead><tr><th>品种</th><th>市场</th><th>规格</th><th>12-11 批发价（元/公斤）</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>广州黄沙水产交易市场</td><td>条重≥750</td><td class="price"><b>56.00</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>上海江阳水产品批发市场</td><td>500≤条重&lt;750</td><td class="price"><b>55.00</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>山东临沂华东淡水鱼批发市场</td><td>条重≥750</td><td class="price"><b>48.00</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>乌鲁木齐北园春果业</td><td>500≤条重&lt;750</td><td class="price"><b>120.00</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>福建莆田闽中水产品批发市场</td><td>250≤条重&lt;500</td><td class="price"><b>70.00</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>江苏凌家塘市场发展有限公司</td><td>500≤条重&lt;750</td><td class="price"><b>53.00</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>云南华潮水产品批发市场</td><td>条重≥750</td><td class="price"><b>100.00</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>长沙马王堆农产品海鲜水产批发市场</td><td>500≤条重&lt;750</td><td class="price"><b>49.00</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>广州黄沙水产交易市场</td><td>条重≥500</td><td class="price"><b>26.00</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>上海江阳水产品批发交易市场</td><td>条重≥500</td><td class="price"><b>23.10</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>江西南昌市水产品综合交易批发市场</td><td>条重≥500</td><td class="price"><b>23.00</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>两湖绿谷淡水鱼市场</td><td>条重≥500</td><td class="price"><b>24.00</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>南京市众彩批发市场</td><td>条重≥500</td><td class="price"><b>25.75</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>湖州菱湖乌板桥水产品批发市场</td><td>条重≥500</td><td class="price"><b>23.00</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>湖州菱湖乌板桥水产品批发市场</td><td>条重&lt;500</td><td class="price"><b>20.60</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>中国供销上饶农产品交易城</td><td>条重≥500</td><td class="price"><b>25.00</b></td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>分市场批发价（元/公斤）</b>，与科学养鱼 12-11 分市场卡同为 12-11 但<b>市场集合不同</b>（本卡 8 鳜市场含广州黄沙/上海江阳/长沙马王堆，科学养鱼卡 5 鳜市场含临沂/北园春/莆田闽中/凌家塘/华潮），重叠市场（临沂 48、北园春 120、凌家塘 53、华潮 100）为同日同值，<b>各自照录、不重复计数、不互相订正</b>。② 不同规格档（250≤条重&lt;500 / 500≤条重&lt;750 / ≥750）<b>不作同点比较</b>。③ 与塘口价（腾氏㊾ 12-10、鳜鲈周报、强渔）、盛阳本地批发、视频号全国区间<b>多口径并存、禁止互减</b>；原文未给涨跌，<b>不推断涨跌</b>。</div>
  <div class="legend">来源：微信公众号「淡水渔业」2026-12-11 17:06《12月11日黄颡鱼、鳜鱼、加州鲈、黄鳝、乌鳢、泥鳅、斑点叉尾鮰批发价格》· <a class="plink" href="https://mp.weixin.qq.com/s/1hDhkTgqUnKEdM3MXOdZPQ" target="_blank" rel="noopener">📄 阅读原文（淡水渔业 12-11 批发价）</a> · 元/公斤 · 分市场批发价 · 正文核校录入</div>
</div>

'''
insert_before(A_DANSHUI, c_danshui, '淡水渔业 12-11 批发')

# ============ 8. 海大 12-11 塘头价 ============
c_hai11 = '''<div class="card" style="margin-top:14px">
  <h3>🐟 12月11日 · 海大农牧 水产一线「全球最新塘头价」：加州鲈多产区（湖州 8.5 / 漳州 10.5 / 武汉标鱼 9.5 · 元/斤）</h3>
  <div class="csub">「海大农牧 水产一线」2026-12-11 17:45 发布《鱼价行情 | 有涨！但仍陷出鱼困局！年底出鱼回款与压塘越冬博弈加剧！12月11日全球最新塘头价》。「全国-主要特种鱼」段加州鲈：<b>浙江湖州上车平打 9.5 两以上大统货 8.5 元/斤、福建漳州 0.8-1.5 斤主流规格塘头参考约 10.5 元/斤、湖北武汉标鱼 9.5 元/斤（平 1.1 斤以上统货 9.2）</b>。原文未给鳜鱼条目，如实留空；大宗鱼、其他品种、海外鱼价按约定不录入。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>12-11 塘头价（元/斤）</th><th>原文要点</th></tr></thead><tbody>
        <tr><td>浙江湖州</td><td>平打 9.5 两以上大统货</td><td class="price"><b>8.5</b></td><td style="font-size:12px">价小幅波动、养户出鱼积极性不高</td></tr>
        <tr><td>福建漳州</td><td>0.8-1.5 斤主流规格</td><td class="price"><b>10.5</b></td><td style="font-size:12px">低位震荡、规格分化明显</td></tr>
        <tr><td>湖北武汉</td><td>标鱼</td><td class="price"><b>9.5</b></td><td style="font-size:12px">平 1.1 斤以上统货 9.2</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘头价（元/斤）</b>，与加州鲈周报 39 期（湖州 9-9.5、武汉 9-9.5）、强渔 12-07 江苏 1 斤起 9、渔飞鱼 12-12 日报（湖州 13.5）<b>规格 / 基准日不同，各自照录、不重复计数、不推断涨跌</b>。② 原文「小幅波动」「低位震荡」为定性描述，未给逐项涨跌，<b>按原文照录、不自行相减</b>。③ 与分市场批发（元/公斤）、盛阳本地批发、渔无忧次日预测<b>多口径并存、禁止互减</b>。④ 原文无鳜鱼条目，按红线如实留空。</div>
  <div class="legend">来源：微信公众号「海大农牧 水产一线」2026-12-11 17:45《鱼价行情 | 有涨！但仍陷出鱼困局！12月11日全球最新塘头价》· <a class="plink" href="https://mp.weixin.qq.com/s/R739r9thrE3EeWrm7dZ2jg" target="_blank" rel="noopener">📄 阅读原文（海大 12-11 塘头价）</a> · 元/斤 · 塘头价 · 正文核校录入</div>
</div>

'''
insert_before(A_HAINONG, c_hai11, '海大 12-11 塘头')

# ============ 9. 海大 12-07 塘头聚焦 ============
c_hai07 = '''<div class="card" style="margin-top:14px">
  <h3>🐟 12月7日 · 海大农牧 水产一线「塘头聚焦」：加州鲈佛山统货 8.8 / 江门统货 9-9.5（元/斤）</h3>
  <div class="csub">「海大农牧 水产一线」2026-12-07 17:46 发布《鱼价观察 | 年底大考：落袋为安，还是惜售等涨？加州大鱼价高、生鱼偏弱、草鱼承压…12月7日塘头聚焦》。广东养殖品种盘点中加州鲈：<b>佛山统货加州鲈出鱼价格 8.8 元/斤（当前处于亏损状态）、江门统货 9-9.5 元/斤（大鱼货源偏少、优品价高）</b>。原文未给鳜鱼条目，如实留空；生鱼、叉尾鮰、草鱼、罗非等按约定不录入。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>12-07 塘头价（元/斤）</th><th>原文要点</th></tr></thead><tbody>
        <tr><td>广东佛山</td><td>统货</td><td class="price"><b>8.8</b></td><td style="font-size:12px">当前处于亏损状态</td></tr>
        <tr><td>广东江门</td><td>统货</td><td class="price"><b>9-9.5</b></td><td style="font-size:12px">大鱼偏少、优品价高</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘头价（元/斤）</b>，与鳜鲈前沿加州鲈 38/39 期（佛山 1 斤上 9.5→9.3）、强渔 12-07 加州鲈（佛山统货 8.8、江门统货 9-9.5，同值同日不同发布号）<b>分别照录、不重复计数、不推断涨跌</b>。② 原文「处于亏损状态」「优品价高」为定性描述，未给逐项涨跌，<b>按原文照录、不自行相减</b>。③ 与分市场批发（元/公斤）、盛阳本地批发、渔无忧次日预测<b>多口径并存、禁止互减</b>。④ 原文无鳜鱼条目，按红线如实留空。</div>
  <div class="legend">来源：微信公众号「海大农牧 水产一线」2026-12-07 17:46《鱼价观察 | 年底大考：落袋为安，还是惜售等涨？加州大鱼价高、生鱼偏弱、草鱼承压…12月7日塘头聚焦》· <a class="plink" href="https://mp.weixin.qq.com/s/6mqgD7iwhf9Krs3MKPWnFg" target="_blank" rel="noopener">📄 阅读原文（海大 12-07 塘头聚焦）</a> · 元/斤 · 塘头价 · 正文核校录入</div>
</div>

'''
insert_before(A_HAINONG, c_hai07, '海大 12-07 塘头')

# ============ 10. 鳜康泰 12-11 鳜鱼报价 ============
c_gui11 = '''<div class="card" style="margin-top:14px">
  <h3>🐟 鳜康泰特约 · 全国鳜鱼报价（2026-12-11 · 8 项 · 江苏标鳜 23.5 · 元/斤）</h3>
  <div class="csub">「兴渔派-鳜鱼通」2026-12-11 22:16《12月11日鳜鱼价格行情丨鳜康泰特约·全国鳜鱼报价》，原文「12月11日，鳜价保持稳定」：<b>小鳜（0.8 斤以下）16.5 元/斤左右、标鳜（0.8-1.5 斤）22.5 元/斤左右、中鳜（1.5-2 斤）18 元/斤左右</b>；分省标鳜 湖北 24.5、安徽 23.5、江西 25、湖南 24、<b>江苏 23.5</b> 元/斤左右。原文「左右」修饰语按原文照录于说明、不占价格列。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>塘口价（元/斤）</th></tr></thead><tbody>
  <tr><td>广东</td><td>小鳜（0.8 斤以下）</td><td class="price"><b>16.5</b></td></tr>
  <tr><td>广东</td><td>标鳜（0.8-1.5 斤）</td><td class="price"><b>22.5</b></td></tr>
  <tr><td>广东</td><td>中鳜（1.5-2 斤）</td><td class="price"><b>18</b></td></tr>
  <tr><td>湖北</td><td>标鳜</td><td class="price"><b>24.5</b></td></tr>
  <tr><td>安徽</td><td>标鳜</td><td class="price"><b>23.5</b></td></tr>
  <tr><td>江西</td><td>标鳜</td><td class="price"><b>25</b></td></tr>
  <tr><td>湖南</td><td>标鳜</td><td class="price"><b>24</b></td></tr>
  <tr><td><span class="tag tag-gui">江苏</span></td><td>标鳜</td><td class="price"><b>23.5</b></td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘口报价（元/斤）</b>，原文所有档均标「左右」，主表只保留绝对价数值，修饰语按原文照录于说明、不占价格列。② <b>江苏标鳜 23.5</b> 为离宜兴官林最近的产区口径，与腾氏㊾ 12-10 江苏 24、鳜鲈前沿 49 期 12-09 江苏 24、渔有福 11-28 江苏 24 <b>不同发布号/基准日，同值或近似值不重复计数、不推断涨跌</b>。③ 原文「保持稳定」为整体定性，未逐项给涨跌，<b>按原文照录、不自行相减</b>。④ 与分市场批发（元/公斤）、渔飞鱼次日参考价、视频号全国区间、盛阳本地批发<b>多口径并存、禁止互减</b>。</div>
  <div class="legend">来源：微信公众号「兴渔派-鳜鱼通」2026-12-11 22:16《12月11日鳜鱼价格行情丨鳜康泰特约·全国鳜鱼报价》· <a class="plink" href="https://mp.weixin.qq.com/s/mpDeJEpP-e6ApqyK1HKAvQ" target="_blank" rel="noopener">📄 阅读原文（鳜康泰 12-11）</a> · 元/斤 · 塘口价 · 正文文字核校录入</div>
</div>

'''
insert_before(A_GUI, c_gui11, '鳜康泰 12-11')

# ============ 11. 强渔加州鲈专题 12-09 ============
c_qianglu = '''<div class="card" style="margin-top:14px">
  <h3>📰 水产养殖网（强渔）· 加州鲈专题（2026-12-09 · 佛山 1 斤上 9.2-9.5 / 江苏苏州 1 斤 9.5 · 元/斤）</h3>
  <div class="csub">「水产养殖网 / 强渔」2026-12-09 16:56 发布《加州鲈再次跌进9元区间！"年底劫"：集中出鱼遇上消费疲软，元旦还有戏吗？》。本看板只取加州鲈塘口价：广东佛山 <b>1 斤上 9.2-9.5（下跌 0.3-0.6）、统货最低 8.8（下跌 0.5）</b>；江门统货 9-9.5；福建漳州 0.8-1.5 斤 10.5；浙江湖州上车平打 9.5 两以上大统货 8.5；<b>江苏苏州 1 斤 9.5</b>；湖南 8 两 9.5（平 1.1 斤以上统货 9.3、标鱼 9.5 封顶，下跌 0.5）；四川成都 1 斤开逮 10.5（下跌 0.5）；河南郑州 1.3 斤以上 10.2（下跌 0.1）。黑鱼、黄颡、鮰鱼等按约定不录入；「元旦或拉涨」属预测，不录价格。</div>
  <table><thead><tr><th>产区</th><th>规格</th><th>12-09 塘口价（元/斤）</th><th>原文涨跌</th></tr></thead><tbody>
        <tr><td>广东佛山</td><td>1 斤上</td><td class="price"><b>9.2-9.5</b></td><td style="color:#12a150;font-size:12px">下跌 0.3-0.6</td></tr>
        <tr><td>广东佛山</td><td>统货</td><td class="price"><b>8.8</b></td><td style="color:#12a150;font-size:12px">下跌 0.5</td></tr>
        <tr><td>广东江门</td><td>统货</td><td class="price"><b>9-9.5</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td>福建漳州</td><td>0.8-1.5 斤</td><td class="price"><b>10.5</b></td><td style="font-size:12px">按原文照录</td></tr>
        <tr><td>浙江湖州</td><td>平打 9.5 两以上大统货</td><td class="price"><b>8.5</b></td><td style="color:#12a150;font-size:12px">下调 0.2-0.3</td></tr>
        <tr><td><span class="tag tag-lu">江苏苏州</span></td><td>1 斤</td><td class="price"><b>9.5</b></td><td style="font-size:12px">价格守住、成交量偏淡</td></tr>
        <tr><td>湖南</td><td>8 两</td><td class="price"><b>9.5</b></td><td style="color:#12a150;font-size:12px">下跌 0.5</td></tr>
        <tr><td>四川成都</td><td>1 斤开逮</td><td class="price"><b>10.5</b></td><td style="color:#12a150;font-size:12px">下跌 0.5</td></tr>
        <tr><td>河南郑州</td><td>1.3 斤以上</td><td class="price"><b>10.2</b></td><td style="color:#12a150;font-size:12px">下跌 0.1</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘口价（元/斤）</b>，涨跌按原文描述逐项照录，<b>不自行相减、不统一涨跌口径</b>。② <b>江苏苏州 1 斤 9.5</b> 为离宜兴官林最近产区口径，与强渔特水周报 12-07 江苏 1 斤起 9、鳜鲈前沿 39 期江苏吴江 9 两上 8-9、渔飞鱼 12-12 苏州 12.1 规格/基准日不同，<b>各自照录、不重复计数</b>。③ 与海大 12-11 湖州 8.5、漳州 10.5 数值相近但发布号不同，<b>并列照录、不互减</b>。④ 与分市场批发（元/公斤）、盛阳批发、渔无忧次日预测<b>多口径并存、禁止互减</b>；「元旦或拉涨」属预测，不录价格。</div>
  <div class="legend">来源：微信公众号「水产养殖网（强渔）」2026-12-09 16:56《加州鲈再次跌进9元区间！"年底劫"：集中出鱼遇上消费疲软，元旦还有戏吗？》· <a class="plink" href="https://mp.weixin.qq.com/s/cO-kdg4fybTkWW8KvDxfcQ" target="_blank" rel="noopener">📄 阅读原文（强渔加州鲈专题 12-09）</a> · 元/斤 · 塘口价 · 正文核校录入</div>
</div>

'''
insert_before(A_QIANG, c_qianglu, '强渔加州鲈专题 12-09')

# ============ 12. 强渔特水周报 12-07 ============
c_qiang07 = '''<div class="card" style="margin-top:14px">
  <h3>📰 2026-12-07 · 水产养殖网（强渔）· 特水鱼周报：鳜鱼低探 17 元、加州鲈统货 8.8（塘口价 · 元/斤）</h3>
  <div class="csub">「水产养殖网 / 强渔」2026-12-07 16:55 发布《年底"变现潮"！鳜鱼持续低探17元，加州鲈走弱、黑鱼新老分化，黄颡回落，鮰鱼横盘》。本看板只取鳜鱼 / 加州鲈两段：<b>鳜鱼</b>广东鱼仔鳜 21-24、饲料鳜 17-21.5；<b>江苏蟹塘鳜 24</b>；安徽标鱼 23、湖南标鱼 24、湖北标鱼 24.5。<b>加州鲈</b>广东佛山统货 8.8、8 两起 9.3、1 斤以上 9.5；四川成都 1 斤起 10.5、湖北 9 两起 9.5、湖南华容 8 两起 9.5、河南郑州 1 斤起 10.2、<b>江苏 1 斤起 9</b>、浙江湖州统货 9.5。黑鱼、黄颡、鮰鱼等按约定不录入；原文注「受规格卖相影响较大，仅供参考」。</div>
  <table><thead><tr><th>品种</th><th>产区</th><th>规格</th><th>12-07 塘口价（元/斤）</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>广东</td><td>鱼仔鳜</td><td class="price"><b>21-24</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>广东</td><td>饲料鳜</td><td class="price"><b>17-21.5</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td><span class="tag tag-gui">江苏</span></td><td>蟹塘鳜</td><td class="price"><b>24</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>安徽</td><td>标鱼</td><td class="price"><b>23</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>湖南</td><td>标鱼</td><td class="price"><b>24</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>湖北</td><td>标鱼</td><td class="price"><b>24.5</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>广东佛山</td><td>统货</td><td class="price"><b>8.8</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>广东佛山</td><td>8 两起</td><td class="price"><b>9.3</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>广东佛山</td><td>1 斤以上</td><td class="price"><b>9.5</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>四川成都</td><td>1 斤起</td><td class="price"><b>10.5</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>湖北</td><td>9 两起</td><td class="price"><b>9.5</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>湖南华容</td><td>8 两起</td><td class="price"><b>9.5</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>河南郑州</td><td>1 斤起</td><td class="price"><b>10.2</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td><span class="tag tag-lu">江苏</span></td><td>1 斤起</td><td class="price"><b>9</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>浙江湖州</td><td>统货</td><td class="price"><b>9.5</b></td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘口价（元/斤）</b>，原文「持续低探 17 元」「加州鲈走弱」为定性描述，未逐项给涨跌，<b>按原文照录、不自行相减</b>。② <b>江苏蟹塘鳜 24、江苏加州鲈 1 斤起 9</b> 为离宜兴官林最近产区口径，与腾氏㊾ 12-10 江苏 24、鳜康泰 12-11 江苏 23.5、强渔 12-09 苏州 1 斤 9.5 为不同发布号/规格/基准日，<b>各自照录、不重复计数、不推断涨跌</b>。③ 与 11-30 强渔特水周报为同号隔期，样本/基准不同，不逐条相减。④ 与分市场批发（元/公斤）、盛阳批发、视频号全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>。</div>
  <div class="legend">来源：微信公众号「水产养殖网（强渔）」2026-12-07 16:55《年底"变现潮"！鳜鱼持续低探17元，加州鲈走弱、黑鱼新老分化，黄颡回落，鮰鱼横盘》· <a class="plink" href="https://mp.weixin.qq.com/s/cEgDs1kpvks3nVo4vYf-mw" target="_blank" rel="noopener">📄 阅读原文（强渔 12-07 特水周报）</a> · 元/斤 · 塘口价 · 正文核校录入</div>
</div>

'''
insert_before(A_QIANG, c_qiang07, '强渔特水周报 12-07')

# ============ 13. 绿色水产 12-12 ============
c_lvse = '''<div class="card" style="margin-top:14px">
  <h3>🐟 绿色水产技术 · 渔飞鱼《鱼虾蟹每日行情报价》12-12（加州鲈三产区 佛山/湖州 9.8~11.0、成都 10.4~11.6 · 元/斤）</h3>
  <div class="csub">「绿色水产技术」2026-12-12 06:30 发布《渔飞鱼水产 鱼虾蟹每日行情报价2026年12月12日》。【加州鲈·今日重点】成品加州鲈塘口参考价：<b>广东佛山 9.8~11.0、浙江湖州 9.8~11.0、四川成都 10.4~11.0 元/斤，大规格价高于小规格</b>；原文「报价为近期产地塘口及平台参照，供参考」，<b>与渔飞鱼董小月 12-12 日报为不同发布号 / 不同系列，按发布号分别照录</b>。原文本期<b>无鳜鱼段</b>，如实留空；白鲢花鲢、罗氏沼虾、对虾、河蟹、小龙虾等按约定不录入。</div>
  <table><thead><tr><th>品种 · 产区</th><th>口径 · 规格</th><th>12-12 塘口参考价（元/斤）</th></tr></thead><tbody>
        <tr><td><span class="tag tag-lu">加州鲈</span> 广东佛山</td><td>成品·近期产地/平台参照</td><td class="price"><b>9.8~11.0</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span> 浙江湖州</td><td>成品·近期产地/平台参照</td><td class="price"><b>9.8~11.0</b></td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span> 四川成都</td><td>成品·近期产地/平台参照</td><td class="price"><b>10.4~11.6</b></td></tr>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td colspan="2" style="font-size:12px">本期原文未给鳜鱼段，如实留空</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>塘口参考区间（元/斤）</b>，原文「大规格价高于小规格」未细分单档，主表按原文区间照录，<b>不取中值冒充实测价</b>。② 与渔飞鱼·董小月 12-12 日报（佛山 10.3、湖州 13.5、成都 11.0）为<b>不同发布号/不同系列</b>，数值接近但规格口径不同，<b>各自照录、不重复计数、不互减</b>。③ 与加州鲈周报 39 期、强渔加州鲈专题、渔无忧次日预测<b>多口径并存、禁止互减</b>。④ 原文本期无鳜鱼段，按红线如实留空、不推算；其他非目标品种按约定不录入。</div>
  <div class="legend">来源：微信公众号「绿色水产技术」2026-12-12 06:30《渔飞鱼水产 鱼虾蟹每日行情报价2026年12月12日》· <a class="plink" href="https://mp.weixin.qq.com/s/CQdvePZfQ29bKSV27JEcAw" target="_blank" rel="noopener">📄 阅读原文（绿色水产 12-12）</a> · 元/斤 · 塘口参考价 · 正文核校录入</div>
</div>

'''
insert_before(A_MINJ, c_lvse, '绿色水产 12-12')

# ============ 14. 渔无忧 12-11 预报 ============
c_yuwu11 = '''<div class="card" style="margin-top:14px">
  <h3>预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 12月11日 15:31 · 次日 12/12 周六预测口径 · 加州鲈白沙洲 9.55 三连平终结 +0.53% · 原文无鳜鱼条目）</h3>
  <div class="csub">「渔无忧在线」2026-12-11 15:31 发布《最新水产行情预报》，原文标注「明日节点 周六 · 半日市，中午前后收市」，通篇为<b>次日（12/12）预测参考口径</b>，非实测成交。与本看板跟踪品种相关：白沙洲加州鲈 ≥500g 由 9.50 升至 <b>9.55（+0.53%，三连平终结）</b>，明日预测 <b>9.53-9.62</b>；&lt;500g 9.00→<b>9.05（+0.56%）</b>，预测 9.02-9.12；<b>连云港赣榆产地 12.25（连续七日未动）</b>，预测 12.2-12.4；四川眉山产地 15.00（平），预测 15.0-15.3。原文「倒挂收窄至 2.70」为分析口径，与实测/塘口<b>不互减</b>。<b>本期原文 29 品种表与五个重点品种均未给鳜鱼条目，如实留空</b>。</div>
  <table><thead><tr><th>品种</th><th>渠道 · 规格</th><th>基准价（元/斤）</th><th>明日预测（元/斤）</th><th>原文标注</th></tr></thead><tbody>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>白沙洲 ≥500g</td><td class="price"><b>9.55</b></td><td class="price">9.53-9.62</td><td style="color:#dc2626;font-size:12px">↑ +0.53% 三连平终结</td></tr>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>白沙洲 &lt;500g</td><td class="price"><b>9.05</b></td><td class="price">9.02-9.12</td><td style="color:#dc2626;font-size:12px">↑ +0.56%</td></tr>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>连云港赣榆产地</td><td class="price"><b>12.25</b></td><td class="price">12.2-12.4</td><td style="font-size:12px">连续七日未动</td></tr>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>四川眉山产地</td><td class="price"><b>15.00</b></td><td class="price">15.0-15.3</td><td style="font-size:12px">平</td></tr>
  <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>—</td><td class="price">—</td><td class="price">—</td><td style="font-size:12px">本期原文未给，如实留空</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>次日（12/12 周六）预测价 / 参考口径</b>（12-11 15:31 发布），与实测成交价、塘口价、分市场批发、视频号全国区间<b>多口径并存、禁止互减</b>；<b>预测价与实测成交价禁止互减、不作命中率评价</b>。② 同为「白沙洲鲈鱼 ≥500g」，本卡基准 9.55 为 12/11 白沙洲 19.10 元/公斤 ÷2 折算并对比 12/10 的 9.50（原文自述 +0.53%），与全国渔业 12-12 早报速览的 9.55「+0.05」<b>各自照录原文涨跌词，不互减、不统一涨跌口径</b>。③ 赣榆产地 12.25、眉山 15.00 与白沙洲 9.55 为<b>不同渠道 · 不同规格口径</b>，原文明确指出「倒挂 2.70」不可直接比价，照录不互减。④ 本期原文<b>未给鳜鱼条目</b>，按红线如实留空；其他非目标品种按约定不录入。⑤ 与渔无忧 12-01 预报为不同预测日/隔期，并列、不作两期比较。</div>
  <div class="legend">来源：微信公众号「渔无忧在线」2026-12-11 15:31《最新水产行情预报》· <a class="plink" href="https://mp.weixin.qq.com/s/J0HyHZqzrkTrMXxm9yj-Wg" target="_blank" rel="noopener">📄 阅读原文（12-11 预报）</a> · 元/斤 · 次日预测口径 · 正文核校录入</div>
</div>

'''
insert_before(A_YUWU, c_yuwu11, '渔无忧 12-11 预报')

# ============ 15. 全国渔业 12-12 早报 ============
c_minj12 = '''<div class="card" style="margin-top:14px">
  <h3>📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-12-12》（发布 12-11 18:00 · 次日 12/12 周六早报参考价 · 鳜鱼三档停涨 29.25 / 加州鲈白沙洲 9.55 +0.05）</h3>
  <div class="csub">「全国渔业价格」2026-12-11 18:00 发布 12-12 期《渔飞鱼水产行情日报》，原文标注「12月12日 星期六 · 全国水产品行情早报」，通篇为<b>次日（12/12）出鱼参考价与行情预判口径</b>，非 12-12 实测成交。原文标题「<b>鳜鱼三档停涨 29.25</b>」；02 表列出<b>加州鲈（白沙洲·鲈鱼）≥500g 9.55（+0.05）</b>；原文 03 段称鳜鱼白沙洲 ≥750g 58.50 元/公斤（折 29.25 元/斤）、500-750g 56.50（28.25）、250-500g 47.50（23.75）。金鲳鱼 19.5~21.4、青虾 16.00、小龙虾 12.00 等为<b>标注沿用旧期</b>的非目标品种，按约定不录入。</div>
  <table><thead><tr><th>品种</th><th>渠道 · 规格</th><th>12-12 早报参考价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
  <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>白沙洲 ≥750g（58.50 元/公斤）</td><td class="price"><b>29.25</b></td><td style="font-size:12px">三档停涨</td></tr>
  <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>白沙洲 500-750g（56.50 元/公斤）</td><td class="price"><b>28.25</b></td><td style="font-size:12px">停涨</td></tr>
  <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>白沙洲 250-500g（47.50 元/公斤）</td><td class="price"><b>23.75</b></td><td style="font-size:12px">停涨</td></tr>
  <tr><td><span class="tag tag-lu">加州鲈</span></td><td>白沙洲（鲈鱼）≥500g</td><td class="price"><b>9.55</b></td><td style="color:#dc2626;font-size:12px">+0.05</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>次日（12/12 周六）早报参考价 / 预判口径</b>（12-11 18:00 发布），与实测成交价、塘口价、视频号全国区间、渔无忧次日预测<b>多口径并存、禁止互减</b>；<b>参考价/预测价与实测成交价禁止互减、不作命中率评价</b>。② 与 12-01 期日报为<b>同号隔期</b>，按原文照录、不自行相减；原文标题「鳜鱼三档停涨」为定性描述，未给逐档涨跌值，按原文照录。③ 加州鲈 9.55「+0.05」与渔无忧 12-11 预报基准 9.55「+0.53%」为<b>不同发布号/不同比较基准</b>，各自照录原文涨跌词，<b>不互减、不统一涨跌口径</b>。④ 原文 03 段鳜鱼三档为<b>分市场销地价</b>（58.50/56.50/47.50 元/公斤折元/斤），与塘口价、批发价口径不同，<b>不与其他口径互减</b>；其他非目标品种及沿用值按约定不录入。</div>
  <div class="legend">来源：微信公众号「全国渔业价格」2026-12-11 18:00《渔飞鱼水产行情日报（2026年12月12日）》· <a class="plink" href="https://mp.weixin.qq.com/s/j_lci5LHFai0jsKkEdDGkQ" target="_blank" rel="noopener">📄 阅读原文（12-12 早报）</a> · 元/斤 · 次日早报参考价 · 正文核校录入</div>
</div>

'''
insert_before(A_MINJ, c_minj12, '全国渔业 12-12 早报')

# ============ 16. 视频号「互联惠农小洁」12-11 ============
v1 = '''<div class="card" style="margin-top:14px">
  <h3>🎬 12月11日 · 视频号「互联惠农小洁」全国参考塘口价（封面 12.11 · 鳜鱼 31.5~33.0 跌 · 元/斤）</h3>
  <div class="csub">用户截图核校：微信视频号「互联惠农小洁」2026-12-11 发布《12月11日全国塘口鱼价·塘口报价，供您参考》。本看板只录目标品种：<b>鳜鱼 0.8-1.2 斤 31.5~33.0 元/斤（↓下跌）</b>。图中「鲅鱼 0.8-1.2 斤 12.5~13.2 元/斤 ↑」为<b>鲅鱼、非加州鲈</b>，按红线不录入；草鱼、鲫鱼、鲤鱼、黄骨鱼、鮰鱼、黑鱼、青鱼等非目标品种不录。原文温馨提示「以上为全国参考均价，各地行情有差异」，照录不互减。</div>
  <table><thead><tr><th>品种</th><th>规格</th><th>参考塘口价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>0.8-1.2 斤</td><td class="price"><b>31.5~33.0</b></td><td style="color:#12a150;font-size:12px">↓ 下跌</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>视频号全国参考均价（元/斤）</b>，与塘口价（腾氏㊾ 12-10 江苏 24、鳜康泰 12-11 江苏 23.5、渔飞鱼 12-12 佛山 31.5）、分市场批发（元/公斤）、盛阳本地批发、渔飞鱼次日参考价<b>多口径并存、禁止互减</b>；区间端点不取中值冒充实测价。② 封面日期 12.11 与视频描述「12月11日」一致，按封面归期；隔期与 11-30 视频号卡（鳜 19~24）样本/口径不同，<b>不逐条相减</b>。③ 图中「鲅鱼」经逐字核校为另一品种，非加州鲈，<b>不误录、不推算</b>；原文「下跌」为整体口径，按原文照录。</div>
  <div class="legend">来源：微信视频号「互联惠农小洁」2026-12-11《12月11日全国塘口鱼价》· 📷 用户截图逐行核校录入 · 元/斤 · 全国参考塘口价</div>
</div>

'''
insert_before(A_VIDEO, v1, '视频号小洁 12-11')

# ============ 17. 视频号「水产养殖服务于老师」12-10 ============
v2 = '''<div class="card" style="margin-top:14px">
  <h3>🎬 12月10日 · 视频号「水产养殖服务于老师」全国参考塘口价（封面 2026.12.10 · 鳜鱼 16.5~24.5 / 加州鲈 8.0~10.0 · 基本持平 · 元/斤）</h3>
  <div class="csub">用户截图核校：微信视频号「水产养殖服务于老师」2026-12-10 发布《2026.12.10全国鱼价·涨跌一目了然》。本看板只录目标品种：<b>加州鲈 1 斤上 8.0~10.0 元/斤（→基本持平）、鳜鱼 1 斤上 16.5~24.5 元/斤（→基本持平）</b>。其余生鱼、鳙鱼、黄颡鱼、青鱼、花鲢、罗非鱼、草鱼、鲫鱼、鲤鱼、白鲢等按约定不录入。原文「行情仅做参考，具体以塘口现场议价为准」，照录不互减。</div>
  <table><thead><tr><th>品种</th><th>规格</th><th>参考塘口价（元/斤）</th><th>原文标注</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">鳜鱼</span></td><td>1 斤上</td><td class="price"><b>16.5~24.5</b></td><td style="font-size:12px">→ 基本持平</td></tr>
        <tr><td><span class="tag tag-lu">加州鲈</span></td><td>1 斤上</td><td class="price"><b>8.0~10.0</b></td><td style="font-size:12px">→ 基本持平</td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>视频号全国参考均价（元/斤）</b>，与塘口价（腾氏㊾ 12-10 江苏 24、鳜康泰 12-11 江苏 23.5、加州鲈周报 39 期佛山 9.3）、分市场批发（元/公斤）、盛阳本地批发、渔无忧次日预测<b>多口径并存、禁止互减</b>；区间端点不取中值冒充实测价。② 封面日期 2026.12.10 与视频描述「2026年12月10日全国鱼价」一致，按封面归期；与 11-30 本号卡（鳜 19~24 / 加州鲈 8.0~10.5 / 鲈鱼 6.5~9.2）为隔期，样本/口径不同，<b>不逐条相减</b>。③ 原文「基本持平」为各档统一箭头，按原文照录，<b>不推断逐档涨跌</b>。</div>
  <div class="legend">来源：微信视频号「水产养殖服务于老师」2026-12-10《2026.12.10全国鱼价》· 📷 用户截图逐行核校录入 · 元/斤 · 全国参考塘口价</div>
</div>

'''
insert_before(A_VIDEO, v2, '视频号服务于老师 12-10')

# ============ 18. 科学养鱼 kexue_web 12-11 ============
c_kexue = '''<div class="card" style="margin-top:14px">
  <h3>🌊 2026-12-11 · 科学养鱼 分市场批发价（鳜鱼 5 市场 · 元/千克 · 正文图片表格核校 · 与 OCR 通道同源同值）</h3>
  <div class="csub">「科学养鱼」2026-12-11 16:30 发布《12月11日最新全国水产品批发市场价格》。本看板只录鳜鱼（桂花鱼）分市场表，原文单位 <b>元/千克</b>（1 千克=2 斤）：临沂华东淡水鱼市场 ≥750 48.00、乌鲁木齐北园春 500≤条重&lt;750 120.00、福建莆田闽中 250≤条重&lt;500 70.00、江苏凌家塘 500≤条重&lt;750 53.00、云南华潮 ≥750 100.00。原文本期<b>未见加州鲈条目</b>（14 号「花鲈」为海水鲈），如实留空；其他品种按约定不录入。本批用户同时提交同日截图，经逐张核校与正文 08 图一致，<b>已同步刷新 kexue OCR 通道，两通道同源同值、不重复计数</b>。</div>
  <table><thead><tr><th>市场</th><th>规格</th><th>12-11 批发价（元/千克）</th></tr></thead><tbody>
        <tr><td>山东省临沂市华东淡水鱼批发市场</td><td>条重≥750</td><td class="price"><b>48.00</b></td></tr>
        <tr><td>乌鲁木齐北园春果业经营有限责任公司</td><td>500≤条重&lt;750</td><td class="price"><b>120.00</b></td></tr>
        <tr><td>福建省莆田市闽中水产品批发市场</td><td>250≤条重&lt;500</td><td class="price"><b>70.00</b></td></tr>
        <tr><td>江苏凌家塘市场发展有限公司</td><td>500≤条重&lt;750</td><td class="price"><b>53.00</b></td></tr>
        <tr><td>云南华潮水产品批发市场</td><td>条重≥750</td><td class="price"><b>100.00</b></td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本卡为<b>分市场批发价（元/千克）</b>，与淡水渔业 12-11 分市场卡<b>同日但市场集合不同</b>（本卡 5 市场，淡水渔业 8 市场），重叠市场（临沂 48、北园春 120、凌家塘 53、华潮 100）为同日同值，<b>各自照录、不重复计数、不互相订正</b>。② 本卡走 <code>kexue_web</code> 正文通道，上方「科学养鱼公众号 全国水产品批发价（OCR）」走 <code>kexue</code> 截图通道；<b>同源同值、不重复计数</b>，两处并列仅保留通道留痕。③ 不同规格档（250≤条重&lt;500 / 500≤条重&lt;750 / ≥750）<b>不作同点比较</b>；原文未给涨跌列，<b>不推断涨跌</b>。④ 与塘口价（腾氏㊾ 12-10、鳜鲈前沿 49 期、鳜康泰 12-11）、盛阳本地批发、视频号全国区间<b>多口径并存、禁止互减</b>；14 号「花鲈」为海水鲈、非加州鲈，不录入。</div>
  <div class="legend">来源：微信公众号「科学养鱼」2026-12-11 16:30《12月11日最新全国水产品批发市场价格》· <a class="plink" href="https://mp.weixin.qq.com/s/AOnbPkhSI3kdM6gpSLDaeQ" target="_blank" rel="noopener">📄 阅读原文（科学养鱼 12-11 批发价）</a> · 元/千克 · 正文图片表格逐张核校录入</div>
</div>

'''
insert_before(A_KEXUE_WEB, c_kexue, '科学养鱼 kexue_web 12-11')

# ============ 19. 盛阳 12-12 本地批发 ============
c_sheng12 = '''<div class="card" style="margin-top:14px">
  <h3>🛒 2026.12.12 · 无锡盛阳食品城 水产类批发价（鳜鱼 25~30 / 鲈鱼 10~14 元/斤 · 当日均价）</h3>
  <div class="csub">「无锡盛阳食品城」2026-12-12 水产类批发价表（当日均价、仅供参考）。<b>鳜鱼（桂鱼）25~30 元/斤、鲈鱼 10~14 元/斤</b>。仅录入鳜鱼 / 鲈鱼两行，其余白鱼、鲫鱼、白鲢、草鱼、花鲢、鳊鱼、青鱼、鲴鱼、虾蟹、甲鱼、鳑鲏等非目标品种按约定不录入。</div>
  <table><thead><tr><th>品种</th><th>口径</th><th>批发价（元/斤）</th></tr></thead><tbody>
        <tr><td><span class="tag tag-gui">鳜鱼（桂鱼）</span></td><td>当日均价 · 仅供参考</td><td class="price"><b>25~30</b></td></tr>
        <tr><td><span class="tag tag-lu">鲈鱼</span></td><td>当日均价 · 仅供参考</td><td class="price"><b>10~14</b></td></tr>
  </tbody></table>
  <div class="callout" style="margin-top:10px"><b>口径说明：</b>① 本期鳜鱼 25~30、鲈鱼 10~14 为<b>本地批发市场当日均价（元/斤）</b>，与 11-30 期鳜鱼 25~32、鲈鱼 10~14 为同号隔期但未标沿用，<b>按原文照录、不作两期数值相减、不推断涨跌</b>；鲈鱼同值不重复计数。② 本卡本地批发价与塘口价（鳜康泰 12-11 江苏 23.5 / 腾氏㊾ 12-10 江苏 24）、分市场批发（淡水渔业 / 科学养鱼 12-11 元/公斤）、视频号 12-11 全国区间 31.5~33.0、渔飞鱼次日参考价<b>多口径并存、禁止互减</b>。③ 原文区间端点不取中值冒充实测价。</div>
  <div class="legend">来源：无锡盛阳食品城 2026-12-12 水产类批发价表（当日均价、仅供参考）· 用户截图逐行核校录入 · 元/斤</div>
</div>

'''
insert_before(A_SHENG, c_sheng12, '盛阳 12-12 批发')

# ============ 手工 chip 串：全国渔业价格日报期次追加 12-12 ============
rep('11-30早报/12-01早报）', '11-30早报/12-01早报/12-12早报）', '日报期次 chip 追加 12-12')

# ============ manifest 日期更新 ============
M = 'data_sources_manifest.json'
m = json.load(open(M, encoding='utf-8'))
updates = {
 'tengshi_gui':'2026-12-10', 'yufeiyu':'2026-12-12', 'lingjiatang':'2026-12-05',
 'qianyan_lu':'2026-12-11', 'qianyan':'2026-12-09', 'danshui':'2026-12-11',
 'hainong':'2026-12-11', 'guikangtai':'2026-12-11', 'qiangyu':'2026-12-09',
 'lvse_baojia':'2026-12-12', 'yuwuyou':'2026-12-11', 'minjian':'2026-12-12',
 'video':'2026-12-11', 'shengyang':'2026-12-12', 'kexue':'2026-12-11', 'kexue_web':'2026-12-11',
}
for k,v in updates.items():
    assert k in m['manual_dates'], f'manifest 缺 key {k}'
    m['manual_dates'][k] = v
open(M,'w',encoding='utf-8').write(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print('[ok] manifest 更新',len(updates),'个源日期')

open(P,'w',encoding='utf-8').write(S)

# ============ 校验 ============
TAGS=['div','table','thead','tbody','tr','td','th','h3','span','a','b','section','sup','li']
bad={t:(len(re.findall(r'<'+t+r'(?=[\s>])',S)),len(re.findall(r'</'+t+r'>',S))) for t in TAGS}
bad={k:v for k,v in bad.items() if v[0]!=v[1]}
print('标签不配平:',bad)
guards=[
 '🐟 腾氏水产 · 鳜鱼塘头价（2026-12-10 · 海南卓越联合播报㊾',
 '🐟 渔飞鱼·董小月 ·《全国最新水产行情日报 2026-12-12》',
 '🏪 江苏凌家塘市场 · 一周价格行情（2026/11/29~12/5',
 '📰 鳜鲈前沿 ·《加州鲈周报》2026 第 39 期',
 '📰 鳜鲈前沿 ·《鳜鱼周报》2026 第 49 期',
 '📰 鳜鲈前沿 ·《加州鲈周报》2026 第 38 期',
 '🌊 2026-12-11 · 淡水渔业 分市场批发价',
 '🐟 12月11日 · 海大农牧 水产一线「全球最新塘头价」',
 '🐟 12月7日 · 海大农牧 水产一线「塘头聚焦」',
 '🐟 鳜康泰特约 · 全国鳜鱼报价（2026-12-11',
 '📰 水产养殖网（强渔）· 加州鲈专题（2026-12-09',
 '📰 2026-12-07 · 水产养殖网（强渔）· 特水鱼周报',
 '🐟 绿色水产技术 · 渔飞鱼《鱼虾蟹每日行情报价》12-12',
 '预报 📅 渔无忧在线 ·《最新水产行情预报》（发布 12月11日 15:31',
 '📰 全国渔业价格 ·《渔飞鱼水产行情日报 2026-12-12》',
 '🎬 12月11日 · 视频号「互联惠农小洁」',
 '🎬 12月10日 · 视频号「水产养殖服务于老师」',
 '🌊 2026-12-11 · 科学养鱼 分市场批发价',
 '🛒 2026.12.12 · 无锡盛阳食品城',
]
missing=[g for g in guards if g not in S]
print('守卫缺失:',missing,'| 总数',len(guards))
print('字节:',len(S.encode('utf-8')),'卡片:',len(re.findall(r'<div class="card"',S)))
if bad or missing: raise SystemExit('[ERR] 校验失败')
print('[DONE] 12-12 批次插卡完成')
