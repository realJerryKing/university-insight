---
name: 学术猎头
description: 学术人才发现与研究员评估工具。覆盖 13 个 AI/CS 顶会（ICLR/ICML/NeurIPS/CVPR等）2018-2026 年论文数据，支持顶会论文扫描、作者学术画像、标题反查作者、15 渠道一键找人、候选人跟进管理。当用户提到顶会、会议论文、找作者、查导师、学术背景、论文扫描、ICLR、NeurIPS、CVPR、ICML、AAAI、ECCV、CoRL、ICRA、IROS、RSS、学术猎头、找人联系方式、邮箱推断、候选人管理、研究员评估、导师论文、学术质量、h-index、引用数、DBLP、Semantic Scholar、OpenReview时，务必使用此 Skill。也适用于"某方向有哪些活跃研究者"、"某校某方向发了哪些论文"、"怎么联系某位学者"等提问。
---

# 学术猎头 Skill

面向研究机构、博士招生、企业研究团队的学术人才发现工具。从顶会论文出发，定位目标研究者，评估学术质量，管理候选人跟进。

本 Skill 与「高校信息检索」和「校招助手」配合使用 — 本 Skill 专注个体研究者层面，高校和招聘层面请使用对应 Skill。

## 核心工作流

```
顶会扫描 → 发现候选人 → 作者找人核查背景 → 广播找人 → 标注跟进状态
```

## 五大能力

---

### 能力 A：顶会论文扫描

**触发词**：顶会扫描、会议论文、ICLR论文、NeurIPS哪些人发了、某校某方向论文

**支持的会议**（13 个，2018-2026 年数据）：

| 会议 | 全称 | 方向 | DBLP Key |
|------|------|------|----------|
| ICLR | International Conference on Learning Representations | 大模型/表示学习 | conf/iclr |
| ICML | International Conference on Machine Learning | 机器学习 | conf/icml |
| NeurIPS | Neural Information Processing Systems | 机器学习/神经科学 | conf/nips |
| CVPR | Computer Vision and Pattern Recognition | CV/视觉 | conf/cvpr |
| ICCV | International Conference on Computer Vision | CV/视觉 | conf/iccv |
| ECCV | European Conference on Computer Vision | CV/视觉 | conf/eccv |
| AAAI | Association for the Advancement of AI | AI综合 | conf/aaai |
| ACL | Association for Computational Linguistics | NLP/语言 | conf/acl |
| EMNLP | Empirical Methods in NLP | NLP/语言 | conf/emnlp |
| CoRL | Conference on Robot Learning | 机器人/具身 | conf/corl |
| ICRA | International Conference on Robotics and Automation | 机器人 | conf/icra |
| IROS | Intelligent Robots and Systems | 机器人 | conf/iros |
| RSS | Robotics: Science and Systems | 机器人 | conf/rss |

**快速方向分组**：
- 大模型：ICLR + ICML + NeurIPS + AAAI + ACL + EMNLP
- CV/具身/自驾：CVPR + ICCV + ECCV + CoRL + ICRA + IROS + RSS
- 机器人：CoRL + ICRA + IROS + RSS

**细分方向**（12 个）：LLM / 多模态 / VLA / 世界模型 / 生成扩散 / 具身 / 自驾 / 强化学习 / CV / 3D / 图学习 / 高效

**处理流程**：
1. 识别用户指定的会议、学校、方向、年份
2. 通过 DBLP API 查询论文：`https://dblp.org/search/publ/api?q=venue:{CONF}+year:{YEAR}&format=json&h=100`
3. 按目标学校过滤作者（参考 `references/school_codes.md` 中的机构名称映射）
4. 按方向关键词过滤论文标题
5. 识别一作（✦）和通讯作者（✉），统计活跃度（×n 出现次数）
6. 按结构化模板输出（参考 `references/templates.md`）

**输出格式**：
```
📋 顶会扫描结果 — {会议} {年份} | {学校} | {方向}

共找到 {N} 篇论文，涉及 {M} 位研究者

━━━ 论文 1 ━━━
📄 {论文标题}
🏷️ {Oral/Spotlight/Poster} | 方向：{方向标签}
👤 作者：{作者1}(✦一作, {机构}) | {作者2}(✉通讯, {机构})
📊 引用数：{N}（数据来源：S2/Papercopilot）

━━━ 论文 2 ━━━
...

🏆 圈子速览（出现 2 次以上）
| 研究者 | 频次 | 机构 | 角色 |
|--------|------|------|------|
| {姓名} | ×{N} | {机构} | {一作/通讯} |
```

---

### 能力 B：作者找人 & 学术画像

**触发词**：找作者、查导师、某人发表、学术背景、h-index、引用数

**数据源**：DBLP + Semantic Scholar 并行查询，结果合并去重

