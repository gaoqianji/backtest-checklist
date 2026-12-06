# 回测自查清单 · 10 条

A 股 5374 只股票、2020–2026 真实数据上验证过的 10 个回测陷阱。

单页 HTML，无外部依赖，断网可用。

- `index.html` — 主页面
- `404.html` — GitHub Pages 的 404 兜底

## 部署到 GitHub Pages

```bash
gh auth login          # 首次需要
gh repo create backtest-checklist --public --source=. --push
gh api -X POST repos/:owner/backtest-checklist/pages \
  -f source[branch]=main -f source[path]=/
```

约 1 分钟后可访问：`https://<你的用户名>.github.io/backtest-checklist/`

## 本地预览

```bash
python -m http.server 8848
# 打开 http://127.0.0.1:8848
```

## 联系

1452259093@qq.com
