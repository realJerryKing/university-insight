#!/bin/bash
# ============================================================
# University Insight 一键安装脚本
# 用途：将五个 Skills 注册到 OpenCode + 安装 HTML 数据看板
# ============================================================

set -e

GREEN='\033[0;32m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
BLUE='\033[0;34m'
NC='\033[0m'

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SKILLS_DIR="$HOME/.opencode/skills"

echo ""
echo "🎓 University Insight 安装脚本"
echo "================================"
echo ""

if [ ! -d "$SCRIPT_DIR/skills" ]; then
    echo -e "${RED}❌ 错误：找不到 skills 目录${NC}"
    echo "请确保在 university-insight 仓库根目录下运行此脚本"
    exit 1
fi

mkdir -p "$SKILLS_DIR"

echo "📦 正在注册 Skills..."

for skill in "高校信息检索" "择校分析" "校招助手" "人才排名" "学术猎头"; do
    if [ -e "$SKILLS_DIR/$skill" ]; then
        echo -e "${YELLOW}⚠️  $skill 已存在，跳过${NC}"
    else
        ln -s "$SCRIPT_DIR/skills/$skill" "$SKILLS_DIR/$skill"
        echo -e "${GREEN}✅ $skill 已注册${NC}"
    fi
done

echo ""
echo -e "${BLUE}📊 安装 HTML 数据看板...${NC}"

# 创建桌面快捷方式（如果存在桌面目录）
DESKTOP_DIR="$HOME/Desktop"
if [ -d "$DESKTOP_DIR" ]; then
    cp "$SCRIPT_DIR/docs/pages/university-search.html" "$DESKTOP_DIR/高校信息检索.html" 2>/dev/null || true
    echo -e "${GREEN}✅ 已将 HTML 看板复制到桌面${NC}"
fi

# 创建快速访问目录
mkdir -p "$HOME/university-insight-pages"
for page in "university-search" "school-selection" "campus-recruitment" "talent-ranking" "academic-headhunter"; do
    if [ -f "$SCRIPT_DIR/docs/pages/${page}.html" ]; then
        cp "$SCRIPT_DIR/docs/pages/${page}.html" "$HOME/university-insight-pages/"
    fi
done
echo -e "${GREEN}✅ HTML 看板已安装到 ~/university-insight-pages/${NC}"

echo ""
echo "================================"
echo -e "${GREEN}🎉 安装完成！${NC}"
echo ""
echo "已注册的 Skills（5 个）："
echo "  • 高校信息检索 — 通用查询（学科/排名/就业/师资/分数线）"
echo "  • 择校分析    — 学生场景（考研难度/性价比择校/调剂建议）"
echo "  • 校招助手    — HR 专用（目标校筛选/校招策略/ROI估算）"
echo "  • 人才排名    — 人才分析（人才画像/匹配度/结果导向排名）"
echo "  • 学术猎头    — 学术人才（顶会扫描/作者画像/15渠道找人）"
echo ""
echo "HTML 数据看板（5 页）："
echo "  • ~/university-insight-pages/university-search.html    — 高校信息检索"
echo "  • ~/university-insight-pages/school-selection.html     — 择校分析"
echo "  • ~/university-insight-pages/campus-recruitment.html   — 校招助手"
echo "  • ~/university-insight-pages/talent-ranking.html       — 人才排名"
echo "  • ~/university-insight-pages/academic-headhunter.html  — 学术猎头"
echo ""
echo "💡 重启 OpenCode 后 Skills 即可使用"
echo "💡 双击 HTML 文件即可在浏览器中打开数据看板"
echo ""
echo "📊 数据更新：python scripts/update/update_all.py"
echo ""