**处理流程**：
1. 接收姓名输入（中文拼音、英文全名均可）
2. **自动生成姓名变体**：输入「luo ping」→ 同时尝试「Luo Ping」「Ping Luo」等顺序组合，解决中文拼音倒序问题
3. 并行查询 DBLP 和 Semantic Scholar：
   - DBLP：`https://dblp.org/search/author/api?q={NAME}&format=json`
   - S2：`https://api.semanticscholar.org/graph/v1/author/search?query={NAME}&fields=papers,hIndex,citationCount,affiliations`
4. 结果合并去重，DBLP 优先、S2 补充（蓝色标注来源）
5. 选定作者后加载全部发表列表（DBLP + S2 + OpenReview 三源合并去重）
6. 生成**学术质量信号卡**

**学术质量信号卡**（6 个维度）：

| 维度 | 说明 | 标签示例 |
|------|------|----------|
| 总论文数 | 全部发表数量 | 资深学者（11年×70篇） |
| 顶会命中 | 顶会论文数（含近3年细分） | 顶会近3年×5 |
| 一作论文 | 一作数量（仅 S2 有数据） | 一作强势（8篇） |
| 总引用 | 所有论文引用总和 | 引用量极高 106,966 |
| 最高单篇引用 | 被引最多的论文 | 单篇最高引 12,000 |
| 最近发表年 | 最新论文年份 | 近3年持续活跃 / 近期无新产出 |

**定性标签颜色**：
- 🔵 产出活跃度：近3年高产 / 近3年持续活跃 / 近期无新产出
- 🟡 顶会表现：顶会近3年×N / 顶会累计×N
- 🟢 一作能力：一作强势（N篇）
- 🟠 引用影响力：引用量极高 N / 单篇最高引 N
- 🟣 职业阶段：资深学者（N年×M篇）/ 早期阶段（N年×M篇）

**输出格式**：
```
🔍 作者找人结果 — {姓名}

👤 候选人列表
| # | 姓名 | 机构 | 论文数 | h-index | 来源 |
|---|------|------|--------|---------|------|
| 1 | {姓名} | {机构} | {N} | {N} | DBLP |
| 2 | {姓名} | {机构} | {N} | {N} | S2 |

📊 学术质量信号卡 — {选定作者}
┌─────────────────────────────────────────┐
│ 🔵 近3年高产 | 🟡 顶会近3年×5          │
│ 🟢 一作强势（8篇）| 🟠 引用量极高 106,966 │
│ 🟣 资深学者（11年×70篇）                 │
└─────────────────────────────────────────┘

📄 发表列表（按年份，支持年份筛选）
| 年份 | 论文 | 会议 | 角色 | 引用 |
|------|------|------|------|------|
| 2025 | {标题} | ICLR | ✦一作 | 45 |
| 2024 | {标题} | NeurIPS | 合著 | 120 |

🔗 Google Scholar: https://scholar.google.com/citations?hl=en&user={query}
```

---

### 能力 C：标题找人

**触发词**：这篇论文谁写的、标题找人、论文作者

**处理流程**：
1. 接收论文标题关键词
2. DBLP 查询：`https://dblp.org/search/publ/api?q={TITLE_KEYWORDS}&format=json`
3. 返回论文信息和完整作者列表
4. 点名字可跳转到「能力 B：作者找人」获取详细画像
5. 补充 ArXiv 直搜：`https://arxiv.org/search/?query={TITLE}&searchtype=all`

**输出格式**：
```
📄 标题找人 — {关键词}

匹配论文：
| 论文 | 会议 | 年份 | 作者 |
|------|------|------|------|
| {标题} | {会议} | {年份} | {作者列表} |

选择作者查看详情，或输入新关键词继续搜索。
```

---

### 能力 D：广播找人（15 渠道）

**触发词**：找人联系方式、怎么联系、邮箱推断、广播、社交媒体

**15 个搜索渠道**：

| # | 渠道 | URL 模板 | 用途 |
|---|------|----------|------|
| 1 | Google Scholar | `scholar.google.com/citations?q={name}` | 学术引用总览 |
| 2 | DBLP | `dblp.org/search?q={name}` | CS 发表记录 |
| 3 | Semantic Scholar | `semanticscholar.org/search?q={name}&sort=relevance` | 引用+影响力 |
| 4 | ArXiv | `arxiv.org/search/?query={name}&searchtype=author` | 预印本 |
| 5 | OpenReview | `openreview.net/search?term={name}&content=all` | 审稿+讨论 |
| 6 | GitHub | `github.com/search?q={name}&type=users` | 代码+工程能力 |
| 7 | HuggingFace | `huggingface.co/search/full-text?q={name}` | 模型+数据集 |
| 8 | LinkedIn | `linkedin.com/search/results/all/?keywords={name}` | 职业背景 |
| 9 | ResearchGate | `researchgate.net/search?q={name}` | 学术社交 |
| 10 | ACM DL | `dl.acm.org/action/doSearch?AllField={name}` | ACM 论文 |
| 11 | X/Twitter | `x.com/search?q={name}` | 技术观点 |
| 12 | 知网 | `cnki.net/search?q={name}` | 中文论文 |
| 13 | 知乎 | `zhihu.com/search?q={name}` | 技术讨论 |
| 14 | 微信公众号 | `weixin.sogou.com/weixin?type=2&query={name}` | 中文技术文章 |
| 15 | 个人主页 | `google.com/search?q="{name}" homepage site:edu` | 个人页面 |

