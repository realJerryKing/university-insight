<div align="center">

# 🎓 全球高校洞察系统

**覆盖 323+ 高校 · 5 大功能模块 · 结果导向排名 + 学术猎头的 AI Agent 高校情报 + 人才分析系统**

[![收录于 JerryKing's Trove](https://img.shields.io/badge/收录于-JerryKing's%20Trove-blue)](https://github.com/MRLMRML/JerryKing-s-Trove)

[![OpenCode](https://img.shields.io/badge/OpenCode-Compatible-blue.svg)](https://github.com/sst/opencode)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-purple.svg)](https://docs.anthropic.com/en/docs/claude-code)
[![Hermes Agent](https://img.shields.io/badge/Hermes_Agent-Compatible-purple.svg)](https://hermes-agent.nousresearch.com/)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Compatible-orange.svg)](https://github.com/openclaw)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[中文](#-特性) | [English](README_en.md)

> 让 AI Agent 成为你的高校情报 + 人才分析助手

</div>

---

## 📢 关联项目

> 💡 本项目是 [全球高校信息检索 Skill](https://github.com/MRLMRML/university-info-skill) 的**升级版**，在原有 3 个 Skill 的基础上新增了**人才排名**和**学术猎头**功能，并为全部 5 个 Skill 配套了统一风格的 HTML 数据看板。

---

## ✨ 特性

- **100% 兼容** — 完整包含 [全球高校信息检索 Skill](https://github.com/MRLMRML/university-info-skill) 的所有数据和能力
- **🔬 学术猎头（NEW）** — 13 个 AI/CS 顶会论文扫描 + 作者学术画像 + 15 渠道一键找人 + 候选人跟进管理
- **🖥️ HTML 数据看板（NEW）** — 5 个独立 HTML 页面，深色主题 + 毛玻璃卡片 + 金色主色调，双击即用
- **人才排名** — 基于企业内部数据的结果导向高校排名
- **JD 解析** — 自然语言输入，自动解析岗位需求
- **多维指标** — 6 个一级指标，覆盖专业能力、AI 能力、潜力等
- **数据安全** — 原始数据不存储，只保留脱敏指标
- **全球覆盖** — 323+ 高校，27 个国家/地区
- **智能补充** — 本地数据不足时自动通过 Web Search 获取最新信息

---

## 🆕 What's New

### v2.0 — 学术猎头 + HTML 数据看板

| 新增 | 说明 |
|------|------|
| 🔬 **学术猎头 Skill** | 全新第 5 个 Skill，从飞书工作台工具转化而来。覆盖 13 个 AI/CS 顶会（ICLR/ICML/NeurIPS/CVPR/ICCV/ECCV/AAAI/ACL/EMNLP/CoRL/ICRA/IROS/RSS）2022-2026 年论文数据。支持顶会论文扫描、作者学术画像（DBLP + Semantic Scholar 并行查询）、标题反查作者、15 渠道一键广播找人、候选人跟进管理（CSV 导出） |
| 🖥️ **5 个 HTML 数据看板** | 每个 Skill 配套独立 HTML 页面，统一设计语言：深色主题 `#0a0a0f` + 毛玻璃卡片 + 金色主色调 `#E8A040` + 响应式布局。含 31 所高校数据、45 所择校数据、Canvas 雷达图/漏斗图/柱状图、拖拽导入 CSV、可排序筛选表格 |
| 📊 **学术猎头详情** | 5 大能力：顶会扫描（13 会议 × 40+ 学校 × 12 方向）、作者找人（姓名变体生成 + 学术质量信号卡 6 维评估）、标题找人、广播找人（15 渠道 + 25 机构邮箱推断）、候选人管理（状态追踪 + CSV 导出） |
| 🎨 **统一体现** | 五页共享侧边栏导航、统一字体（Inter + Noto Serif SC）、一致的筛选组件和卡片样式 |

---

## 🚀 安装 & 更新

```bash
# 安装
mkdir -p ~/.opencode/skills
git clone https://github.com/MRLMRML/university-insight.git /tmp/university-insight
cp -r /tmp/university-insight ~/.opencode/skills/university-insight
bash ~/.opencode/skills/university-insight/install.sh

# 更新
cd ~/.opencode/skills/university-insight && git pull
```

**安装后会自动注册五个 Skill + HTML 数据看板：**

| Skill | 用途 | 数据要求 |
|-------|------|----------|
| 🏛️ **高校信息检索** | 通用查询（学科/排名/就业/师资/分数线） | 开箱即用 |
| 📚 **择校分析** | 学生场景（考研难度/性价比择校/调剂建议） | 开箱即用 |
| 💼 **校招助手** | HR 专用（目标校筛选/校招策略/ROI估算） | 开箱即用 |
| 🏆 **人才排名** | 人才分析（人才画像/匹配度/结果导向排名） | 需导入数据 |
| 🔬 **学术猎头** | 学术人才（顶会扫描/作者画像/15渠道找人/候选人管理） | API 驱动 |

---

## 📖 使用示例

### 开箱即用（无需额外数据）

```
# 高校信息检索
> 北京大学的基本信息
> 清华有哪些A+学科？
> 计算机学科哪些学校最强？
> 浙大和上交对比一下

# 国际高校 & 留学
> MIT的QS排名是多少？
> CMU和斯坦福CS哪个好？
> 我GPA3.5能冲CMU吗？

# 学术会议 & 赛事
> NeurIPS是什么级别的会议？
> CS领域CCF-A顶会有哪些？
> 挑战杯是什么？

# 实验室查询
> 清华有哪些重点实验室？
> MIT CSAIL有哪些研究方向？

# 择校分析
> 考研难度怎么评估？
> 性价比高的学校有哪些？

# 校招助手
> 我们公司做芯片的，应该去哪些学校招人？
> 帮我生成校招策略报告

# 学术猎头
> ICLR 2025 港校发了哪些论文？
> 查一下某导师的学术背景
> VLA 方向有哪些活跃研究者？
> 怎么联系某位学者？
```

### 人才排名（需要导入数据）

```
# 首次使用（自动引导导入数据）
> 哪些学校毕业的工程师表现最好？

# 导入数据后
> 哪些学校毕业的工程师表现最好？
> 帮我分析这个岗位应该去哪些学校招人 [粘贴 JD]
> 算法工程师推荐哪些学校？
> 清华和北大毕业的员工哪个表现好？
```

---

## 📊 数据概览

| 类别 | 数据量 |
|------|--------|
| 中国高校 | 148 所（含全部 147 所双一流） |
| 国际高校 | 192 所（27 个国家/地区） |
| 学科评估 | 1483 条（95 学科 A+/A/A-/B+） |
| 学术会议 | 50 个（44 国际 + 6 国内） |
| 竞赛赛事 | 48 个（28 国际 + 20 国内） |
| 实验室 | 56 个（36 国内 + 20 国际） |
| 学科排名 | 10 学科 QS 2026 TOP20 |

---

## 🖥️ HTML 数据看板

每个 Skill 都配有独立的 HTML 数据看板，下载后双击即可在浏览器中打开：

| 看板 | 文件 | 功能亮点 |
|------|------|----------|
| 🏛️ 高校信息检索 | `docs/pages/university-search.html` | 高校搜索/多维筛选/卡片表格对比三视图/详情模态框 |
| 📚 择校分析 | `docs/pages/school-selection.html` | 考研择校向导/院校对比雷达图/性价比推荐 |
| 💼 校招助手 | `docs/pages/campus-recruitment.html` | 三梯队目标校/6章策略报告/招聘漏斗/毕业生流向 |
| 🏆 人才排名 | `docs/pages/talent-ranking.html` | 拖拽导入数据/排名仪表盘/JD匹配分析 |
| 🔬 学术猎头 | `docs/pages/academic-headhunter.html` | 13顶会扫描/作者信号卡/15渠道广播/候选人管理 |
| 📊 总入口 | `docs/pages/index.html` | 五页导航入口 |

**设计特点**：深色主题 + 毛玻璃卡片 + 金色主色调(#E8A040) + 响应式布局 + 键盘可访问

```bash
# 快速打开
open docs/pages/index.html          # macOS
xdg-open docs/pages/index.html      # Linux
start docs/pages/index.html         # Windows
```

---

## 🎯 人才排名功能

### 指标体系

| 指标 | 权重 | 说明 |
|------|------|------|
| 专业能力 | 20% | 岗位核心技能 |
| AI 能力 | 20% | AI 工具使用与协作能力 |
| 绩效表现 | 15% | 任务产出与项目贡献 |
| 潜力与成长 | 25% | 学习能力、适应性、成长速度 |
| 文化适配 | 10% | 价值观匹配、团队融入 |
| 业务贡献 | 10% | 收入/成本/客户满意度贡献 |

### 岗位分类（9 类）

| 类别 | 岗位示例 |
|------|----------|
| 技术类 | 软件工程师、算法工程师、数据工程师 |
| 产品类 | 产品经理、产品设计师 |
| 设计类 | UI/UX 设计师、工业设计师 |
| 研发类 | 研发工程师、工艺工程师 |
| 生产类 | 生产工程师、质量工程师 |
| 运营类 | 用户运营、内容运营 |
| 市场类 | 市场营销、品牌管理 |
| 职能类 | HR、财务、法务 |
| 管理类 | 团队负责人、部门经理 |

### 数据导入

**必填字段：**

| 字段 | 说明 | 示例 |
|------|------|------|
| employee_id | 员工ID | EMP001 |
| university | 毕业院校 | 清华大学 |
| major | 专业 | 计算机科学与技术 |
| degree | 学历 | 本科/硕士/博士 |
| hire_date | 入职日期 | 2023-07-01 |
| department | 部门 | 技术部 |
| position | 岗位名称 | 软件工程师 |
| position_type | 岗位类型 | 技术类/产品类/设计类等 |

**可选字段（有则更精确）：**

| 字段 | 说明 |
|------|------|
| ability_score | 专业能力得分 (0-100) |
| ai_capability_score | AI 能力得分 (0-100) |
| performance_score | 绩效表现得分 (0-100) |
| potential_score | 潜力与成长得分 (0-100) |
| culture_fit_score | 文化适配得分 (0-100) |
| business_contribution_score | 业务贡献得分 (0-100) |

**导入方式：**

```
# 方式一：CSV 文件
> 我要导入员工数据，文件在 /Users/me/data/employees.csv

# 方式二：Excel 文件
> 我要导入员工数据，文件在 /Users/me/data/employees.xlsx

# 方式三：飞书表格
> 我要导入员工数据，飞书表格导出的 JSON 文件在 /Users/me/data/employees.json
```

**数据模板：**

| 模板 | 路径 | 说明 |
|------|------|------|
| CSV 模板 | `data/templates/employee_basic.csv` | 空白 CSV 模板，含表头 |
| Excel 模板 | `data/templates/employee_template.xlsx` | 空白 Excel 模板，含表头 |

模板包含所有必填字段和可选字段，可直接填写后导入。

---

## 🔬 学术猎头功能

### 五大能力

| 能力 | 说明 | 数据源 |
|------|------|--------|
| 📄 顶会论文扫描 | 按会议×学校×方向批量筛选，13 个顶会 2022-2026 | DBLP API |
| 👤 作者找人 | DBLP + S2 并行查询，学术质量信号卡（6 维评估） | DBLP + S2 API |
| 🔎 标题找人 | 输入标题关键词，返回论文和作者列表 | DBLP API |
| 📡 广播找人 | 15 渠道一键跳转 + 25 机构邮箱推断 | URL 生成 |
| 📋 候选人管理 | 状态追踪(🟡/🔵/⚫) + 备注 + CSV 导出 | 本地 CSV |

### 学术质量信号卡（6 维评估）

| 维度 | 标签示例 |
|------|----------|
| 产出活跃度 | 🔵 近3年高产 / 近期无新产出 |
| 顶会表现 | 🟡 顶会近3年×5 / 顶会累计×23 |
| 一作能力 | 🟢 一作强势（8篇） |
| 引用影响力 | 🟠 引用量极高 106,966 |
| 职业阶段 | 🟣 资深学者（11年×70篇） |
| 最近活跃 | 最近发表：2025 |

### 支持的会议（13 个）

| 类别 | 会议 |
|------|------|
| 大模型 | ICLR, ICML, NeurIPS, AAAI, ACL, EMNLP |
| CV/视觉 | CVPR, ICCV, ECCV |
| 机器人 | CoRL, ICRA, IROS, RSS |

---

## 📈 数据管理

```bash
# 检查数据时效
python scripts/update/check_updates.py

# 更新公开数据
python scripts/update/update_all.py

# 导入员工数据
python scripts/import/import_employee_data.py --input <file>

# 生成报告
python scripts/generate_report.py --type overall --top 10

# 备份数据
python scripts/backup_data.py

# 恢复数据
python scripts/backup/restore_data.py --backup <backup_dir>
```

---

## 📁 目录结构

```
university-insight/
│
├── SKILL.md                          # 入口指引（5 Skills）
├── README.md                         # 项目说明
├── install.sh                        # 一键安装
│
├── skills/
│   ├── 高校信息检索/                  # 通用查询
│   ├── 择校分析/                      # 学生场景
│   ├── 校招助手/                      # HR 专用
│   ├── 人才排名/                      # 人才分析
│   └── 学术猎头/                      # 学术人才发现
│       ├── SKILL.md                  # 5 大能力指令
│       └── references/               # 会议/API/学校映射
│
├── data/
│   ├── universities.db               # 高校数据
│   ├── disciplines.csv               # 学科评估
│   ├── templates/                    # 数据模板
│   └── rank-insight/                 # 人才排名数据
│
├── scripts/
│   ├── import/                       # 数据导入
│   ├── update/                       # 数据更新
│   ├── backup/                       # 备份恢复
│   └── generate_report.py            # 报告生成
│
└── docs/
    └── pages/                        # HTML 数据看板
        ├── index.html                # 五页导航入口
        ├── university-search.html    # 🏛️ 高校信息检索
        ├── school-selection.html     # 📚 择校分析
        ├── campus-recruitment.html   # 💼 校招助手
        ├── talent-ranking.html       # 🏆 人才排名
        └── academic-headhunter.html  # 🔬 学术猎头
```

---

## ⚠️ 免责声明

- 本 Skill 专注信息检索和人才分析，不提供志愿填报建议或录取分数预测
- 人才排名基于企业内部数据，仅供参考，不作为唯一决策依据
- 学术数据来自公开 API（DBLP/Semantic Scholar），引用数可能有几个月延迟
- 就业/科研数据为概括性参考，具体以各校官方发布为准
- 原始数据不存储，只保留脱敏指标

---

## 📄 License

[MIT](LICENSE)

---

## 📧 联系我们

合作联系：[realJerryKing@163.com](mailto:realJerryKing@163.com)

欢迎以下形式的合作：

- 📊 **数据共建** — 补充高校就业/科研/实验室/录取数据
- 🐛 **纠错反馈** — 发现数据有误？提 Issue 或 PR，附上来源链接
- 💡 **功能建议** — 有新查询场景或数据维度的想法？欢迎讨论
- 🌍 **国际化** — 帮助补充更多国家/地区的高校数据
- 🏫 **校企合作** — 高校/教育机构/招聘平台的数据合作
- 📝 **文档翻译** — 帮助翻译或优化多语言文档
