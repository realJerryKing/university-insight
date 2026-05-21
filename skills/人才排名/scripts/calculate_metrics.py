#!/usr/bin/env python3
"""
指标计算脚本
用法：python scripts/人才排名/calculate_metrics.py --input <file> --output <db>
"""

import argparse
import csv
import json
import sqlite3
import hashlib
from datetime import datetime, date
from pathlib import Path


# 岗位类型配置
POSITION_TYPES = {
    '技术类': {
        'ability': {'code_quality': 0.3, 'tech_depth': 0.35, 'problem_solving': 0.35},
        'ai': {'tool_proficiency': 0.3, 'collaboration': 0.3, 'learning': 0.25, 'innovation': 0.15},
    },
    '产品类': {
        'ability': {'requirement_analysis': 0.35, 'project_management': 0.35, 'user_insight': 0.3},
        'ai': {'tool_proficiency': 0.3, 'collaboration': 0.3, 'learning': 0.25, 'innovation': 0.15},
    },
    '设计类': {
        'ability': {'design_quality': 0.4, 'aesthetic': 0.3, 'user_research': 0.3},
        'ai': {'tool_proficiency': 0.35, 'collaboration': 0.25, 'learning': 0.25, 'innovation': 0.15},
    },
    '研发类': {
        'ability': {'research_depth': 0.4, 'innovation': 0.3, 'problem_solving': 0.3},
        'ai': {'tool_proficiency': 0.25, 'collaboration': 0.3, 'learning': 0.3, 'innovation': 0.15},
    },
    '生产类': {
        'ability': {'process_mastery': 0.35, 'quality_control': 0.35, 'efficiency': 0.3},
        'ai': {'tool_proficiency': 0.3, 'collaboration': 0.3, 'learning': 0.25, 'innovation': 0.15},
    },
    '运营类': {
        'ability': {'data_analysis': 0.35, 'strategy': 0.35, 'execution': 0.3},
        'ai': {'tool_proficiency': 0.3, 'collaboration': 0.3, 'learning': 0.25, 'innovation': 0.15},
    },
    '市场类': {
        'ability': {'market_insight': 0.35, 'creativity': 0.35, 'resource_integration': 0.3},
        'ai': {'tool_proficiency': 0.3, 'collaboration': 0.3, 'learning': 0.25, 'innovation': 0.15},
    },
    '职能类': {
        'ability': {'professional_depth': 0.4, 'process_optimization': 0.3, 'risk_control': 0.3},
        'ai': {'tool_proficiency': 0.3, 'collaboration': 0.3, 'learning': 0.25, 'innovation': 0.15},
    },
    '管理类': {
        'ability': {'leadership': 0.4, 'strategic_thinking': 0.3, 'team_building': 0.3},
        'ai': {'tool_proficiency': 0.2, 'collaboration': 0.35, 'learning': 0.25, 'innovation': 0.2},
    },
}

# 权重配置
WEIGHTS = {
    'ability': 0.20,
    'ai': 0.20,
    'performance': 0.15,
    'potential': 0.25,
    'culture_fit': 0.10,
    'business_contribution': 0.10,
}


def hash_identifier(identifier, salt='university-insight'):
    """哈希化标识符"""
    return hashlib.sha256(f"{salt}{identifier}".encode()).hexdigest()[:16]


def calculate_tenure_score(hire_date):
    """计算在职时长得分"""
    if isinstance(hire_date, str):
        hire_date = datetime.strptime(hire_date, '%Y-%m-%d').date()
    
    years = (date.today() - hire_date).days / 365.25
    
    if years <= 1:
        return 40
    elif years <= 2:
        return 55
    elif years <= 3:
        return 70
    elif years <= 5:
        return 85
    else:
        return 100


