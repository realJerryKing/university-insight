#!/usr/bin/env python3
"""
生成排名脚本
用法：python skills/产粮地图/scripts/generate_rankings.py --input <db> --output <db>
"""

import argparse
import sqlite3
import json
import statistics
from datetime import datetime


def calculate_university_rankings(metrics_db, output_db):
    """计算高校排名"""
    conn = sqlite3.connect(metrics_db)
    cursor = conn.cursor()
    
    # 获取所有高校和岗位类型的组合（不使用 STDEV，改用 Python 计算）
    cursor.execute('''
        SELECT university, position_type, 
               AVG(composite_score) as avg_score,
               COUNT(*) as sample_size
        FROM employee_metrics
        GROUP BY university, position_type
        HAVING COUNT(*) >= 1
    ''')
    
    results = cursor.fetchall()
    
    # 创建输出数据库
    out_conn = sqlite3.connect(output_db)
    out_cursor = out_conn.cursor()
    
    out_cursor.execute('''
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
    
    out_cursor.execute('''
        CREATE TABLE IF NOT EXISTS ranking_summary (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            scope TEXT,
            position_type TEXT,
            university TEXT,
            college TEXT,
            major TEXT,
            rankings TEXT,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(scope, position_type, university, college, major)
        )
    ''')
    
    # 处理每个组合
    for university, position_type, avg_score, sample_size in results:
        # 使用 Python 计算标准差
        cursor.execute('''
            SELECT composite_score FROM employee_metrics
            WHERE university = ? AND position_type = ?
        ''', (university, position_type))
        scores = [row[0] for row in cursor.fetchall()]
        std_score = statistics.stdev(scores) if len(scores) > 1 else 0
        
        # 计算置信度
        confidence = min(1.0, sample_size / 50)
        
        # 计算最终得分（考虑置信度）
        final_score = avg_score * confidence
        
        # 获取各维度平均分
        cursor.execute('''
            SELECT 
                AVG(ability_score),
                AVG(ai_capability_score),
                AVG(performance_score),
                AVG(potential_score),
                AVG(culture_fit_score),
                AVG(business_contribution_score)
            FROM employee_metrics
            WHERE university = ? AND position_type = ?
        ''', (university, position_type))
        
        dimensions = cursor.fetchone()
        dimension_scores = {
            'ability': round(dimensions[0], 2) if dimensions[0] else 0,
            'ai': round(dimensions[1], 2) if dimensions[1] else 0,
            'performance': round(dimensions[2], 2) if dimensions[2] else 0,
            'potential': round(dimensions[3], 2) if dimensions[3] else 0,
            'culture_fit': round(dimensions[4], 2) if dimensions[4] else 0,
            'business_contribution': round(dimensions[5], 2) if dimensions[5] else 0,
        }
        
        # 插入排名
        out_cursor.execute('''
            INSERT OR REPLACE INTO university_rankings 
            (university, position_type, avg_score, std_score, sample_size, 
             confidence, final_score, dimension_scores)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            university, position_type,
            round(avg_score, 2),
            round(std_score, 2) if std_score else 0,
            sample_size,
            round(confidence, 2),
            round(final_score, 2),
            json.dumps(dimension_scores, ensure_ascii=False)
        ))
    
    out_conn.commit()
    
    # 生成汇总排名
    generate_summary_rankings(out_conn)
    
    # 生成学院级排名
    college_count = generate_college_rankings(metrics_db, out_conn)
    
    # 生成专业级排名
    major_count = generate_major_rankings(metrics_db, out_conn)
    
    conn.close()
    out_conn.close()
    
    return len(results), college_count, major_count


def generate_summary_rankings(conn):
    """生成汇总排名"""
    cursor = conn.cursor()
    
    # 获取所有岗位类型
    cursor.execute('SELECT DISTINCT position_type FROM university_rankings')
    position_types = [row[0] for row in cursor.fetchall()]
    
    # 综合排名（所有岗位）
    cursor.execute('''
        SELECT university, 
               AVG(final_score) as avg_final_score,
               SUM(sample_size) as total_sample,
               COUNT(DISTINCT position_type) as position_count
        FROM university_rankings
        GROUP BY university
        ORDER BY avg_final_score DESC
    ''')
    
    overall_rankings = []
    for i, (university, score, sample, pos_count) in enumerate(cursor.fetchall(), 1):
        overall_rankings.append({
            'rank': i,
            'university': university,
            'score': round(score, 2),
            'sample_size': sample,
            'position_count': pos_count,
            'confidence': '高' if sample >= 50 else ('中' if sample >= 20 else '低')
        })
    
    conn.execute('''
        INSERT OR REPLACE INTO ranking_summary (scope, position_type, rankings)
        VALUES (?, ?, ?)
    ''', ('overall', 'all', json.dumps(overall_rankings, ensure_ascii=False)))
    
    # 按岗位类型排名
    for pos_type in position_types:
        cursor.execute('''
            SELECT university, final_score, sample_size, confidence
            FROM university_rankings
            WHERE position_type = ?
            ORDER BY final_score DESC
        ''', (pos_type,))
        
        rankings = []
        for i, (university, score, sample, conf) in enumerate(cursor.fetchall(), 1):
            rankings.append({
                'rank': i,
                'university': university,
                'score': round(score, 2),
                'sample_size': sample,
                'confidence': '高' if conf >= 0.8 else ('中' if conf >= 0.4 else '低')
            })
        
        conn.execute('''
            INSERT OR REPLACE INTO ranking_summary (scope, position_type, rankings)
            VALUES (?, ?, ?)
        ''', ('by_position', pos_type, json.dumps(rankings, ensure_ascii=False)))
    
    conn.commit()


