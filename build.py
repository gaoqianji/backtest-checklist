#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
把「回测自查清单16条」做成单页 HTML。
- 无外部依赖（不加载 CDN，断网也能看）
- 手机端可读
- 可打印
"""
import os

OUT = r"E:\ai\dsh\site\index.html"

ITEMS = [
    {
        "n": 1,
        "title": "你的 t 值，除以 √H 了吗",
        "lead": "如果你用的是「连续起点」回测（每天都开一个新回测），<b>样本是重叠的</b>。",
        "body": """
<p>H 日持有期，相邻样本重叠 H 倍，t 值虚高约 √H 倍：</p>
<pre><code>H=13 → t 虚高 3.6 倍
H=20 → t 虚高 4.5 倍</code></pre>
<p>我实测过：<b>677 个日收益，持有 13 天，有效独立样本只有 52 个。</b></p>
<div class="ask">问：你报的那个 t 值，校正过吗？</div>
""",
    },
    {
        "n": 2,
        "title": "换个起点，结论还成立吗",
        "lead": "这是最容易骗人的一条。<b>同一套策略，只改开始日期，年化能差一倍。</b>",
        "body": """
<p>我测了 13 个相位（起点错开 1 个交易日）：</p>
<table>
<thead><tr><th>相位</th><th>年化</th></tr></thead>
<tbody>
<tr><td>最好</td><td class="pos">+43.17%</td></tr>
<tr><td>中位</td><td class="pos">+33.54%</td></tr>
<tr><td>最差</td><td class="pos">+25.25%</td></tr>
</tbody></table>
<p>标准差 <b>6.26pp</b>。</p>
<p>更扎心的是：<b>换到另一个起点，我的「3 仓比 4 仓好」直接反转成「4 仓更好」。</b></p>
<div class="ask">问：你报的年化，是最好起点、最差起点，还是 13 个起点的中位数？</div>
<p class="note">只有单点结果的，那个数字基本没有参考价值。</p>
""",
    },
    {
        "n": 3,
        "title": "你的对照组，和策略是同一类吗",
        "lead": "很多「策略有效」的结论，是拿策略和不合适的基准比出来的。",
        "body": """
<p>我做过一个<b>选股</b>策略，用上证指数当对照，跑出 64.5 分位——看起来「优于基准」。</p>
<p>但后来发现：<b>选股策略用指数比，只能说明它跟着大盘涨；不能说明它会选股。</b></p>
<div class="ask">问：</div>
<ul>
<li>选股策略 vs 指数 → 比的是选股能力</li>
<li>择时策略 vs 买入持有 → 比的是择时能力</li>
<li><b>选股策略 vs 随机择时 → 没有意义</b></li>
</ul>
""",
    },
    {
        "n": 4,
        "title": "剔除最好的几天，还剩多少",
        "lead": "<b>如果收益靠少数几天撑起来，那不是策略，是运气。</b>",
        "body": """
<p>我的一份回测，+37.81% 的收益里，最好的连续 5 天贡献了 <b>17.55pp（占 46%）</b>。</p>
<p>剔除这 5 天，剩下三年多只赚 20%。</p>
<div class="ask">问：把收益最高的 5 天拿掉，还剩多少？</div>
<p class="note">两种口径都要算：单日 Top5、连续 5 天整段。对趋势策略，连续段口径更公平。</p>
""",
    },
    {
        "n": 5,
        "title": "切成 8 段不重叠区间，有几段是亏的",
        "lead": "<b>把回测区间切成 8 段互不重叠的连续区间，每段单独看。</b>",
        "body": """
<p>我一份 2024-2026 的回测：</p>
<table>
<thead><tr><th>段</th><th>收益</th></tr></thead>
<tbody>
<tr><td>1</td><td class="neg">−1.72%</td></tr>
<tr><td>2</td><td class="neg">−7.30%</td></tr>
<tr><td>3</td><td class="neg">−6.99%</td></tr>
<tr><td>4</td><td class="neg">−9.92%</td></tr>
<tr><td>5</td><td class="pos">+34.08%</td></tr>
<tr><td>6</td><td class="pos">+29.50%</td></tr>
<tr><td>7</td><td class="pos">+3.40%</td></tr>
<tr><td>8</td><td class="pos">+0.38%</td></tr>
</tbody></table>
<p><b>前 4 段全亏。收益几乎全来自第 5、6 两段。</b></p>
<div class="ask">问：8 段里几段赚钱？只有 2-3 段的，说明它只在特定行情有效。</div>
""",
    },
    {
        "n": 6,
        "title": "手续费和滑点，加够了吗",
        "lead": "<b>很多回测的滑点假设是 0，或者 0.05%。A 股真实成本远不止。</b>",
        "body": """
