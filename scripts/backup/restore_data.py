#!/usr/bin/env python3
"""
数据恢复脚本
用法：python scripts/backup/restore_data.py --backup <backup_dir>
"""

import argparse
import shutil
import sys
from datetime import datetime
from pathlib import Path


def restore_data(backup_dir):
    """恢复数据"""
    backup_path = Path(backup_dir)
    
    if not backup_path.exists():
        print(f"❌ 备份目录不存在: {backup_dir}")
        return False
    
    # 检查备份目录结构
    data_backup = backup_path / 'data'
    if not data_backup.exists():
        print(f"❌ 备份目录格式错误: 缺少 data 目录")
        return False
    
    # 恢复数据文件
    target_dir = Path('data')
    
    print(f"📁 恢复数据从: {backup_dir}")
    print(f"📁 恢复到: {target_dir.absolute()}")
    print()
    
    # 统计文件
    files = list(data_backup.rglob('*'))
    files = [f for f in files if f.is_file()]
    
    print(f"📊 找到 {len(files)} 个文件")
    print()
    
    # 恢复文件
    restored = 0
    errors = []
    
    for file in files:
        relative = file.relative_to(data_backup)
        target = target_dir / relative
        
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(file, target)
            restored += 1
        except Exception as e:
            errors.append(f"{relative}: {str(e)}")
    
    # 输出结果
    print(f"✅ 恢复完成")
    print(f"  成功: {restored} 个文件")
    if errors:
        print(f"  失败: {len(errors)} 个文件")
        for error in errors[:10]:
            print(f"    - {error}")
    
    return len(errors) == 0


def main():
    parser = argparse.ArgumentParser(description='恢复数据')
    parser.add_argument('--backup', required=True, help='备份目录路径')
    args = parser.parse_args()
    
    print(f"🔄 开始恢复数据")
    print("=" * 50)
    
    success = restore_data(args.backup)
    
    if success:
        print("\n✅ 数据恢复成功！")
    else:
        print("\n❌ 数据恢复失败！")
        sys.exit(1)


if __name__ == '__main__':
    main()
