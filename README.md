<div align="center">

# 🎓 全球高校洞察系统

**337 所高校 · 5 大 Skill · 三级人才定位 · 学术猎头 · 本地 HTML 看板**

[![收录于 JerryKing's Trove](https://img.shields.io/badge/收录于-JerryKing's%20Trove-blue)](https://github.com/realJerryKing/JerryKing-s-Trove)
[![OpenCode](https://img.shields.io/badge/OpenCode-Compatible-blue.svg)](https://github.com/sst/opencode)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-purple.svg)](https://docs.anthropic.com/en/docs/claude-code)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> 让 AI Agent 成为你的高校情报 + 人才分析 + 学术猎头助手

</div>

---

## 📢 项目简介

本项目是 [全球高校信息检索 Skill](https://github.com/realJerryKing/university-info-skill) 的升级版，在原有 3 个 Skill 的基础上新增了**产粮地图**和**学术猎头**，并配套了本地 HTML 数据看板。

**核心能力：**

- 高校信息检索 — 30 种查询类型，337 所高校，软科+QS 双排名
- 择校分析 — 考研难度评估、院校对比、性价比推荐（冲/稳/保）
- 校招助手 — 目标校三梯队筛选、6 章策略报告、ROI 估算
- 产粮地图 — 三级定位：高校 → 学院 → 专业，精确到院系级人才产出
- 学术猎头 — 13 顶会论文扫描、作者学术画像、15 渠道找人、候选人管理

---

## 🚀 安装

```bash
mkdir -p ~/.opencode/skills
git clone https://github.com/realJerryKing/university-insight.git /tmp/university-insight
cp -r /tmp/university-insight ~/.opencode/skills/university-insight
bash ~/.opencode/skills/university-insight/install.sh
```

安装后自动注册五个 Skill + 复制 HTML 看板到 `~/university-insight-pages/`。

更新：`cd ~/.opencode/skills/university-insight && git pull`

---

## 🏛️ Skill 1：高校信息检索

**开箱即用** · 无需额外数据

覆盖 148 所中国高校（含全部 147 所双一流）+ 189 所国际高校（27 个国家）。

**30 种查询类型：**

| 类别 | 查询示例 |
|------|----------|
| 基础信息 | "清华大学是什么层次？" |
| 学科实力 | "北大有哪些 A+ 学科？" |
| 就业质量 | "浙大就业率多少？" |
| 科研水平 | "哈工大有哪些实验室？" |
| 师资实力 | "中科大有多少院士？" |
| 录取分数 | "清华在浙江多少分？" |
| 高校对比 | "复旦和上交哪个好？" |
| 排名查询 | "软科排名 TOP 10" |
| 学术会议 | "NeurIPS 什么级别？" |
| 竞赛赛事 | "挑战杯是什么？" |
| 国际高校 | "MIT 的 QS 排名？" |
| 留学择校 | "CS 硕士去美国哪些学校？" |
| 学科排名 | "计算机全球 TOP 10？" |
| 学费查询 | "留学英国多少钱？" |
| ... | 共 30 种 |

**数据来源：**

| 数据 | 来源 | 量级 |
|------|------|------|
| 学科评估 | 教育部第四轮 | 1483 条（95 学科） |
| 软科排名 | ShanghaiRanking | 239 所 |
| QS 排名 | QS 2026 | 189 所国际 + 中国高校 |
| 录取分数 | 各省教育考试院 | SQLite 数据库 |
| 就业数据 | 各校就业质量报告 | 39 所 985 |

**别名支持：** 内置 284 个别名映射（"北大"→"北京大学"，"MIT"→"Massachusetts Institute of Technology"等）。

---

## 📚 Skill 2：择校分析

**开箱即用** · 覆盖 15 个热门专业

| 功能 | 说明 |
|------|------|
| 考研择校 | 输入专业+本科背景，评估难度四级（极难/较难/中等/适中），按冲刺/稳妥/保底推荐 |
| 院校对比 | 2-3 校多维度对比：学科/就业/科研/师资/国际化，雷达图输出 |
| 性价比推荐 | 输入分数+偏好，综合排名/学科/就业/城市，输出性价比指数 |
| 择校报告 | 一键生成结构化分析报告 |

---

## 💼 Skill 3：校招助手

**开箱即用** · 覆盖 15 个行业

| 功能 | 说明 |
|------|------|
| 目标校筛选 | 输入行业+岗位，按核心校/重点校/储备校三梯队推荐 |
| 策略报告 | 6 章完整报告：目标定位、院校清单、各校分析、排期、ROI、风险建议 |
| ROI 估算 | 招聘漏斗：宣讲→投递→面试→Offer→入职，按 985/211 分层 |
| 毕业生流向 | 城市/行业流向 TOP10、代表性雇主、薪资分布 |
| 海外校招 | 美国/英国/亚太目标校推荐，含差旅成本估算 |
| 海归评估 | 海外学历对标国内同级别高校，认可度分析 |

**数据：** `recruitment.json`（行业→目标校映射、ROI 模型）+ `talent_flow.csv`（41 条毕业生流向数据）。

---

## 🗺️ Skill 4：产粮地图

**需导入员工数据** · 三级定位：高校 → 学院 → 专业

### 三级定位

| 级别 | 触发词 | 输出 |
|------|--------|------|
| 高校级 | "哪些学校毕业的工程师表现好" | 学校排名 TOP N |
| 学院级 | "清华哪个学院产出高" | 计算机学院 > 电子工程系 > ... |
| 专业级 | "计算机专业哪些学校强" | 清华计算机 > 北大计算机 > ... |

### 6 维指标体系

| 指标 | 权重 | 说明 |
|------|------|------|
| 专业能力 | 20% | 岗位核心技能 |
| AI 能力 | 20% | AI 工具使用与协作能力 |
| 绩效表现 | 15% | 任务产出与项目贡献 |
| 潜力与成长 | 25% | 学习能力、适应性、成长速度 |
| 文化适配 | 10% | 价值观匹配、团队融入 |
| 业务贡献 | 10% | 收入/成本/客户满意度贡献 |

### 9 类岗位

技术类 · 产品类 · 设计类 · 研发类 · 生产类 · 运营类 · 市场类 · 职能类 · 管理类

### 数据导入

**必填字段：**

| 字段 | 说明 | 示例 |
|------|------|------|
| employee_id | 员工ID | EMP001 |
| university | 毕业院校 | 清华大学 |
| college | 学院 | 计算机学院（可选，无则按 major 推断） |
| major | 专业 | 计算机科学与技术 |
| degree | 学历 | 本科/硕士/博士 |
| hire_date | 入职日期 | 2023-07-01 |
| department | 部门 | 技术部 |
| position | 岗位名称 | 软件工程师 |
| position_type | 岗位类型 | 技术类 |

**可选字段：** ability_score, ai_capability_score, performance_score, potential_score, culture_fit_score, business_contribution_score（均为 0-100）

**学院推断：** 无 college 字段时，按 major 自动推断（30+ 规则：计算机→计算机学院，电子→电子工程学院，经济→经济学院...）

**模板：** `data/templates/employee_basic.csv`

**导入方式：**
```
> 我要导入员工数据，文件在 /path/to/employees.csv
```

**排名生成：**
```bash
python skills/产粮地图/scripts/calculate_metrics.py --input employees.csv
python skills/产粮地图/scripts/generate_rankings.py
```

---

## 🔬 Skill 5：学术猎头

**API 驱动** · 实时查询 DBLP + Semantic Scholar

### 五大能力

| 能力 | 说明 |
|------|------|
| 📄 顶会论文扫描 | 按会议×学校×方向筛选，13 个顶会 2018-2026 |
| 👤 作者找人 | DBLP + S2 并行查询，6 维学术质量信号卡 |
| 🔎 标题找人 | 输入标题关键词，返回论文和作者列表 |
| 📡 广播找人 | 15 渠道一键跳转 + 25 机构邮箱推断 |
| 📋 候选人管理 | 状态追踪（🟡待跟进/🔵已联系/⚫不合适）+ CSV 导出 |

### 13 个顶会

| 类别 | 会议 |
|------|------|
| 大模型 | ICLR, ICML, NeurIPS, AAAI, ACL, EMNLP |
| CV/视觉 | CVPR, ICCV, ECCV |
| 机器人 | CoRL, ICRA, IROS, RSS |

### 学术质量信号卡（6 维）

| 维度 | 标签示例 |
|------|----------|
| 产出活跃度 | 🔵 近3年高产 / 近期无新产出 |
| 顶会表现 | 🟡 顶会近3年×5 / 顶会累计×23 |
| 一作能力 | 🟢 一作强势（8篇） |
| 引用影响力 | 🟠 引用量极高 106,966 |
| 职业阶段 | 🟣 资深学者（11年×70篇） |
| 最近活跃 | 最近发表：2025 |

### 15 渠道广播

Google Scholar · DBLP · Semantic Scholar · ArXiv · OpenReview · GitHub · HuggingFace · LinkedIn · ResearchGate · ACM DL · X/Twitter · 知网 · 知乎 · 微信公众号 · 个人主页

---

## 🖥️ 本地 HTML 看板

安装后自动复制到 `~/university-insight-pages/`，双击即可在浏览器中打开，**无需联网**。

| 看板 | 文件 | 功能 |
|------|------|------|
| 🏛️ 高校信息检索 | `university-search.html` | 337 所高校搜索、两级国家地区筛选、软科+QS 双排名、卡片表格对比视图、详情模态框（6 Tab） |
| 🔬 学术猎头 | `academic-headhunter.html` | 13 顶会扫描、作者学术画像、15 渠道广播、候选人管理、CSV 导出 |
| 📊 总入口 | `index.html` | 导航首页，跳转两个看板 |

**设计：** 深色主题 + 毛玻璃卡片 + 响应式布局 + 键盘可访问

择校分析、校招助手、产粮地图仅支持作为 Skill 使用（无独立 HTML 页面）。

---

## 📊 数据概览

| 类别 | 数据量 | 来源 |
|------|--------|------|
| 中国高校 | 148 所（39 所 985 + 110 所 211 + 147 所双一流） | 教育部 |
| 国际高校 | 189 所（27 个国家/地区） | QS/THE/ARWU |
| 学科评估 | 1483 条（95 学科 A+/A/A-/B+） | 教育部第四轮 |
| 软科排名 | 239 所 | ShanghaiRanking |
| QS 排名 | 189 所 + 10 学科 TOP20 | QS 2026 |
| 学术会议 | 13 个顶会 + 50 个 CCF 会议 | CCF/DBLP |
| 竞赛赛事 | 48 个（28 国际 + 20 国内） | 教育部/各赛事官网 |
| 实验室 | 56 个（36 国内 + 20 国际） | 各校官网 |
| 录取分数 | SQLite 数据库 | 各省教育考试院 |
| 留学费用 | 10 个国家 | 公开数据 |
| 别名映射 | 284 个 | 手动整理 |

---

## 📁 目录结构

```
university-insight/
│
├── SKILL.md                          # 入口指引（5 Skills）
├── README.md
├── install.sh                        # 一键安装
├── requirements.txt                  # pyyaml, openpyxl
├── LICENSE                           # MIT
│
├── skills/
│   ├── 高校信息检索/                  # 30 种查询，284 别名
│   │   ├── SKILL.md
│   │   └── references/               # aliases.json, templates.md, search_strategy.md
│   ├── 择校分析/                      # 考研择校，院校对比
│   │   ├── SKILL.md
│   │   └── data/                     # admission.db, programs.json
│   ├── 校招助手/                      # 目标校筛选，ROI 估算
│   │   ├── SKILL.md
│   │   └── data/                     # recruitment.json, talent_flow.csv
│   ├── 产粮地图/                      # 三级定位：高校→学院→专业
│   │   ├── SKILL.md
│   │   └── scripts/                  # calculate_metrics.py, generate_rankings.py
│   └── 学术猎头/                      # 13 顶会，15 渠道找人
│       ├── SKILL.md
│       └── references/               # conferences.md, api_endpoints.md, school_codes.md, templates.md
│
├── data/                             # 公开数据
│   ├── universities.db/json          # 148 所中国高校
│   ├── international_universities.json # 189 所国际高校
│   ├── disciplines.csv               # 1483 条学科评估
│   ├── rankings.csv                  # 239 所软科排名
│   ├── scores.db                     # 录取分数线
│   ├── conferences.json              # 50 个学术会议
│   ├── competitions.json             # 48 个竞赛赛事
│   ├── labs.json                     # 56 个实验室
│   ├── subject_rankings.json         # QS 学科排名
│   ├── tuition_costs.json            # 留学费用
│   ├── config.yaml                   # 985/211/双一流名单
│   └── templates/                    # 员工数据导入模板
│
├── scripts/                          # 数据管理脚本
│   ├── import/                       # 员工数据导入（CSV/Excel/飞书）
│   ├── update/                       # 公开数据更新
│   ├── backup/                       # 备份恢复
│   ├── build_html.py                 # 构建 HTML 看板
│   └── generate_report.py            # 生成分析报告
│
├── docs/pages/                       # 本地 HTML 看板
│   ├── index.html                    # 导航入口
│   ├── university-search.html        # 🏛️ 高校信息检索
│   ├── academic-headhunter.html      # 🔬 学术猎头
│   └── data/                         # 内嵌数据（JS）
│
└── ppt/
    └── index.html                    # 项目演示 PPT（14 页）
```

---

## 📈 数据更新

```bash
# 更新公开数据（软科排名、录取分数等）
python scripts/update/update_all.py

# 导入员工数据（产粮地图用）
python scripts/import/import_employee_data.py --input employees.csv

# 生成产粮地图排名
python skills/产粮地图/scripts/calculate_metrics.py --input employees.csv
python skills/产粮地图/scripts/generate_rankings.py

# 生成分析报告
python scripts/generate_report.py --type overall --top 10

# 备份/恢复
python scripts/backup_data.py
python scripts/backup/restore_data.py --backup <dir>
```

**自动更新：** GitHub Actions 每月 1 日自动爬取最新排名和分数线，创建 PR 待审核合并。

---

## ⚠️ 免责声明

- 本 Skill 专注信息检索和人才分析，不提供志愿填报建议或录取分数预测
- 产粮地图基于企业内部数据，仅供参考，不作为唯一决策依据
- 学术数据来自公开 API（DBLP/Semantic Scholar），引用数可能有延迟
- 就业/科研数据为概括性参考，具体以各校官方发布为准
- 原始数据不存储，只保留脱敏指标

---

## 📄 License

[MIT](LICENSE)

---

## 📧 联系我们

合作联系：[realJerryKing@163.com](mailto:realJerryKing@163.com)

欢迎：数据共建 · 纠错反馈 · 功能建议 · 国际化 · 校企合作
