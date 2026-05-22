#!/usr/bin/env python3
"""
Excel 员工数据导入脚本
用法：python scripts/import/import_from_excel.py --input <file.xlsx> [--output <db>]
"""

import argparse
import sqlite3
import hashlib
import sys
from datetime import datetime, date
from pathlib import Path

try:
    import openpyxl
except ImportError:
    print("❌ 缺少 openpyxl 依赖，请运行: pip install openpyxl")
    sys.exit(1)


REQUIRED_FIELDS = [
    'employee_id', 'university', 'major', 'degree',
    'hire_date', 'department', 'position', 'position_type'
]

VALID_POSITION_TYPES = [
    '技术类', '产品类', '设计类', '研发类', '生产类',
    '运营类', '市场类', '职能类', '管理类'
]

VALID_DEGREES = ['本科', '硕士', '博士']


def hash_identifier(identifier, salt='university-insight'):
    """哈希化标识符"""
    return hashlib.sha256(f"{salt}{identifier}".encode()).hexdigest()[:16]


def validate_row(row, row_num):
    """验证单行数据"""
    errors = []
    
    for field in REQUIRED_FIELDS:
        if field not in row or not row[field]:
            errors.append(f"缺少 {field} 字段")
    
    if row.get('position_type') and row['position_type'] not in VALID_POSITION_TYPES:
        errors.append(f"岗位类型 '{row['position_type']}' 不在预设列表中")
    
    if row.get('degree') and row['degree'] not in VALID_DEGREES:
        errors.append(f"学历 '{row['degree']}' 不在预设列表中")
    
    if row.get('hire_date'):
        try:
            if isinstance(row['hire_date'], datetime):
                pass
            elif isinstance(row['hire_date'], str):
                datetime.strptime(row['hire_date'], '%Y-%m-%d')
        except ValueError:
            errors.append(f"日期格式错误，应为 YYYY-MM-DD")
    
    return errors


def calculate_potential_score(employee):
    """计算潜力得分"""
    learning = float(employee.get('learning_score', 50))
    adaptability = float(employee.get('adaptability_score', 50))
    
    hire_date = employee.get('hire_date', '2023-01-01')
    if isinstance(hire_date, datetime):
        hire_date = hire_date.date()
    elif isinstance(hire_date, str):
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


def read_excel(file_path):
    """读取 Excel 文件"""
    wb = openpyxl.load_workbook(file_path, read_only=True)
    ws = wb.active
    
    # 读取表头
    headers = []
    for cell in next(ws.iter_rows(min_row=1, max_row=1)):
        headers.append(cell.value)
    
    # 读取数据
    data = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        row_dict = {}
        for i, value in enumerate(row):
            if i < len(headers):
                row_dict[headers[i]] = value
        data.append(row_dict)
    
    wb.close()
    return data


def import_excel(file_path, conn):
    """导入 Excel 文件"""
    processed = 0
    skipped = 0
    errors = []
    
    try:
        data = read_excel(file_path)
    except Exception as e:
        return 0, 0, [f"读取 Excel 文件失败: {str(e)}"]
    
    for i, row in enumerate(data):
        # 验证数据
        row_errors = validate_row(row, i + 2)
        if row_errors:
            errors.append(f"第 {i + 2} 行: {'; '.join(row_errors)}")
            skipped += 1
            continue
        
        try:
            # 处理日期
            hire_date = row['hire_date']
            if isinstance(hire_date, datetime):
                hire_year = hire_date.year
                hire_date_str = hire_date.strftime('%Y-%m-%d')
            elif isinstance(hire_date, str):
                hire_year = int(hire_date[:4])
                hire_date_str = hire_date
            else:
                hire_year = 2023
                hire_date_str = '2023-01-01'
            
            # 计算综合得分
            employee_data = dict(row)
            employee_data['hire_date'] = hire_date_str
            composite = calculate_composite_score(employee_data)
            
            # 插入数据库
            conn.execute('''
                INSERT OR REPLACE INTO employee_metrics 
                (employee_hash, university, major, degree, hire_year, 
                 department_hash, position_type, ability_score, 
                 ai_capability_score, performance_score, potential_score,
                 culture_fit_score, business_contribution_score, composite_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                hash_identifier(str(row['employee_id'])),
                str(row['university']).strip(),
                str(row['major']).strip(),
                str(row['degree']).strip(),
                hire_year,
                hash_identifier(str(row['department'])),
                str(row['position_type']).strip(),
                float(row.get('ability_score', 50) or 50),
                float(row.get('ai_capability_score', 50) or 50),
                float(row.get('performance_score', 50) or 50),
                calculate_potential_score(employee_data),
                float(row.get('culture_fit_score', 50) or 50),
                float(row.get('business_contribution_score', 50) or 50),
                composite,
            ))
            
            processed += 1
            
        except Exception as e:
            errors.append(f"第 {i + 2} 行: {str(e)}")
            skipped += 1
    
    conn.commit()
    return processed, skipped, errors


def main():
    parser = argparse.ArgumentParser(description='从 Excel 导入员工数据')
    parser.add_argument('--input', required=True, help='输入文件路径 (Excel)')
    parser.add_argument('--output', default='data/rank-insight/metrics.db', help='输出数据库路径')
    parser.add_argument('--validate-only', action='store_true', help='只验证不导入')
    args = parser.parse_args()
    
    print(f"📊 开始导入数据: {args.input}")
    print("=" * 50)
    
    # 检查文件是否存在
    if not Path(args.input).exists():
        print(f"❌ 文件不存在: {args.input}")
        sys.exit(1)
    
    # 检查文件扩展名
    if not args.input.endswith(('.xlsx', '.xls')):
        print(f"❌ 不支持的文件格式，请使用 .xlsx 或 .xls 文件")
        sys.exit(1)
    
    # 确保输出目录存在
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    
    # 创建数据库
    conn = create_metrics_db(args.output)
    
    # 导入数据
    processed, skipped, errors = import_excel(args.input, conn)
    
    conn.close()
    
    # 输出结果
    print(f"\n{'✅ 验证' if args.validate_only else '✅ 导入'}完成")
    print(f"  成功: {processed} 条")
    print(f"  跳过: {skipped} 条")
    
    if errors:
        print(f"\n⚠️  错误详情:")
        for error in errors[:10]:
            print(f"  - {error}")
        if len(errors) > 10:
            print(f"  ... 还有 {len(errors) - 10} 个错误")
    
    if not args.validate_only:
        print(f"\n📁 输出文件: {args.output}")
    
    if skipped > 0:
        sys.exit(1)


if __name__ == '__main__':
    main()