def generate_college_rankings(metrics_db, conn):
    """生成学院级排名"""
    cursor = conn.cursor()
    m_conn = sqlite3.connect(metrics_db)
    m_cursor = m_conn.cursor()
    
    # 按高校+学院+岗位类型聚合
    m_cursor.execute('''
        SELECT university, college, position_type,
               AVG(composite_score) as avg_score,
               COUNT(*) as sample_size
        FROM employee_metrics
        WHERE college != '' AND college IS NOT NULL
        GROUP BY university, college, position_type
        HAVING COUNT(*) >= 1
    ''')
    
    results = m_cursor.fetchall()
    
    for university, college, position_type, avg_score, sample_size in results:
        # 获取各维度平均分
        m_cursor.execute('''
            SELECT AVG(ability_score), AVG(ai_capability_score),
                   AVG(performance_score), AVG(potential_score),
                   AVG(culture_fit_score), AVG(business_contribution_score)
            FROM employee_metrics
            WHERE university = ? AND college = ? AND position_type = ?
        ''', (university, college, position_type))
        
        dims = m_cursor.fetchone()
        dimension_scores = {
            'ability': round(dims[0] or 0, 2),
            'ai': round(dims[1] or 0, 2),
            'performance': round(dims[2] or 0, 2),
            'potential': round(dims[3] or 0, 2),
            'culture_fit': round(dims[4] or 0, 2),
            'business_contribution': round(dims[5] or 0, 2),
        }
        
        confidence = min(1.0, sample_size / 50)
        final_score = avg_score * confidence
        
        cursor.execute('''
            INSERT OR REPLACE INTO ranking_summary 
            (scope, position_type, university, college, major, rankings)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('college', position_type, university, college, '', json.dumps({
            'score': round(final_score, 2),
            'avg_score': round(avg_score, 2),
            'sample_size': sample_size,
            'confidence': '高' if sample_size >= 50 else ('中' if sample_size >= 20 else '低'),
            'dimensions': dimension_scores,
        }, ensure_ascii=False)))
    
    conn.commit()
    m_conn.close()
    return len(results)


def generate_major_rankings(metrics_db, conn):
    """生成专业级排名"""
    cursor = conn.cursor()
    m_conn = sqlite3.connect(metrics_db)
    m_cursor = m_conn.cursor()
    
    # 按专业+高校聚合（跨校对比同一专业）
    m_cursor.execute('''
        SELECT major, university, position_type,
               AVG(composite_score) as avg_score,
               COUNT(*) as sample_size
        FROM employee_metrics
        WHERE major != '' AND major IS NOT NULL
        GROUP BY major, university, position_type
        HAVING COUNT(*) >= 1
    ''')
    
    results = m_cursor.fetchall()
    
    for major, university, position_type, avg_score, sample_size in results:
        m_cursor.execute('''
            SELECT AVG(ability_score), AVG(ai_capability_score),
                   AVG(performance_score), AVG(potential_score),
                   AVG(culture_fit_score), AVG(business_contribution_score)
            FROM employee_metrics
            WHERE major = ? AND university = ? AND position_type = ?
        ''', (major, university, position_type))
        
        dims = m_cursor.fetchone()
        dimension_scores = {
            'ability': round(dims[0] or 0, 2),
            'ai': round(dims[1] or 0, 2),
            'performance': round(dims[2] or 0, 2),
            'potential': round(dims[3] or 0, 2),
            'culture_fit': round(dims[4] or 0, 2),
            'business_contribution': round(dims[5] or 0, 2),
        }
        
        confidence = min(1.0, sample_size / 50)
        final_score = avg_score * confidence
        
        cursor.execute('''
            INSERT OR REPLACE INTO ranking_summary 
            (scope, position_type, university, college, major, rankings)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', ('major', position_type, university, '', major, json.dumps({
            'score': round(final_score, 2),
            'avg_score': round(avg_score, 2),
            'sample_size': sample_size,
            'confidence': '高' if sample_size >= 50 else ('中' if sample_size >= 20 else '低'),
            'dimensions': dimension_scores,
        }, ensure_ascii=False)))
    
    conn.commit()
    m_conn.close()
    return len(results)


def main():
    parser = argparse.ArgumentParser(description='生成高校排名')
    parser.add_argument('--input', default='data/rank-insight/metrics.db', help='输入数据库路径')
    parser.add_argument('--output', default='data/rank-insight/rankings.db', help='输出数据库路径')
    args = parser.parse_args()
    
    print(f"📊 开始生成排名: {args.input}")
    print("=" * 50)
    
    # 确保输出目录存在
    from pathlib import Path
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    
    # 生成排名
    uni_count, college_count, major_count = calculate_university_rankings(args.input, args.output)
    
    print(f"\n✅ 排名生成完成")
    print(f"  高校排名: {uni_count} 个")
    print(f"  学院排名: {college_count} 个")
    print(f"  专业排名: {major_count} 个")
    print(f"\n📁 输出文件: {args.output}")


if __name__ == '__main__':
    main()
