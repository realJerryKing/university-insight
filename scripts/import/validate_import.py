#!/usr/bin/env python3
"""
数据验证脚本
用法：python scripts/import/validate_import.py <file_path>
"""

import sys
import csv
import json
from pathlib import Path

REQUIRED_FIELDS = [
    'employee_id', 'university', 'major', 'degree',
    'hire_date', 'department', 'position', 'position_type'
]

VALID_POSITION_TYPES = [
    '技术类', '产品类', '设计类', '研发类', '生产类',
    '运营类', '市场类', '职能类', '管理类'
]

VALID_DEGREES = ['本科', '硕士', '博士']


def validate_csv(file_path):
    """验证 CSV 文件"""
    errors = []
    warnings = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            
            # 检查必填字段
            missing_fields = [f for f in REQUIRED_FIELDS if f not in headers]
            if missing_fields:
                errors.append(f"缺少必填字段：{', '.join(missing_fields)}")
            
            # 检查每一行
            for i, row in enumerate(reader, start=2):
                # 检查必填字段是否为空
                for field in REQUIRED_FIELDS:
                    if field in row and not row[field].strip():
                        errors.append(f"第 {i} 行：{field} 字段为空")
                
                # 检查岗位类型
                if row.get('position_type') and row['position_type'] not in VALID_POSITION_TYPES:
                    warnings.append(f"第 {i} 行：岗位类型 '{row['position_type']}' 不在预设列表中")
                
                # 检查学历
                if row.get('degree') and row['degree'] not in VALID_DEGREES:
                    warnings.append(f"第 {i} 行：学历 '{row['degree']}' 不在预设列表中")
                
    except Exception as e:
        errors.append(f"读取文件失败：{str(e)}")
    
    return errors, warnings


def validate_json(file_path):
    """验证 JSON 文件"""
    errors = []
    warnings = []
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
            if not isinstance(data, list):
                errors.append("JSON 文件应为数组格式")
                return errors, warnings
            
            for i, item in enumerate(data):
                # 检查必填字段
                for field in REQUIRED_FIELDS:
                    if field not in item or not item[field]:
                        errors.append(f"第 {i+1} 条记录：缺少 {field} 字段")
                
                # 检查岗位类型
                if item.get('position_type') and item['position_type'] not in VALID_POSITION_TYPES:
                    warnings.append(f"第 {i+1} 条记录：岗位类型 '{item['position_type']}' 不在预设列表中")
                
    except Exception as e:
        errors.append(f"读取文件失败：{str(e)}")
    
    return errors, warnings


def main():
    if len(sys.argv) < 2:
        print("用法：python validate_import.py <file_path>")
        sys.exit(1)
    
    file_path = sys.argv[1]
    
    if not Path(file_path).exists():
        print(f"❌ 文件不存在：{file_path}")
        sys.exit(1)
    
    print(f"📊 验证文件：{file_path}")
    print("=" * 50)
    
    if file_path.endswith('.csv'):
        errors, warnings = validate_csv(file_path)
    elif file_path.endswith('.json'):
        errors, warnings = validate_json(file_path)
    else:
        print("❌ 不支持的文件格式，请使用 CSV 或 JSON")
        sys.exit(1)
    
    if errors:
        print(f"\n❌ 发现 {len(errors)} 个错误：")
        for error in errors:
            print(f"  - {error}")
    
    if warnings:
        print(f"\n⚠️  发现 {len(warnings)} 个警告：")
        for warning in warnings:
            print(f"  - {warning}")
    
    if not errors and not warnings:
        print("\n✅ 数据验证通过！")
    elif not errors:
        print("\n✅ 数据验证通过（有警告）")
    else:
        print("\n❌ 数据验证失败，请修复错误后重试")
        sys.exit(1)


if __name__ == '__main__':
    main()
