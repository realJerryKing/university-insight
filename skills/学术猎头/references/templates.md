# 输出模板参考

## 顶会扫描结果模板

```
📋 顶会扫描结果 — {会议} {年份} | {学校} | {方向}

共找到 {N} 篇论文，涉及 {M} 位研究者

━━━ 论文 1 ━━━
📄 {论文标题}
🏷️ {Oral/Spotlight/Poster} | 方向：{方向标签}
👤 作者：{作者1}(✦一作, {机构}) | {作者2}(✉通讯, {机构})
📊 引用数：{N}

━━━ 论文 2 ━━━
...

🏆 圈子速览（出现 2 次以上）
| 研究者 | 频次 | 机构 | 角色 | 总引用 |
|--------|------|------|------|--------|
| {姓名} | ×{N} | {机构} | {一作/通讯} | {引用数} |
```

## 学术质量信号卡模板

```
📊 学术质量信号卡 — {姓名} ({机构})

┌──────────────────────────────────────────────────────┐
│ 🔵 近3年高产 | 🟡 顶会近3年×5                        │
│ 🟢 一作强势（8篇）| 🟠 引用量极高 106,966             │
│ 🟣 资深学者（11年×70篇）| 最近发表：2025             │
└──────────────────────────────────────────────────────┘

关键指标：
• 总论文：{N} 篇（DBLP: {n1}, S2: {n2}）
• 顶会命中：{N} 篇（近3年：{n} 篇）
• 一作论文：{N} 篇
• 总引用：{N}
• 最高单篇引用：{N}（{论文标题}）
• h-index：{N}
• 最近发表：{年份}

🔗 Google Scholar: https://scholar.google.com/citations?hl=en&user={query}
🔗 DBLP: https://dblp.org/pid/{pid}
```

## 广播找人模板

```
📡 广播找人 — {姓名} ({机构})

🔗 搜索链接（15 渠道）：

| 渠道 | 链接 |
|------|------|
| 🔬 Google Scholar | [点击跳转](https://scholar.google.com/citations?hl=en&user={name}) |
| 📚 DBLP | [点击跳转](https://dblp.org/search?q={name}) |
| 🧠 Semantic Scholar | [点击跳转](https://semanticscholar.org/search?q={name}) |
| 📄 ArXiv | [点击跳转](https://arxiv.org/search/?query={name}&searchtype=author) |
| 💬 OpenReview | [点击跳转](https://openreview.net/search?term={name}) |
| 💻 GitHub | [点击跳转](https://github.com/search?q={name}&type=users) |
| 🤗 HuggingFace | [点击跳转](https://huggingface.co/search/full-text?q={name}) |
| 💼 LinkedIn | [点击跳转](https://linkedin.com/search/results/all/?keywords={name}) |
| 🔗 ResearchGate | [点击跳转](https://researchgate.net/search?q={name}) |
| 📖 ACM DL | [点击跳转](https://dl.acm.org/action/doSearch?AllField={name}) |
| 🐦 X/Twitter | [点击跳转](https://x.com/search?q={name}) |
| 📕 知网 | [点击跳转](https://cnki.net/search?q={name}) |
| 💡 知乎 | [点击跳转](https://zhihu.com/search?q={name}) |
| 📱 微信公众号 | [点击跳转](https://weixin.sogou.com/weixin?type=2&query={name}) |
| 🏠 个人主页 | [点击跳转](https://google.com/search?q=%22{name}%22+homepage+site:edu) |

📧 邮箱推断：
• {pattern1} — {机构}
• {pattern2} — {机构}

💡 确认邮箱：查看 ArXiv 论文页作者信息，或访问个人主页
```

## 邮箱格式模板（25+ 机构）

| 机构 | 域名 | 格式 |
|------|------|------|
| 清华大学 | mails.tsinghua.edu.cn | {last}{first}@mails.tsinghua.edu.cn |
| 北京大学 | pku.edu.cn | {first}@pku.edu.cn |
| 浙江大学 | zju.edu.cn | {first}@zju.edu.cn |
| 上海交通大学 | sjtu.edu.cn | {first}@sjtu.edu.cn |
| 香港大学 | hku.hk | {first}.{last}@hku.hk |
| 香港中文大学 | cuhk.edu.hk | {first}@cse.cuhk.edu.hk |
| 香港科技大学 | ust.hk | {first}@cse.ust.hk |
| 新加坡国立大学 | nus.edu.sg | {first}@comp.nus.edu.sg |
| 南洋理工大学 | ntu.edu.sg | {first}@ntu.edu.sg |
| MIT | mit.edu | {first}@mit.edu |
| Stanford | cs.stanford.edu | {last}@cs.stanford.edu |
| CMU | cs.cmu.edu | {first}.{last}@cs.cmu.edu |
| UC Berkeley | berkeley.edu | {first}@berkeley.edu |
| 哈佛大学 | harvard.edu | {first}@harvard.edu |
| 牛津大学 | ox.ac.uk | {first}.{last}@cs.ox.ac.uk |
| 剑桥大学 | cam.ac.uk | {first}.{last}@cl.cam.ac.uk |
| 帝国理工 | imperial.ac.uk | {first}.{last}@imperial.ac.uk |
| ETH Zurich | ethz.ch | {first}.{last}@inf.ethz.ch |
| EPFL | epfl.ch | {first}.{last}@epfl.ch |
| UIUC | illinois.edu | {first}@illinois.edu |
| Georgia Tech | gatech.edu | {first}@gatech.edu |
| 清华深圳 | sz.tsinghua.edu.cn | {first}@sz.tsinghua.edu.pk |
| 北大深圳 | pkusz.edu.cn | {first}@pkusz.edu.cn |
| 中科大 | ustc.edu.cn | {first}@ustc.edu.cn |
| 南京大学 | nju.edu.cn | {first}@nju.edu.cn |
| 复旦大学 | fudan.edu.cn | {first}@fudan.edu.cn |

## 候选人管理模板

```
📋 候选人管理面板

📊 统计概览
┌─────────────────────────────────────┐
│ 🟡 待跟进: {n1} | 🔵 已联系: {n2}  │
│ ⚫ 不合适: {n3} | 总计: {n_total}   │
└─────────────────────────────────────┘

📋 候选人列表（按 {筛选条件} 筛选）
| # | 姓名 | 机构 | 状态 | 方向 | h-index | 引用 | 备注 |
|---|------|------|------|------|---------|------|------|
| 1 | {name} | {aff} | 🟡 | {tags} | {h} | {cite} | {note} |
| 2 | {name} | {aff} | 🔵 | {tags} | {h} | {cite} | {note} |

📁 操作
• [E] 编辑备注
• [S] 更新状态
• [X] 导出 CSV
• [F] 按方向筛选
```
