#!/usr/bin/env python3
"""
报告生成脚本
用法：python scripts/generate_report.py --type <type> [--position <type>] [--top <n>]
"""

import argparse
import sqlite3
import json
from datetime import datetime


def load_rankings(db_path, scope='overall', position_type='all', top_n=10):
    """加载排名数据"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT rankings FROM ranking_summary
        WHERE scope = ? AND position_type = ?
    ''', (scope, position_type))
    
    result = cursor.fetchone()
    conn.close()
    
    if result:
        rankings = json.loads(result[0])
        return rankings[:top_n]
    return []


def load_university_details(db_path, university):
    """加载高校详细信息"""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT position_type, avg_score, sample_size, confidence, dimension_scores
        FROM university_rankings
        WHERE university = ?
        ORDER BY final_score DESC
    ''', (university,))
    
    results = cursor.fetchall()
    conn.close()
    
    details = []
    for pos_type, avg_score, sample, conf, dim_scores in results:
        details.append({
            'position_type': pos_type,
            'avg_score': avg_score,
            'sample_size': sample,
            'confidence': '高' if conf >= 0.8 else ('中' if conf >= 0.4 else '低'),
            'dimension_scores': json.loads(dim_scores) if dim_scores else {}
        })
    
    return details


def generate_overall_report(db_path, top_n=10):
    """生成综合排名报告"""
    rankings = load_rankings(db_path, 'overall', 'all', top_n)
    
    report = []
    report.append("# 🎯 高校人才排名报告")
    report.append(f"\n生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append("\n## 📊 综合排名 TOP {}".format(top_n))
    report.append("\n| 排名 | 高校 | 综合得分 | 样本量 | 置信度 |")
    report.append("|------|------|----------|--------|--------|")
    
    for r in rankings:
        report.append(f"| {r['rank']} | {r['university']} | {r['score']} | {r['sample_size']} | {r['confidence']} |")
    
    report.append("\n---")
    report.append("\n📊 数据来源：公司内部员工数据（脱敏）")
    
    return '\n'.join(report)


def generate_position_report(db_path, position_type, top_n=10):
    """生成岗位类型排名报告"""
    rankings = load_rankings(db_path, 'by_position', position_type, top_n)
    
    report = []
    report.append(f"# 🎯 {position_type}人才排名报告")
    report.append(f"\n生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"\n## 📊 {position_type}排名 TOP {top_n}")
    report.append("\n| 排名 | 高校 | 综合得分 | 样本量 | 置信度 |")
    report.append("|------|------|----------|--------|--------|")
    
    for r in rankings:
        report.append(f"| {r['rank']} | {r['university']} | {r['score']} | {r['sample_size']} | {r['confidence']} |")
    
    report.append("\n---")
    report.append("\n📊 数据来源：公司内部员工数据（脱敏）")
    
    return '\n'.join(report)


def generate_university_report(db_path, university):
    """生成单个高校分析报告"""
    details = load_university_details(db_path, university)
    
    if not details:
        return f"未找到 {university} 的数据"
    
    report = []
    report.append(f"# 🏫 {university} 人才分析报告")
    report.append(f"\n生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    
    report.append("\n## 📊 各岗位类型表现")
    report.append("\n| 岗位类型 | 平均得分 | 样本量 | 置信度 |")
    report.append("|----------|----------|--------|--------|")
    
    for d in details:
        report.append(f"| {d['position_type']} | {d['avg_score']} | {d['sample_size']} | {d['confidence']} |")
    
    report.append("\n## 📈 能力维度分析")
    
    for d in details:
        if d['dimension_scores']:
            report.append(f"\n### {d['position_type']}")
            report.append("\n| 维度 | 得分 |")
            report.append("|------|------|")
            for dim, score in d['dimension_scores'].items():
                dim_name = {
                    'ability': '专业能力',
                    'ai': 'AI 能力',
                    'performance': '绩效表现',
                    'potential': '潜力与成长',
                    'culture_fit': '文化适配',
                    'business_contribution': '业务贡献'
                }.get(dim, dim)
                report.append(f"| {dim_name} | {score} |")
    
    report.append("\n---")
    report.append("\n📊 数据来源：公司内部员工数据（脱敏）")
    
    return '\n'.join(report)


def generate_comparison_report(db_path, universities):
    """生成高校对比报告"""
    report = []
    report.append("# ⚖️ 高校对比报告")
    report.append(f"\n生成时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    report.append(f"\n对比高校：{', '.join(universities)}")
    
    report.append("\n## 📊 综合得分对比")
    report.append("\n| 高校 | 综合得分 | 样本量 | 置信度 |")
    report.append("|------|----------|--------|--------|")
    
    for uni in universities:
        details = load_university_details(db_path, uni)
        if details:
            avg_score = sum(d['avg_score'] for d in details) / len(details)
            total_sample = sum(d['sample_size'] for d in details)
            confidence = '高' if total_sample >= 50 else ('中' if total_sample >= 20 else '低')
            report.append(f"| {uni} | {avg_score:.2f} | {total_sample} | {confidence} |")
        else:
            report.append(f"| {uni} | 无数据 | 0 | - |")
    
    report.append("\n## 📈 能力维度对比")
    
    for dim_name, dim_key in [('专业能力', 'ability'), ('AI 能力', 'ai'), 
                               ('绩效表现', 'performance'), ('潜力与成长', 'potential'),
                               ('文化适配', 'culture_fit'), ('业务贡献', 'business_contribution')]:
        report.append(f"\n### {dim_name}")
        report.append("\n| 高校 | 得分 |")
        report.append("|------|------|")
        
        for uni in universities:
            details = load_university_details(db_path, uni)
            if details and details[0]['dimension_scores']:
                score = details[0]['dimension_scores'].get(dim_key, 0)
                report.append(f"| {uni} | {score} |")
            else:
                report.append(f"| {uni} | 无数据 |")
    
    report.append("\n---")
    report.append("\n📊 数据来源：公司内部员工数据（脱敏）")
    
    return '\n'.join(report)


def main():
    parser = argparse.ArgumentParser(description='生成报告')
    parser.add_argument('--type', required=True, 
                        choices=['overall', 'position', 'university', 'comparison'],
                        help='报告类型')
    parser.add_argument('--db', default='data/rank-insight/rankings.db', help='排名数据库路径')
    parser.add_argument('--position', help='岗位类型（position 类型必填）')
    parser.add_argument('--university', help='高校名称（university 类型必填）')
    parser.add_argument('--universities', nargs='+', help='高校列表（comparison 类型必填）')
    parser.add_argument('--top', type=int, default=10, help='TOP N')
    parser.add_argument('--output', help='输出文件路径')
    args = parser.parse_args()
    
    print(f"📊 生成报告: {args.type}")
    print("=" * 50)
    
    # 生成报告
    if args.type == 'overall':
        report = generate_overall_report(args.db, args.top)
    elif args.type == 'position':
        if not args.position:
            print("❌ position 类型需要指定 --position 参数")
            return
        report = generate_position_report(args.db, args.position, args.top)
    elif args.type == 'university':
        if not args.university:
            print("❌ university 类型需要指定 --university 参数")
            return
        report = generate_university_report(args.db, args.university)
    elif args.type == 'comparison':
        if not args.universities:
            print("❌ comparison 类型需要指定 --universities 参数")
            return
        report = generate_comparison_report(args.db, args.universities)
    
    # 输出报告
    if args.output:
        with open(args.output, 'w', encoding='utf-8') as f:
            f.write(report)
        print(f"\n✅ 报告已保存到: {args.output}")
    else:
        print("\n" + report)


if __name__ == '__main__':
    main()
