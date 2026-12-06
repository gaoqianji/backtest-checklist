#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成「服务说明」页，和清单页互相链接。
"""
import os

OUT = r"E:\ai\dsh\site\service.html"

html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>回测复核 · 我能帮你做什么</title>
<style>
:root{
  --bg:#0f1115; --card:#171a21; --fg:#e6e8ee; --dim:#9aa3b2;
  --line:#262b36; --accent:#5eead4; --pos:#4ade80; --neg:#f87171;
}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--fg);
  font:16px/1.75 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;
  -webkit-font-smoothing:antialiased}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header{padding:72px 0 40px;border-bottom:1px solid var(--line)}
h1{font-size:30px;line-height:1.35;margin:0 0 16px;letter-spacing:-.02em}
@media(max-width:520px){h1{font-size:24px}}
.sub{color:var(--dim);font-size:15px}
.sub a{color:var(--accent);text-decoration:none}
.sub a:hover{text-decoration:underline}
section{margin:40px 0}
h2{font-size:20px;margin:0 0 16px;padding-bottom:10px;border-bottom:1px solid var(--line)}
p{margin:0 0 14px}
b{color:#fff;font-weight:600}
ul,ol{margin:0 0 16px;padding-left:22px}
li{margin:9px 0}
.card{background:var(--card);border:1px solid var(--line);border-radius:12px;
  padding:24px 26px;margin:18px 0}
.card h3{margin:0 0 10px;font-size:17px;color:var(--accent)}
.card .price{float:right;color:var(--fg);font-size:15px;font-weight:600;
  font-variant-numeric:tabular-nums}
.card .meta{color:var(--dim);font-size:14px;margin:0 0 14px}
.card ul{margin:0;font-size:15px}
table{width:100%;border-collapse:collapse;margin:0 0 16px;font-size:14.5px}
th,td{text-align:left;padding:8px 10px;border-bottom:1px solid var(--line)}
th{color:var(--dim);font-weight:500;font-size:13px}
.yes{color:var(--pos)}
.no{color:var(--neg)}
.warn{background:#1e1a14;border-left:3px solid #d97706;padding:14px 18px;
  border-radius:0 8px 8px 0;margin:18px 0;font-size:15px}
.quote{margin:44px 0;padding:22px 24px;background:var(--card);border-radius:10px;
  border:1px solid var(--line);font-size:15.5px;color:#cfd5e0}
.quote b{display:block;margin-top:8px;color:#fff}
.cta{margin:44px 0 0;padding:30px 28px;border-radius:12px;
  background:linear-gradient(135deg,#1b2530,#171a21);border:1px solid #2b3a47}
.cta h2{border:none;padding:0;margin:0 0 6px}
.cta .hint{color:var(--dim);font-size:14px;margin:0 0 20px}
.mailbox{display:flex;align-items:center;gap:14px;flex-wrap:wrap;
  background:#0b0d11;border:1px solid var(--line);border-radius:10px;
  padding:16px 20px;margin-bottom:16px}
.mailbox .lbl{color:var(--dim);font-size:13px;flex:none}
.mailbox a{color:var(--accent);font-size:17px;text-decoration:none;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;word-break:break-all}
.mailbox a:hover{text-decoration:underline}
footer{margin:56px 0 80px;padding-top:24px;border-top:1px solid var(--line);
  color:var(--dim);font-size:14px}
footer a{color:var(--accent);text-decoration:none}
</style>
</head>
<body>
<div class="wrap">

<header>
  <h1>回测复核<br>我能帮你做什么</h1>
  <p class="sub">
    先看 <a href="./">那 10 个问题</a> —— 如果你自己查完还有疑问，再看这一页。
  </p>
</header>

<section>
  <h2>先说清楚我不做什么</h2>
  <table>
    <tbody>
      <tr><td class="no">✗</td><td>不承诺收益。任何说「保证年化 XX%」的都是骗子。</td></tr>
      <tr><td class="no">✗</td><td>不代客操盘。不碰你的账户和资金。</td></tr>
      <tr><td class="no">✗</td><td>不卖策略。我自己的策略实盘在亏，卖给你就是骗人。</td></tr>
      <tr><td class="no">✗</td><td>不保证「改完就能赚」。我只能告诉你哪里可能有问题。</td></tr>
    </tbody>
  </table>
  <p style="color:var(--dim);font-size:14.5px">
    我见过太多人拿一份漂亮的回测曲线找钱。我做的事正好相反——
    <b style="color:var(--fg)">帮你找出那条曲线哪里在骗你。</b>
  </p>
</section>

<section>
  <h2>三件我能做的事</h2>

  <div class="card">
    <span class="price">800 – 2000 元</span>
    <h3>① 回测诊断</h3>
    <p class="meta">2–3 天 · 交付一份诊断书</p>
    <ul>
      <li>用<a href="./" style="color:var(--accent)">那 10 条</a>逐条过一遍</li>
      <li>告诉你哪几条没过、为什么、怎么改</li>
      <li><b>只要日收益序列，不用交源码</b></li>
      <li>首单可以免费，换一个案例和评价</li>
    </ul>
  </div>

  <div class="card">
    <span class="price">2000 – 5000 元</span>
    <h3>② 策略需求文档梳理</h3>
    <p class="meta">5–10 天 · 交付一份开发能直接干活的需求书</p>
    <ul>
      <li>把你脑子里那套交易思路，整理成无歧义的规格</li>
      <li>入场/出场/仓位/风控逐条写清，带参数和边界</li>
      <li>附验收标准 + 交付条款，避免和程序员扯皮</li>
      <li>不写代码、不做回测、不承诺收益</li>
    </ul>
    <p style="color:var(--dim);font-size:14px;margin:14px 0 0">
      这个需求市场价在 1 万左右（我见过真实挂牌 10500 元 / 10 天）。我先低价换案例。
    </p>
  </div>

  <div class="card">
    <span class="price">按项目</span>
    <h3>③ 数据清洗 / 脚本</h3>
    <p class="meta">Python · pandas · 爬虫 · 自动化</p>
    <ul>
      <li>复权重算、停牌处理、脏面板修复</li>
      <li>数据抓取、定时任务、报告自动生成</li>
      <li>Excel 自动化、文件批处理</li>
    </ul>
  </div>
</section>

<section>
  <h2>为什么可以找我</h2>
  <table>
    <thead><tr><th>项</th><th style="text-align:right">数字</th></tr></thead>
    <tbody>
      <tr><td>自建 A 股量化回测系统</td><td style="text-align:right">425 个 Python 文件</td></tr>
      <tr><td>代码量</td><td style="text-align:right">8.3 万行</td></tr>
      <tr><td>处理过的数据</td><td style="text-align:right">5374 只股票 · 2020–2026</td></tr>
      <tr><td>写过的策略分析报告</td><td style="text-align:right">100+ 份</td></tr>
      <tr><td>做过的统计检验</td><td style="text-align:right">配对 t / Bootstrap / 安慰剂对照</td></tr>
    </tbody>
  </table>
  <p>
    我自己的策略，用这 10 条查完的结果是：<b>8 段里 4 段亏损，对照组 64.5 分位，安慰剂检验 94%</b>。
  </p>
  <p><b>我没把它拿去卖。</b></p>
</section>

<div class="warn">
  <b>先说清楚代价：</b><br>
  诊断能告诉你问题在哪，但改不改得动，取决于你的策略本身有没有可修的空间。<br>
  我见过不少策略，查完的结论是「这条路走不通」——<b>这种时候我会直说，而不是给你一个能收费的修改方案。</b>
</div>

<section class="cta">
  <h2>怎么开始</h2>
  <p class="hint">不用客气，写清楚你的情况就行</p>

  <div class="mailbox">
    <span class="lbl">邮箱</span>
    <a href="mailto:1452259093@qq.com">1452259093@qq.com</a>
  </div>

  <ul style="color:#cfd5e0">
    <li>想做诊断 → 发我日收益序列（每行一个，如 <code>0.0123</code>）+ 一个对照基准</li>
    <li>想梳理需求 → 说清你脑子里那套规则，越乱越好，整理是我的活</li>
    <li>只是想问个问题 → 直接问，不用铺垫</li>
  </ul>
</section>

<div class="quote">
  回测能证明的只有「历史上没骗你」，不能证明「未来会兑现」。
  <b>任何说「保证年化 XX%」的，都是骗子。</b>
</div>

<footer>
  <p><a href="./">← 回到那 10 个问题</a></p>
</footer>

</div>
</body>
</html>
"""

os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("已生成 %s（%.1f KB）" % (OUT, os.path.getsize(OUT) / 1024))
