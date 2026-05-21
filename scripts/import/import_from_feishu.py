#!/usr/bin/env python3
"""
飞书表格导入脚本
用法：python scripts/import/import_from_feishu.py --url <feishu_url> [--output <db>]
"""

import argparse
import json
import sqlite3
import hashlib
import sys
from datetime import datetime, date
from pathlib import Path


# 必填字段
REQUIRED_FIELDS = [
    'employee_id', 'university', 'major', 'degree',
    'hire_date', 'department', 'position', 'position_type'
]

# 字段映射（飞书字段名 -> 内部字段名）
FIELD_MAPPING = {
    '员工ID': 'employee_id',
    '工号': 'employee_id',
    '毕业院校': 'university',
    '学校': 'university',
    '专业': 'major',
    '学历': 'degree',
    '入职日期': 'hire_date',
    '入职时间': 'hire_date',
    '部门': 'department',
    '岗位名称': 'position',
    '岗位': 'position',
    '岗位类型': 'position_type',
    '能力得分': 'ability_score',
    '专业能力': 'ability_score',
    'AI能力': 'ai_capability_score',
    'AI得分': 'ai_capability_score',
    '绩效得分': 'performance_score',
    '绩效': 'performance_score',
    '潜力得分': 'potential_score',
    '潜力': 'potential_score',
    '文化适配': 'culture_fit_score',
    '文化得分': 'culture_fit_score',
    '业务贡献': 'business_contribution_score',
    '业务得分': 'business_contribution_score',
}


def hash_identifier(identifier, salt='university-insight'):
    """哈希化标识符"""
    return hashlib.sha256(f"{salt}{identifier}".encode()).hexdigest()[:16]


def map_fields(row):
    """映射字段名"""
    mapped = {}
    for key, value in row.items():
        # 尝试直接匹配
        if key in FIELD_MAPPING:
            mapped[FIELD_MAPPING[key]] = value
        # 尝试模糊匹配
        else:
            for feishu_name, internal_name in FIELD_MAPPING.items():
                if feishu_name in key or key in feishu_name:
                    mapped[internal_name] = value
                    break
    return mapped


def calculate_potential_score(employee):
    """计算潜力得分"""
    learning = float(employee.get('learning_score', 50))
    adaptability = float(employee.get('adaptability_score', 50))
    
    # 计算在职时长
    hire_date = employee.get('hire_date', '2023-01-01')
    if isinstance(hire_date, str):
        try:
            hire_date = datetime.strptime(hire_date, '%Y-%m-%d').date()
        except (ValueError, TypeError):
            hire_date = date(2023, 1, 1)
    
    years = (date.today() - hire_date).days / 365.25
    if years <= 1:
        tenure = 40
    elif years <= 2:
        tenure = 55
    elif years <= 3:
        tenure = 70
    elif years <= 5:
        tenure = 85
    else:
        tenure = 100
    
    return learning * 0.4 + adaptability * 0.3 + tenure * 0.3


def calculate_composite_score(employee):
    """计算综合得分"""
    weights = {
        'ability': 0.20,
        'ai': 0.20,
        'performance': 0.15,
        'potential': 0.25,
        'culture_fit': 0.10,
        'business_contribution': 0.10,
    }
    
    ability = float(employee.get('ability_score', 50))
    ai = float(employee.get('ai_capability_score', 50))
    performance = float(employee.get('performance_score', 50))
    potential = calculate_potential_score(employee)
    culture_fit = float(employee.get('culture_fit_score', 50))
    business = float(employee.get('business_contribution_score', 50))
    
    score = (
        ability * weights['ability'] +
        ai * weights['ai'] +
        performance * weights['performance'] +
        potential * weights['potential'] +
        culture_fit * weights['culture_fit'] +
        business * weights['business_contribution']
    )
    
    return round(score, 2)


def create_metrics_db(db_path):
    """创建指标数据库"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS employee_metrics (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            employee_hash TEXT UNIQUE,
            university TEXT,
            major TEXT,
            degree TEXT,
            hire_year INTEGER,
            department_hash TEXT,
            position_type TEXT,
            ability_score REAL,
            ai_capability_score REAL,
            performance_score REAL,
            potential_score REAL,
            culture_fit_score REAL,
            business_contribution_score REAL,
            composite_score REAL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_employee_university ON employee_metrics(university)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_employee_position ON employee_metrics(position_type)')
    
    conn.commit()
    return conn


def import_from_json(data, conn):
    """从 JSON 数据导入"""
    processed = 0
    errors = []
    
    for i, row in enumerate(data):
        try:
            # 映射字段
            mapped = map_fields(row)
            
            # 检查必填字段
            missing = [f for f in REQUIRED_FIELDS if f not in mapped or not mapped[f]]
            if missing:
                errors.append(f"第 {i+1} 条: 缺少字段 {', '.join(missing)}")
                continue
            
            # 计算综合得分
            composite = calculate_composite_score(mapped)
            
            # 插入数据库
            conn.execute('''
                INSERT OR REPLACE INTO employee_metrics 
                (employee_hash, university, major, degree, hire_year, 
                 department_hash, position_type, ability_score, 
                 ai_capability_score, performance_score, potential_score,
                 culture_fit_score, business_contribution_score, composite_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                hash_identifier(mapped['employee_id']),
                mapped['university'].strip(),
                mapped['major'].strip(),
                mapped['degree'].strip(),
                int(mapped['hire_date'][:4]),
                hash_identifier(mapped['department']),
                mapped['position_type'].strip(),
                float(mapped.get('ability_score', 50)),
                float(mapped.get('ai_capability_score', 50)),
                float(mapped.get('performance_score', 50)),
                calculate_potential_score(mapped),
                float(mapped.get('culture_fit_score', 50)),
                float(mapped.get('business_contribution_score', 50)),
                composite,
            ))
            
            processed += 1
            
        except Exception as e:
            errors.append(f"第 {i+1} 条: {str(e)}")
    
    conn.commit()
    return processed, errors


def main():
    parser = argparse.ArgumentParser(description='从飞书表格导入数据')
    parser.add_argument('--url', required=True, help='飞书表格链接或 JSON 文件路径')
    parser.add_argument('--output', default='data/rank-insight/metrics.db', help='输出数据库路径')
    args = parser.parse_args()
    
    print(f"📊 开始从飞书导入数据")
    print("=" * 50)
    
    # 确保输出目录存在
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    
    # 创建数据库
    conn = create_metrics_db(args.output)
    
    # 读取数据
    if args.url.endswith('.json'):
        # 从本地 JSON 文件读取
        with open(args.url, 'r', encoding='utf-8') as f:
            data = json.load(f)
    else:
        print("❌ 暂不支持直接从飞书 URL 导入，请先导出为 JSON 文件")
        print("   导出步骤：")
        print("   1. 打开飞书表格")
        print("   2. 点击「更多」→「导出」→「JSON」")
        print("   3. 保存文件后使用 --url <文件路径> 参数")
        conn.close()
        return
    
    # 导入数据
    processed, errors = import_from_json(data, conn)
    
    conn.close()
    
    # 输出结果
    print(f"\n✅ 导入完成")
    print(f"  成功: {processed} 条")
    if errors:
        print(f"  失败: {len(errors)} 条")
        for error in errors[:10]:
            print(f"    - {error}")
    
    print(f"\n📁 输出文件: {args.output}")


if __name__ == '__main__':
    main()
