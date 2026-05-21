---
name: University Insight
description: 高校信息 + 人才分析 + 排名洞察的一站式解决方案。包含高校信息检索、择校分析、校招助手、人才排名四个 Skills。当用户提到高校查询、考研择校、校园招聘、人才排名、JD分析、招聘推荐时，务必使用此 Skill。
---

# University Insight

高校信息 + 人才分析 + 排名洞察的一站式解决方案。

## 包含的 Skills

| Skill | 用途 | 触发词 | 数据要求 |
|-------|------|--------|----------|
| **高校信息检索** | 通用查询（学科/排名/就业/师资/分数线） | 查询、排名、学科、就业 | 无需额外数据 |
| **择校分析** | 学生场景（考研难度/性价比择校/调剂建议） | 考研、择校、调剂 | 无需额外数据 |
| **校招助手** | HR 专用（目标校筛选/校招策略/ROI估算） | 校招、目标校、策略 | 无需额外数据 |
| **人才排名** | 人才分析（人才画像/匹配度/结果导向排名） | 人才画像、排名、匹配 | 需要导入员工数据 |

## 使用方式

### 直接使用（无需额外数据）

以下功能开箱即用，无需导入任何数据：

```
# 高校信息检索
北京大学有哪些 A+ 学科？
清华和浙大哪个好？
计算机专业哪些学校强？

# 择校分析
考研难度怎么评估？
性价比高的学校有哪些？

# 校招助手
我们公司做芯片的，应该去哪些学校招人？
帮我生成校招策略报告
```

### 人才排名功能（需要导入数据）

人才排名功能需要导入员工数据才能使用。

**当用户首次使用人才排名功能时：**

```
用户：哪些学校毕业的工程师表现最好？

Agent：人才排名功能需要导入员工数据才能使用。

       📊 数据导入步骤：

       第 1 步：准备数据文件（CSV 格式）
       必填字段：employee_id, university, major, degree, hire_date, department, position, position_type
       可选字段：ability_score, ai_capability_score, performance_score, potential_score, culture_fit_score, business_contribution_score

       第 2 步：告诉我文件位置
       本地文件：/Users/me/data/employees.csv
       飞书表格：导出为 JSON 后告诉我文件路径

       💡 数据模板参考：data/templates/employee_basic.csv

       是否现在导入数据？
```

**用户选择导入数据后：**

```
用户：好的，文件在 /Users/me/data/employees.csv

Agent：好的，让我处理数据...
       [验证数据格式]
       [计算指标]
       [脱敏处理]
       [生成排名]
       
       ✅ 数据导入完成
       - 导入记录：1500 条
       - 覆盖高校：85 所
       
       现在可以查询人才排名了！
```

**用户选择暂不导入：**

```
用户：先不导入，我想先看看其他功能

Agent：好的，你可以先使用其他功能：
       - 高校信息检索：查询学科、排名、就业等
       - 择校分析：考研择校、性价比分析
       - 校招助手：校招策略、目标校推荐
       
       需要使用人才排名时，随时告诉我！
```

## 数据模板

参考 `data/templates/` 目录下的模板文件：
- `employee_basic.csv` — 员工基础信息模板（含示例数据）

## 数据管理

```bash
# 检查数据时效
python scripts/update/check_updates.py

# 更新公开数据
python scripts/update/update_all.py

# 导入员工数据
python scripts/import/import_employee_data.py --input <file>

# 生成报告
python scripts/generate_report.py --type overall --top 10
```

## 约束

- 不提供志愿填报建议或录取分数预测
- 不对高校做主观排名或好坏评价
- 人才排名基于企业内部数据，仅供参考
- 原始数据不存储，只保留脱敏指标
