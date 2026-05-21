#!/usr/bin/env python3
"""
一键更新所有公开数据
用法：python scripts/update/update_all.py [--dry-run] [--only=rankings]
"""

import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path


def run_command(cmd, name):
    """运行命令"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            print(f"✅ {name} 更新完成")
            if result.stdout:
                print(result.stdout)
        else:
            print(f"❌ {name} 更新失败")
            if result.stderr:
                print(result.stderr)
        return result.returncode == 0
    except Exception as e:
        print(f"❌ {name} 更新失败: {e}")
        return False


def update_rankings():
    """更新软科排名"""
    cmd = "python scripts/crawl_rankings.py"
    return run_command(cmd, "软科排名")


def update_scores():
    """更新录取分数线"""
    cmd = "python scripts/import_scores.py"
    return run_command(cmd, "录取分数线")


def update_admission():
    """更新考研报录比"""
    cmd = "python scripts/import_admission.py"
    return run_command(cmd, "考研报录比")


def main():
    parser = argparse.ArgumentParser(description='更新公开数据')
    parser.add_argument('--dry-run', action='store_true', help='只检查不更新')
    parser.add_argument('--only', type=str, help='只更新指定数据')
    args = parser.parse_args()
    
    print(f"📊 开始更新数据 - {datetime.now()}")
    print("=" * 50)
    
    updates = [
        ('rankings', update_rankings),
        ('scores', update_scores),
        ('admission', update_admission),
    ]
    
    success_count = 0
    fail_count = 0
    
    for name, func in updates:
        if args.only and args.only != name:
            continue
        
        print(f"\n🔄 更新 {name}...")
        try:
            if not args.dry_run:
                if func():
                    success_count += 1
                else:
                    fail_count += 1
            else:
                print(f"🔍 {name} 检查完成")
                success_count += 1
        except Exception as e:
            print(f"❌ {name} 更新失败: {e}")
            fail_count += 1
    
    print("\n" + "=" * 50)
    print(f"📊 更新完成 - {datetime.now()}")
    print(f"  成功：{success_count}")
    print(f"  失败：{fail_count}")
    
    if fail_count > 0:
        sys.exit(1)


if __name__ == '__main__':
    main()