<p>我踩过的坑：假设「每日 1 笔交易」，成本加到 <b>0.05%/笔</b> 就转负。</p>
<p>但真实频率是 <b>0.152 笔/日</b>（103 笔 / 678 天）。修正后，成本加到 <b>0.30%/笔</b> 才转负。</p>
<p><b>同一个策略，交易频率算错 6.6 倍，结论完全相反。</b></p>
<div class="ask">问：</div>
<ul>
<li>每日平均几笔？（总笔数 ÷ 总天数，不是猜）</li>
<li>佣金、印花税、滑点各算多少？</li>
<li>卖出印花税 0.05% 算了吗？</li>
</ul>
""",
    },
    {
        "n": 7,
        "title": "最差的那一年，你亏多少",
        "lead": "只看总收益会漏掉最关键的信息：<b>你能不能拿住。</b>",
        "body": """
<p>我一份回测年化 33.5%，但最大回撤 <b>−44%</b>。</p>
<p>2 万本金会跌到 1.1 万。<b>那 6 个半月里，你还会继续执行吗？</b></p>
<div class="ask">问：最大回撤多少？持续多久？你扛得住吗？</div>
""",
    },
    {
        "n": 8,
        "title": "你的因子，做过随机对照吗",
        "lead": "<b>从 5 个变体里挑出最好的那个，然后当成「发现」——这是最常见的自欺。</b>",
        "body": """
<p>我做过一个变体，年化 46.7%（基准 39.7%），六关检验全过。</p>
<p>但我去查了那个因子本身：</p>
<pre><code>因子在全池 10 档的区分度：+0.08%，t = +0.14   ← 零信息
把因子打乱后重跑 10 次：均值 34.1%，区间 27.8~43.4%</code></pre>
<p><b>46.7% 只比随机最高值高 3.2pp，而且它还是从 5 个变体里挑出来的。</b></p>
<div class="ask">问：把关键因子随机打乱重跑 10 次，你的结果落在哪个分位？</div>
""",
    },
    {
        "n": 9,
        "title": "样本外，衰减了多少",
        "lead": "<b>用前 70% 调参，后 30% 验证。这是最低要求。</b>",
        "body": """
<p>我的策略样本内年化 30.7%，样本外 18.7%，<b>衰减到 61%</b>——这是正常范围。</p>
<p>低于 30% 就要警惕：说明参数是拟合的。</p>
<div class="ask">问：样本外 / 样本内 = 多少？</div>
<p class="note">陷阱：如果策略前段长期空仓，固定 70/30 切分会给出荒谬结论。先剔除前导空仓段再切。</p>
""",
    },
    {
        "n": 10,
        "title": "你的资金利用率是多少",
        "lead": "<b>这是小资金最容易踩的坑，而且几乎没人提。</b>",
        "body": """
<p>我用 2 万本金设计「持 20 只等权」，每份 1000 元。</p>
<p>但 A 股一手 100 股，<b>股价超过 10 元的股票，一手都买不起</b>。</p>
<p>实测：这个配置平均只买进 <b>4~5 只</b>，<b>70~80% 的钱躺在账上不动</b>。</p>
<p>放大到 100 万、真正能满仓 20 只时，同一个策略年化从 42% 掉到 <b>20%</b>。</p>
<div class="ask">问：</div>
<ul>
<li>平均实际投入 / 总资金 = 多少？</li>
<li>有没有因为「一手买不起」漏掉标的？</li>
<li>你报的收益，是靠「只买进几只低价股」的集中赌博，还是靠策略本身？</li>
</ul>
""",
    },
]


def build():
    cards = []
    for it in ITEMS:
        cards.append("""
<section class="card" id="q%d">
  <div class="num">%02d</div>
  <h2>%s</h2>
  <p class="lead">%s</p>
  %s
