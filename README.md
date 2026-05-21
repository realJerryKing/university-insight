<div align="center">

# 🎓 University Insight

**高校信息 + 人才分析 + 排名洞察的一站式解决方案**

[![OpenCode](https://img.shields.io/badge/OpenCode-Compatible-blue.svg)](https://github.com/sst/opencode)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[中文](#-特性) | [English](README_en.md)

> 让 AI Agent 成为你的高校情报 + 人才分析助手

</div>

---

## ✨ 特性

- **100% 兼容** — 完整包含 university-info-skill 的所有数据和能力
- **人才排名** — 基于企业内部数据的结果导向高校排名
- **JD 解析** — 自然语言输入，自动解析岗位需求
- **多维指标** — 6 个一级指标，覆盖专业能力、AI 能力、潜力等
- **数据安全** — 原始数据不存储，只保留脱敏指标
- **全球覆盖** — 323+ 高校，27 个国家/地区

---

## 🚀 安装

```bash
# 安装
mkdir -p ~/.opencode/skills
git clone https://github.com/MRLMRML/university-insight.git /tmp/university-insight
cp -r /tmp/university-insight ~/.opencode/skills/university-insight
bash ~/.opencode/skills/university-insight/install.sh

# 更新
cd ~/.opencode/skills/university-insight && git pull
```

---

## 📖 Skills 概览

| Skill | 用途 | 触发词 |
|-------|------|--------|
| **高校信息检索** | 通用查询（学科/排名/就业/师资/分数线） | 查询、排名、学科 |
| **择校分析** | 学生场景（考研难度/性价比择校/调剂建议） | 考研、择校、调剂 |
| **校招助手** | HR 专用（目标校筛选/校招策略/ROI估算） | 校招、目标校、策略 |
| **人才排名** | 人才分析（人才画像/匹配度/结果导向排名） | 人才画像、排名、匹配 |

---

## 📊 数据概览

| 类别 | 数据量 |
|------|--------|
| 中国高校 | 148 所（含全部 147 所双一流） |
| 国际高校 | 175 所（27 个国家/地区） |
| 学科评估 | 1483 条（95 学科 A+/A/A-/B+） |
| 学术会议 | 50 个（44 国际 + 6 国内） |
| 竞赛赛事 | 48 个（28 国际 + 20 国内） |
| 实验室 | 56 个（36 国内 + 20 国际） |

---

## 🎯 人才排名功能

### 使用场景

```
用户：帮我看看哪些学校招的工程师表现最好
Agent：[调用 人才排名 skill]
       [输出排名结果]

用户：我需要一个会写代码、懂AI、能吃苦的工程师
Agent：[解析人才画像]
       [匹配高校排名]
       [输出推荐结果]

用户：帮我分析这个岗位应该去哪些学校招人 [粘贴 JD]
Agent：[解析 JD]
       [生成人才画像]
       [输出推荐高校]
```

### 指标体系

| 指标 | 权重 | 说明 |
|------|------|------|
| 专业能力 | 20% | 岗位核心技能 |
| AI 能力 | 20% | AI 工具使用与协作能力 |
| 绩效表现 | 15% | 任务产出与项目贡献 |
| 潜力与成长 | 25% | 学习能力、适应性、成长速度 |
| 文化适配 | 10% | 价值观匹配、团队融入 |
| 业务贡献 | 10% | 收入/成本/客户满意度贡献 |

---

## 📥 数据导入

### 导入流程

1. **准备数据文件**（CSV/Excel/飞书表格）
2. **告诉 Agent 文件路径**
3. **Agent 自动处理**（验证、计算、脱敏、存储）

### 数据模板

参考 `data/templates/` 目录下的模板文件：
- `employee_basic.csv` — 员工基础信息模板
- `performance.csv` — 绩效数据模板
- `ai_capability.csv` — AI 能力数据模板

### 必填字段

| 字段 | 说明 |
|------|------|
| employee_id | 员工ID |
| university | 毕业院校 |
| major | 专业 |
| degree | 学历 |
| hire_date | 入职日期 |
| department | 部门 |
| position | 岗位名称 |
| position_type | 岗位类型 |

---

## 📊 数据更新

```bash
# 更新所有公开数据
python scripts/update/update_all.py

# 只更新排名数据
python scripts/update/update_all.py --only=rankings

# 检查数据时效
python scripts/update/check_updates.py
```

---

## ⚠️ 免责声明

- 本 Skill 专注信息检索和人才分析，不提供志愿填报建议或录取分数预测
- 人才排名基于企业内部数据，仅供参考，不作为唯一决策依据
- 就业/科研数据为概括性参考，具体以各校官方发布为准

---

## 📄 License

[MIT](LICENSE)

---

## 📧 联系我们

合作联系：[realJerryKing@163.com](mailto:realJerryKing@163.com)
