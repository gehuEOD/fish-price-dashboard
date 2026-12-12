#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""12-12 桥接修复：强渔 12-07 卡拆双 tbody（3 列标准结构）+ 扩加州鲈专题候选。"""
import re

# ---------- 1. v1 强渔 12-07 卡：单 4 列表 → 双 3 列表 ----------
P='鳜鱼鲈鱼价格看板.html'
S=open(P,encoding='utf-8').read()
i=S.find('📰 2026-12-07 · 水产养殖网（强渔）· 特水鱼周报')
assert i>0
st=S.rfind('<div class="card"',0,i)
te=S.find('<table',st); ee=S.find('</table>',te)+len('</table>')
old_table=S[te:ee]
assert old_table.count('<table')==1 and old_table.count('<tbody>')==1, '预期单表'

new_table='''<table><thead><tr><th>鳜鱼 产区</th><th>规格</th><th>12-07 塘口价（元/斤）</th></tr></thead><tbody>
        <tr><td>广东</td><td>鱼仔鳜</td><td class="price"><b>21-24</b></td></tr>
        <tr><td>广东</td><td>饲料鳜</td><td class="price"><b>17-21.5</b></td></tr>
        <tr><td><span class="tag tag-gui">江苏</span></td><td>蟹塘鳜</td><td class="price"><b>24</b></td></tr>
        <tr><td>安徽</td><td>标鱼</td><td class="price"><b>23</b></td></tr>
        <tr><td>湖南</td><td>标鱼</td><td class="price"><b>24</b></td></tr>
        <tr><td>湖北</td><td>标鱼</td><td class="price"><b>24.5</b></td></tr>
  </tbody></table>
  <table><thead><tr><th>加州鲈 产区</th><th>规格</th><th>12-07 塘口价（元/斤）</th></tr></thead><tbody>
        <tr><td>广东佛山</td><td>统货</td><td class="price"><b>8.8</b></td></tr>
        <tr><td>广东佛山</td><td>8 两起</td><td class="price"><b>9.3</b></td></tr>
        <tr><td>广东佛山</td><td>1 斤以上</td><td class="price"><b>9.5</b></td></tr>
        <tr><td>四川成都</td><td>1 斤起</td><td class="price"><b>10.5</b></td></tr>
        <tr><td>湖北</td><td>9 两起</td><td class="price"><b>9.5</b></td></tr>
        <tr><td>湖南华容</td><td>8 两起</td><td class="price"><b>9.5</b></td></tr>
        <tr><td>河南郑州</td><td>1 斤起</td><td class="price"><b>10.2</b></td></tr>
        <tr><td><span class="tag tag-lu">江苏</span></td><td>1 斤起</td><td class="price"><b>9</b></td></tr>
        <tr><td>浙江湖州</td><td>统货</td><td class="price"><b>9.5</b></td></tr>
  </tbody></table>'''
S=S[:te]+new_table+S[ee:]
open(P,'w',encoding='utf-8').write(S)
print('[ok] 强渔 12-07 卡改为双 tbody（鳜鱼 6 行 / 加州鲈 9 行）')

# 校验标签
TAGS=['div','table','thead','tbody','tr','td','th','h3','span','a','b','section','sup','li']
bad={t:(len(re.findall(r'<'+t+r'(?=[\s>])',S)),len(re.findall(r'</'+t+r'>',S))) for t in TAGS}
bad={k:v for k,v in bad.items() if v[0]!=v[1]}
print('标签不配平:',bad,'| 字节',len(S.encode('utf-8')))
assert not bad

# ---------- 2. 扩 LU_POND_SPECS：加加州鲈专题候选 ----------
Q='sync_v2_from_v1.py'
src=open(Q,encoding='utf-8').read()
anchor='''LU_POND_SPECS = [
    (("水产养殖网", "强渔", "特水鱼周报"), 1, "region_first", "水产养殖网（强渔）特水鱼周报"),'''
new='''LU_POND_SPECS = [
    # 12-12 批次：强渔「加州鲈专题」独立系列，表格为 4 列（产区/规格/价/涨跌），
    # region_first 取 tds[0..2]，江苏苏州 1 斤 9.5 为本地锚点；日期常新于同号特水周报。
    (("水产养殖网", "加州鲈专题"), 0, "region_first", "水产养殖网（强渔）加州鲈专题"),
    (("水产养殖网", "强渔", "特水鱼周报"), 1, "region_first", "水产养殖网（强渔）特水鱼周报"),'''
assert src.count(anchor)==1
src=src.replace(anchor,new,1)
open(Q,'w',encoding='utf-8').write(src)
print('[ok] LU_POND_SPECS 新增加州鲈专题候选')