</section>""" % (it["n"], it["n"], it["title"], it["lead"], it["body"]))

    toc = "".join(
        '<a href="#q%d"><span>%02d</span>%s</a>' % (it["n"], it["n"], it["title"])
        for it in ITEMS
    )

    html = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>你的回测可能从一开始就是错的 · 16 个问题</title>
<style>
:root{
  --bg:#0f1115; --card:#171a21; --fg:#e6e8ee; --dim:#9aa3b2;
  --line:#262b36; --accent:#5eead4; --pos:#4ade80; --neg:#f87171;
}
*{box-sizing:border-box}
body{
  margin:0; background:var(--bg); color:var(--fg);
  font:16px/1.75 -apple-system,BlinkMacSystemFont,"PingFang SC","Microsoft YaHei",sans-serif;
  -webkit-font-smoothing:antialiased;
}
.wrap{max-width:760px;margin:0 auto;padding:0 20px}
header{padding:72px 0 40px;border-bottom:1px solid var(--line)}
h1{font-size:30px;line-height:1.35;margin:0 0 18px;letter-spacing:-.02em}
@media(max-width:520px){h1{font-size:24px}}
.sub{color:var(--dim);font-size:15px}
.intro{margin:32px 0;padding:22px 24px;background:var(--card);
  border-left:3px solid var(--accent);border-radius:0 8px 8px 0}
.intro p{margin:0 0 12px}
.intro p:last-child{margin:0}
nav{margin:36px 0 8px}
nav a{display:flex;gap:12px;padding:9px 12px;color:var(--fg);text-decoration:none;
  border-radius:6px;font-size:15px;transition:background .15s}
nav a:hover{background:var(--card)}
nav a span{color:var(--accent);font-variant-numeric:tabular-nums;flex:none;
  font-size:13px;padding-top:2px}
.card{background:var(--card);border-radius:12px;padding:26px 26px 22px;
  margin:22px 0;border:1px solid var(--line)}
.card .num{color:var(--accent);font-size:13px;letter-spacing:.12em;
  font-variant-numeric:tabular-nums;margin-bottom:8px}
.card h2{font-size:20px;margin:0 0 14px;line-height:1.4}
.lead{color:#cfd5e0;margin:0 0 16px}
.card p{margin:0 0 13px}
.card ul{margin:0 0 14px;padding-left:22px}
.card li{margin:6px 0}
b{color:#fff;font-weight:600}
pre{background:#0b0d11;border:1px solid var(--line);border-radius:8px;
  padding:14px 16px;overflow-x:auto;margin:0 0 14px;font-size:13.5px;line-height:1.6}
code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;color:#c9d1d9}
table{width:100%;border-collapse:collapse;margin:0 0 16px;font-size:14.5px}
th,td{text-align:left;padding:7px 10px;border-bottom:1px solid var(--line)}
th{color:var(--dim);font-weight:500;font-size:13px}
td:last-child,th:last-child{text-align:right;font-variant-numeric:tabular-nums}
.pos{color:var(--pos)}
.neg{color:var(--neg)}
.ask{background:#0b0d11;border-left:3px solid var(--accent);
  padding:12px 16px;border-radius:0 6px 6px 0;margin:16px 0 6px;font-weight:600}
.note{color:var(--dim);font-size:14px;margin-top:10px}
.fast{margin:48px 0;padding:26px;background:linear-gradient(180deg,#1a1f28,#171a21);
  border-radius:12px;border:1px solid var(--line)}
.fast h2{margin:0 0 18px;font-size:20px}
.fast ol{margin:0;padding-left:22px}
.fast li{margin:12px 0}
.fast .r{color:var(--neg);font-size:14px;display:block;margin-top:3px}
footer{margin:56px 0 80px;padding-top:28px;border-top:1px solid var(--line);
  color:var(--dim);font-size:14.5px}
footer p{margin:0 0 12px}
.quote{margin:40px 0;padding:22px 24px;background:var(--card);border-radius:10px;
  border:1px solid var(--line);font-size:15.5px;color:#cfd5e0}
.quote b{display:block;margin-top:8px;color:#fff}
.contact{margin:48px 0 0;padding:30px 28px;border-radius:12px;
  background:linear-gradient(135deg,#1b2530,#171a21);
  border:1px solid #2b3a47}
.contact h2{margin:0 0 6px;font-size:20px}
.contact .hint{color:var(--dim);font-size:14px;margin:0 0 22px}
.mailbox{display:flex;align-items:center;gap:14px;flex-wrap:wrap;
  background:#0b0d11;border:1px solid var(--line);border-radius:10px;
  padding:16px 20px;margin-bottom:18px}
.mailbox .lbl{color:var(--dim);font-size:13px;flex:none}
.mailbox a{color:var(--accent);font-size:17px;text-decoration:none;
  font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;
  word-break:break-all}
.mailbox a:hover{text-decoration:underline}
.contact ul{margin:0;padding-left:20px;color:#cfd5e0;font-size:15px}
.contact li{margin:8px 0}
</style>
</head>
<body>
<div class="wrap">

<header>
  <h1>你的回测可能从一开始就是错的<br>10 个问题，问一遍就知道</h1>
  <p class="sub">A 股 5374 只股票 · 2020–2026 真实数据 · 所有数字可复现</p>
</header>

<div class="intro">
  <p>我写了一套 A 股量化回测系统，425 个 Python 文件，8 万行代码，带基准断言——改一行代码，核心指标对不上就报错。</p>
  <p>我用它查了自己的策略，结论是：<b>8 段区间里 4 段亏损，收益几乎全部来自其中两段。</b></p>
  <p>那份回测报告里写着年化 33.5%。<b>但我知道它只在特定行情下成立。</b></p>
  <p>下面这 16 个问题，是我踩过的坑。你可以拿它查自己的策略，也可以拿它查别人卖给你的策略。</p>
  <p style="color:var(--dim)">不用看源码，问对问题就够了。</p>
</div>

<div style="margin:32px 0;padding:24px;background:linear-gradient(135deg,#16202a,#1a2430);border:1px solid #2a3a48;border-radius:12px;text-align:center">
  <p style="margin:0 0 6px;font-size:17px;font-weight:700">不想一条条对？让计算器帮你查</p>
  <p style="margin:0 0 16px;font-size:14px;color:var(--dim)">填 5 个数字，自动跑完这 16 门，输出三个能对外说的数字</p>
  <a href="calc.html" style="display:inline-block;padding:13px 30px;background:#5eead4;color:#0f1115;text-decoration:none;border-radius:8px;font-weight:700;font-size:15px">打开回测审计计算器 →</a>
  <p style="margin:14px 0 0;font-size:12px;color:#6b7280">纯本地计算，数据不上传</p>
</div>

<nav>__TOC__</nav>

__CARDS__

<section class="fast">
  <h2>三条速判（懒得逐条查就用这个）</h2>
  <ol>
    <li>换个起点还成立吗
      <span class="r">答「没测过」→ 这份回测不能信</span></li>
    <li>8 段里几段亏
      <span class="r">答「没切过」→ 他没做过稳健性检验</span></li>
    <li>资金利用率多少
      <span class="r">答「没算过」→ 收益可能是「只买了几只票」的运气</span></li>
  </ol>
</section>

<footer>
  <p><b style="color:var(--fg)">关于我</b></p>
  <p>我自己写了一套 A 股量化回测系统（425 个 Python 文件、8.3 万行），用上面这些方法查过自己的策略。</p>
  <p><b style="color:var(--fg)">结果是：8 段里 4 段亏损，对照组 64.5 分位，安慰剂检验 94%。</b></p>
  <p><b style="color:var(--fg)">我没把它拿去卖。</b></p>
  <p>这份清单你可以随便用。如果查完有具体问题，可以找我聊。</p>
</footer>

<section class="contact" id="contact">
  <h2>有问题可以找我</h2>
  <p class="hint">不用客气，写清楚你的情况就行</p>

  <div class="mailbox">
    <span class="lbl">邮箱</span>
    <a href="mailto:1452259093@qq.com">1452259093@qq.com</a>
  </div>

  <ul>
    <li>想让我帮你看一份回测报告 —— 把收益曲线或日收益序列发我</li>
    <li>上面 10 条里某条没看懂 —— 说清是哪条、你卡在哪</li>
    <li>发现这份清单有错 —— 欢迎直接指出，我更想被证明是错的</li>
  </ul>

  <p style="margin:20px 0 0;font-size:15px">
    <a href="./service.html" style="color:var(--accent);text-decoration:none">
      我能帮你做什么（回测诊断 / 需求梳理 / 数据清洗）→
    </a>
  </p>
</section>

<div class="quote">
  回测能证明的只有「历史上没骗你」，不能证明「未来会兑现」。
  <b>任何说「保证年化 XX%」的，都是骗子。</b>
</div>

</div>
</body>
</html>
"""
    html = html.replace("__TOC__", toc).replace("__CARDS__", "\n".join(cards))

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("已生成 %s（%.1f KB）" % (OUT, os.path.getsize(OUT) / 1024))


if __name__ == "__main__":
    build()