def calculate_potential_score(employee):
    """计算潜力得分"""
    # 学习能力 (40%)
    learning = employee.get('learning_score', 50)
    
    # 适应性 (30%)
    adaptability = employee.get('adaptability_score', 50)
    
    # 成长速度 (30%)
    tenure = calculate_tenure_score(employee.get('hire_date', '2023-01-01'))
    promotion = employee.get('promotion_count', 0)
    growth = min(100, tenure + promotion * 15)
    
    return learning * 0.4 + adaptability * 0.3 + growth * 0.3


def calculate_composite_score(employee):
    """计算综合得分"""
    # 专业能力
    ability = employee.get('ability_score', 50)
    
    # AI 能力
    ai = employee.get('ai_capability_score', 50)
    
    # 绩效表现
    performance = employee.get('performance_score', 50)
    
    # 潜力与成长
    potential = calculate_potential_score(employee)
    
    # 文化适配
    culture_fit = employee.get('culture_fit_score', 50)
    
    # 业务贡献
    business = employee.get('business_contribution_score', 50)
    
    # 加权计算
    score = (
        ability * WEIGHTS['ability'] +
        ai * WEIGHTS['ai'] +
        performance * WEIGHTS['performance'] +
        potential * WEIGHTS['potential'] +
        culture_fit * WEIGHTS['culture_fit'] +
        business * WEIGHTS['business_contribution']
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
    
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS university_rankings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            university TEXT,
            position_type TEXT,
            avg_score REAL,
            std_score REAL,
            sample_size INTEGER,
            confidence REAL,
            final_score REAL,
            dimension_scores TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(university, position_type)
        )
    ''')
    
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_employee_university ON employee_metrics(university)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_employee_position ON employee_metrics(position_type)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_ranking_university ON university_rankings(university)')
    
    conn.commit()
    return conn


def process_csv(file_path, conn):
    """处理 CSV 文件"""
    processed = 0
    errors = []
    
    with open(file_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for i, row in enumerate(reader, start=2):
            try:
                # 计算综合得分
                composite = calculate_composite_score(row)
                
                # 插入数据库
                conn.execute('''
                    INSERT OR REPLACE INTO employee_metrics 
                    (employee_hash, university, major, degree, hire_year, 
                     department_hash, position_type, ability_score, 
                     ai_capability_score, performance_score, potential_score,
                     culture_fit_score, business_contribution_score, composite_score)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    hash_identifier(row.get('employee_id', '')),
                    row.get('university', ''),
                    row.get('major', ''),
                    row.get('degree', ''),
                    int(row.get('hire_date', '2023-01-01')[:4]),
                    hash_identifier(row.get('department', '')),
                    row.get('position_type', '技术类'),
                    float(row.get('ability_score', 50)),
                    float(row.get('ai_capability_score', 50)),
                    float(row.get('performance_score', 50)),
                    calculate_potential_score(row),
                    float(row.get('culture_fit_score', 50)),
                    float(row.get('business_contribution_score', 50)),
                    composite,
                ))
                
                processed += 1
                
            except Exception as e:
                errors.append(f"第 {i} 行: {str(e)}")
    
    conn.commit()
    return processed, errors


def main():
    parser = argparse.ArgumentParser(description='计算员工指标')
    parser.add_argument('--input', required=True, help='输入文件路径 (CSV/JSON)')
    parser.add_argument('--output', default='data/rank-insight/metrics.db', help='输出数据库路径')
    args = parser.parse_args()
    
    print(f"📊 开始处理数据: {args.input}")
    print("=" * 50)
    
    # 确保输出目录存在
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    
    # 创建数据库
    conn = create_metrics_db(args.output)
    
    # 处理文件
    if args.input.endswith('.csv'):
        processed, errors = process_csv(args.input, conn)
    else:
        print("❌ 暂不支持该文件格式")
        return
    
    conn.close()
    
    # 输出结果
    print(f"\n✅ 处理完成")
    print(f"  成功: {processed} 条")
    if errors:
        print(f"  失败: {len(errors)} 条")
        for error in errors[:5]:
            print(f"    - {error}")
    
    print(f"\n📁 输出文件: {args.output}")


if __name__ == '__main__':
    main()