**邮箱推断**：输入姓名 + 机构关键词 → 生成常见邮箱格式

| 机构 | 邮箱模式 | 示例 |
|------|----------|------|
| Tsinghua | {last}{first}@mails.tsinghua.edu.cn | zhangsan@mails.tsinghua.edu.cn |
| HKU | {first}.{last}@hku.hk | san.zhang@hku.hk |
| CUHK | {first}@cse.cuhk.edu.hk | san@cse.cuhk.edu.hk |
| MIT | {first}@mit.edu | san@mit.edu |
| Stanford | {last}@cs.stanford.edu | zhang@cs.stanford.edu |
| CMU | {first}.{last}@cs.cmu.edu | san.zhang@cs.cmu.edu |
| ... | （25+ 机构模板，详见 `references/templates.md`） | |

**输出格式**：
```
📡 广播找人 — {姓名} ({机构})

🔗 搜索链接（点击跳转）：
| 渠道 | 链接 |
|------|------|
| Google Scholar | [scholar.google.com/...] |
| DBLP | [dblp.org/...] |
| ... | ... |

📧 邮箱推断：
• {first}.{last}@{domain} — {机构}
• {last}{first}@{domain} — {机构}

💡 建议：通过 ArXiv 论文页确认邮箱，或查看个人主页获取最新联系方式。
```

---

### 能力 E：候选人管理

**触发词**：标记候选人、导出CSV、跟进状态、候选人列表、候选管理

**候选人数据文件**：`data/candidates.csv`

**数据结构**：
| 字段 | 说明 |
|------|------|
| name | 姓名 |
| affiliation | 机构 |
| status | 🟡待跟进 / 🔵已联系 / ⚫不合适 |
| notes | 备注 |
| papers | 相关论文数 |
| citations | 总引用 |
| h_index | h-index |
| top_venues | 顶会命中数 |
| last_active | 最近发表年 |
| tags | 研究方向标签 |
| email | 推断邮箱 |
| updated_at | 更新时间 |

**操作**：
1. **添加候选人**：从能力 A/B/C 的结果中选取，写入 CSV
2. **更新状态**：修改 status 和 notes 字段
3. **查看列表**：读取 CSV，按状态/机构/方向筛选
4. **导出 CSV**：生成可导入飞书多维表格的 CSV 文件
5. **统计概览**：按状态/机构/方向统计候选人分布

**输出格式**：
```
📋 候选人管理

📊 概览
| 状态 | 数量 |
|------|------|
| 🟡 待跟进 | {N} |
| 🔵 已联系 | {N} |
| ⚫ 不合适 | {N} |
| 总计 | {N} |

📋 候选人列表
| 姓名 | 机构 | 状态 | 方向 | h-index | 备注 |
|------|------|------|------|---------|------|
| {name} | {aff} | 🟡 | {tags} | {N} | {notes} |

📁 导出路径：data/candidates_export_{date}.csv
```

---

## 与高校信息检索 Skill 的联动

- 查询某校某方向的活跃研究者时，先用「高校信息检索」确认该校学科实力（A+ 学科等），再用本 Skill 扫描论文
- 校招场景：「校招助手」推荐目标校后，可用本 Skill 找到该校具体的研究者/导师
- 人才排名场景：如已导入员工数据，可交叉验证候选者学校在人才排名中的表现

## 参考文件

| 文件 | 内容 | 何时读取 |
|------|------|----------|
| `references/conferences.md` | 13 个顶会详细元数据 | 查询具体会议时 |
| `references/api_endpoints.md` | DBLP/S2/OpenReview API 用法 | 执行 API 查询时 |
| `references/school_codes.md` | 40+ 目标学校名称映射 | 过滤学校时 |
| `references/templates.md` | 输出模板和邮箱格式 | 生成报告时 |

## 约束

- 学术数据来自公开 API（DBLP/S2），引用数可能有几个月延迟
- 引用数 -1 表示未收录，数量级参考用
- 姓名搜索建议用英文全名；中文拼音会自动尝试变体
- 不存储个人隐私信息，候选人数据仅保留公开学术信息
- 备注数据存在本地文件，建议定期导出备份
