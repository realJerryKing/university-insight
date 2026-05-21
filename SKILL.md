---
name: University Insight
description: 高校信息 + 人才分析 + 排名洞察的一站式解决方案。包含高校信息检索、择校分析、校招助手、人才排名四个 Skills。当用户提到高校查询、考研择校、校园招聘、人才排名、JD分析、招聘推荐时，务必使用此 Skill。
---

# University Insight

高校信息 + 人才分析 + 排名洞察的一站式解决方案。

## 包含的 Skills

| Skill | 用途 | 触发词 |
|-------|------|--------|
| **高校信息检索** | 通用查询（学科/排名/就业/师资/分数线） | 查询、排名、学科、就业 |
| **择校分析** | 学生场景（考研难度/性价比择校/调剂建议） | 考研、择校、调剂 |
| **校招助手** | HR 专用（目标校筛选/校招策略/ROI估算） | 校招、目标校、策略 |
| **人才排名** | 人才分析（人才画像/匹配度/结果导向排名） | 人才画像、排名、匹配 |

## 首次使用

### 1. 查看高校信息

直接提问即可：
```
北京大学有哪些 A+ 学科？
清华和浙大哪个好？
计算机专业哪些学校强？
```

### 2. 启用人脸排名功能

人才排名需要导入员工数据才能使用。

**第 1 步：准备数据文件**

CSV 文件，包含以下字段：

【必填字段】
- employee_id     员工ID
- university      毕业院校
- major           专业
- degree          学历（本科/硕士/博士）
- hire_date       入职日期（YYYY-MM-DD）
- department      部门
- position        岗位名称
- position_type   岗位类型（技术类/产品类/设计类/研发类/生产类/运营类/市场类/职能类/管理类）

【可选字段】（有则更精确）
- ability_score           专业能力得分 (0-100)
- ai_capability_score     AI 能力得分 (0-100)
- performance_score       绩效表现得分 (0-100)
- potential_score         潜力与成长得分 (0-100)
- culture_fit_score       文化适配得分 (0-100)
- business_contribution_score  业务贡献得分 (0-100)

**第 2 步：导入数据**

```
我要导入员工数据，文件在 /Users/me/data/employees.csv
```

**第 3 步：使用人才排名**

```
哪些学校毕业的工程师表现最好？
帮我分析这个岗位应该去哪些学校招人 [粘贴 JD]
```

## 数据更新

```bash
# 检查数据时效
python scripts/update/check_updates.py

# 更新公开数据
python scripts/update/update_all.py

# 导入员工数据
python scripts/import/import_employee_data.py --input <file>
```

## 数据模板

参考 `data/templates/` 目录下的模板文件：
- `employee_basic.csv` — 员工基础信息模板

## 约束

- 不提供志愿填报建议或录取分数预测
- 不对高校做主观排名或好坏评价
- 人才排名基于企业内部数据，仅供参考
- 原始数据不存储，只保留脱敏指标
