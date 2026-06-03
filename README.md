<div align="center">

# 🎓 全球高校洞察系统

**覆盖 337 所高校 · 5 大功能模块 · 三级人才定位 · 学术猎头的 AI Agent Skill**

[![收录于 JerryKing's Trove](https://img.shields.io/badge/收录于-JerryKing's%20Trove-blue)](https://github.com/MRLMRML/JerryKing-s-Trove)

[![OpenCode](https://img.shields.io/badge/OpenCode-Compatible-blue.svg)](https://github.com/sst/opencode)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-purple.svg)](https://docs.anthropic.com/en/docs/claude-code)
[![Hermes Agent](https://img.shields.io/badge/Hermes_Agent-Compatible-purple.svg)](https://hermes-agent.nousresearch.com/)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Compatible-orange.svg)](https://github.com/openclaw)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> 让 AI Agent 成为你的高校情报 + 人才分析 + 学术猎头助手

</div>

---

## ✨ 特性

- **5 大 Skill** — 高校信息检索、择校分析、校招助手、产粮地图、学术猎头
- **产粮地图** — 三级定位：高校 → 学院 → 专业，精确到哪个院系产出人才最多
- **学术猎头** — 13 个 AI/CS 顶会论文扫描 + 作者学术画像 + 15 渠道找人 + 候选人管理
- **337 所高校** — 148 所中国（含全部双一流）+ 189 所国际（27 个国家）
- **本地 HTML 看板** — 安装后双击即可打开，深色主题，无需联网
- **数据安全** — 原始数据不存储，只保留脱敏指标
- **智能补充** — 本地数据不足时自动通过 Web Search 获取最新信息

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

**安装后自动注册五个 Skill：**

| Skill | 用途 | 数据要求 |
|-------|------|----------|
| 🏛️ **高校信息检索** | 通用查询（学科/排名/就业/师资/分数线） | 开箱即用 |
| 📚 **择校分析** | 学生场景（考研难度/性价比择校/调剂建议） | 开箱即用 |
| 💼 **校招助手** | HR 专用（目标校筛选/校招策略/ROI估算） | 开箱即用 |
| 🗺️ **产粮地图** | 人才产出地图（高校/学院/专业三级定位） | 需导入数据 |
| 🔬 **学术猎头** | 学术人才（顶会扫描/作者画像/15渠道找人/候选人管理） | API 驱动 |

---

## 🖥️ 本地 HTML 数据看板

安装后 HTML 看板会复制到本地，双击即可在浏览器中打开，**无需联网**：

```
~/university-insight-pages/index.html              ← 总入口
~/university-insight-pages/university-search.html  ← 🏛️ 高校信息检索
~/university-insight-pages/academic-headhunter.html ← 🔬 学术猎头
```

| 看板 | 功能亮点 |
|------|----------|
| 🏛️ **高校信息检索** | 337 所高校搜索 / 两级国家地区筛选 / 软科+QS 双排名 / 卡片表格对比视图 / 详情模态框 |
| 🔬 **学术猎头** | 13 个顶会扫描(2018-2026) / 作者学术画像(DBLP+S2) / 15 渠道广播找人 / 候选人管理 |

择校分析、校招助手、产粮地图仅支持作为 Skill 使用（无独立 HTML 页面）。

---

## 📖 使用示例

### 开箱即用

```
# 高校信息检索
> 北京大学有哪些 A+ 学科？
> CMU 和斯坦福 CS 哪个好？
> 清华和浙大对比一下

# 择校分析
> 考研计算机推荐哪些学校？
> 性价比高的 985 有哪些？

# 校招助手
> 我们公司做芯片的，应该去哪些学校招人？
> 帮我生成校招策略报告

# 学术猎头
> ICLR 2025 港校发了哪些论文？
> VLA 方向有哪些活跃研究者？
> 怎么联系某位学者？
```

### 产粮地图（需导入数据）

```
# 高校级：哪些学校产出好
> 哪些学校毕业的工程师表现最好？

# 学院级：哪个院系产出高
> 清华大学哪个学院的毕业生表现最好？

# 专业级：同专业跨校对比
> 计算机专业哪些学校毕业的表现最好？

# JD 匹配
> 帮我分析这个岗位应该去哪些学校招人 [粘贴 JD]
```

---

## 📊 数据概览

| 类别 | 数据量 |
|------|--------|
| 中国高校 | 148 所（含全部 147 所双一流） |
| 国际高校 | 189 所（27 个国家/地区） |
| 学科评估 | 1483 条（95 学科 A+/A/A-/B+） |
| 学术会议 | 13 个顶会（ICLR/ICML/NeurIPS/CVPR 等） |
| 竞赛赛事 | 48 个（28 国际 + 20 国内） |
| 实验室 | 56 个（36 国内 + 20 国际） |

---

## 🗺️ 产粮地图功能

### 三级定位体系

| 级别 | 触发词示例 | 输出 |
|------|-----------|------|
| **高校级** | "哪些学校毕业的工程师表现好" | 学校排名 TOP 10 |
| **学院级** | "清华大学哪个学院产出高" | 计算机学院 > 电子工程系 > ... |
| **专业级** | "计算机专业哪些学校强" | 清华计算机 > 北大计算机 > ... |

### 指标体系（6 维）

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
| college | 学院 | 计算机学院（可选，无则按专业推断） |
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

**学院推断规则**（无 college 字段时自动推断）：

| 专业关键词 | 推断学院 |
|-----------|----------|
| 计算机、软件、AI | 计算机学院 |
| 电子、通信、微电子 | 电子工程学院 |
| 自动化、控制 | 自动化学院 |
| 机械、车辆 | 机械工程学院 |
| 经济、金融 | 经济学院 |
| 管理、工商 | 管理学院 |
| ... | （30+ 规则覆盖主流专业） |

---

## 🔬 学术猎头功能

### 五大能力

| 能力 | 说明 | 数据源 |
|------|------|--------|
| 📄 **顶会论文扫描** | 按会议×学校×方向批量筛选，13 个顶会 2018-2026 | DBLP API |
| 👤 **作者找人** | DBLP + S2 并行查询，学术质量信号卡（6 维评估） | DBLP + S2 API |
| 🔎 **标题找人** | 输入标题关键词，返回论文和作者列表 | DBLP API |
| 📡 **广播找人** | 15 渠道一键跳转 + 25 机构邮箱推断 | URL 生成 |
| 📋 **候选人管理** | 状态追踪(🟡/🔵/⚫) + 备注 + CSV 导出 | 本地 CSV |

### 学术质量信号卡（6 维）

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
# 导入员工数据
python scripts/import/import_employee_data.py --input <file>

# 生成产粮地图排名（含学院/专业级）
python skills/产粮地图/scripts/generate_rankings.py

# 生成报告
python scripts/generate_report.py --type overall --top 10

# 更新公开数据
python scripts/update/update_all.py

# 备份/恢复
python scripts/backup_data.py
python scripts/backup/restore_data.py --backup <backup_dir>
```

---

## 📁 目录结构

```
university-insight/
│
├── SKILL.md                          # 入口指引（5 Skills）
├── README.md
├── install.sh                        # 一键安装
│
├── skills/
│   ├── 高校信息检索/                  # 通用查询
│   ├── 择校分析/                      # 学生场景
│   ├── 校招助手/                      # HR 专用
│   ├── 产粮地图/                      # 人才产出地图（三级定位）
│   │   ├── SKILL.md
│   │   └── scripts/                  # 指标计算 + 排名生成
│   └── 学术猎头/                      # 学术人才发现
│       ├── SKILL.md
│       └── references/               # 会议/API/学校映射
│
├── data/                             # 公开数据 + 模板
│
├── scripts/                          # 数据管理脚本
│
└── docs/pages/                       # 本地 HTML 看板
    ├── index.html
    ├── university-search.html        # 🏛️ 高校信息检索
    └── academic-headhunter.html      # 🔬 学术猎头
```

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

欢迎以下形式的合作：

- 📊 **数据共建** — 补充高校就业/科研/实验室/录取数据
- 🐛 **纠错反馈** — 发现数据有误？提 Issue 或 PR，附上来源链接
- 💡 **功能建议** — 有新查询场景或数据维度的想法？欢迎讨论
- 🌍 **国际化** — 帮助补充更多国家/地区的高校数据
- 🏫 **校企合作** — 高校/教育机构/招聘平台的数据合作
