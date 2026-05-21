#!/usr/bin/env python3
"""
数据时效检查脚本
用法：python scripts/update/check_updates.py
"""

import sqlite3
import csv
import json
from datetime import datetime, date
from pathlib import Path


def check_rankings():
    """检查排名数据时效"""
    rankings_file = Path('data/rankings.csv')
    if not rankings_file.exists():
        return {'status': 'missing', 'message': '排名数据文件不存在'}
    
    # 检查文件修改时间
    mtime = datetime.fromtimestamp(rankings_file.stat().st_mtime)
    days_old = (datetime.now() - mtime).days
    
    # 统计记录数
    with open(rankings_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        count = sum(1 for _ in reader)
    
    if days_old > 365:
        return {'status': 'outdated', 'message': f'排名数据已过期 ({days_old} 天前更新)', 'count': count}
    elif days_old > 180:
        return {'status': 'warning', 'message': f'排名数据较旧 ({days_old} 天前更新)', 'count': count}
    else:
        return {'status': 'ok', 'message': f'排名数据较新 ({days_old} 天前更新)', 'count': count}


def check_scores():
    """检查分数线数据时效"""
    scores_file = Path('data/scores.db')
    if not scores_file.exists():
        return {'status': 'missing', 'message': '分数线数据文件不存在'}
    
    try:
        conn = sqlite3.connect(scores_file)
        cursor = conn.cursor()
        
        # 检查数据年份
        cursor.execute('SELECT MAX(year) FROM admission_scores')
        max_year = cursor.fetchone()[0]
        
        # 统计记录数
        cursor.execute('SELECT COUNT(*) FROM admission_scores')
        count = cursor.fetchone()[0]
        
        conn.close()
        
        current_year = date.today().year
        if max_year and max_year < current_year - 1:
            return {'status': 'outdated', 'message': f'分数线数据最新年份为 {max_year}', 'count': count}
        else:
            return {'status': 'ok', 'message': f'分数线数据较新 (最新年份: {max_year})', 'count': count}
    except Exception as e:
        return {'status': 'error', 'message': f'检查分数线数据失败: {str(e)}'}


def check_admission():
    """检查考研报录比数据时效"""
    admission_file = Path('skills/择校分析/data/admission.db')
    if not admission_file.exists():
        return {'status': 'missing', 'message': '考研报录比数据文件不存在'}
    
    try:
        conn = sqlite3.connect(admission_file)
        cursor = conn.cursor()
        
        cursor.execute('SELECT MAX(year) FROM admission_ratios')
        max_year = cursor.fetchone()[0]
        
        cursor.execute('SELECT COUNT(*) FROM admission_ratios')
        count = cursor.fetchone()[0]
        
        conn.close()
        
        current_year = date.today().year
        if max_year and max_year < current_year - 1:
            return {'status': 'outdated', 'message': f'考研报录比数据最新年份为 {max_year}', 'count': count}
        else:
            return {'status': 'ok', 'message': f'考研报录比数据较新 (最新年份: {max_year})', 'count': count}
    except Exception as e:
        return {'status': 'error', 'message': f'检查考研报录比数据失败: {str(e)}'}


def check_employee_metrics():
    """检查员工指标数据"""
    metrics_file = Path('data/rank-insight/metrics.db')
    if not metrics_file.exists():
        return {'status': 'missing', 'message': '员工指标数据文件不存在（需要导入员工数据）'}
    
    try:
        conn = sqlite3.connect(metrics_file)
        cursor = conn.cursor()
        
        cursor.execute('SELECT COUNT(*) FROM employee_metrics')
        count = cursor.fetchone()[0]
        
        cursor.execute('SELECT MAX(created_at) FROM employee_metrics')
        last_update = cursor.fetchone()[0]
        
        conn.close()
        
        if count == 0:
            return {'status': 'empty', 'message': '员工指标数据为空（需要导入员工数据）'}
        else:
            return {'status': 'ok', 'message': f'员工指标数据存在 ({count} 条记录)', 'count': count, 'last_update': last_update}
    except Exception as e:
        return {'status': 'error', 'message': f'检查员工指标数据失败: {str(e)}'}


def main():
    print("📊 数据时效检查报告")
    print("=" * 60)
    print(f"检查时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print()
    
    checks = [
        ("软科排名", check_rankings),
        ("录取分数线", check_scores),
        ("考研报录比", check_admission),
        ("员工指标", check_employee_metrics),
    ]
    
    status_icons = {
        'ok': '✅',
        'warning': '⚠️',
        'outdated': '❌',
        'missing': '❌',
        'empty': '⚠️',
        'error': '❌',
    }
    
    for name, check_func in checks:
        result = check_func()
        icon = status_icons.get(result['status'], '❓')
        print(f"{icon} {name}: {result['message']}")
    
    print()
    print("=" * 60)
    print("💡 更新命令：")
    print("  python scripts/update/update_all.py")
    print("  python scripts/import/import_employee_data.py --input <file>")


if __name__ == '__main__':
    main()
