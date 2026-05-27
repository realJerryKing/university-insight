#!/usr/bin/env python3
"""
fix_nav.py — 修复侧边栏：加首页链接 + 确保收起按钮可用
"""

import os
import re

PAGES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "pages")

FILES = [
    "university-search.html",
    "school-selection.html",
    "campus-recruitment.html",
    "talent-ranking.html",
    "academic-headhunter.html",
]

for fname in FILES:
    path = os.path.join(PAGES, fname)
    if not os.path.exists(path):
        print(f"⚠️ {fname} not found")
        continue

    with open(path, encoding="utf-8") as f:
        html = f.read()

    # 1. sidebar-header 加链接到 index.html
    html = html.replace(
        '<div class="sidebar-header">\n    <h2>🎓 University Insight</h2>',
        '<div class="sidebar-header">\n    <a href="index.html" style="text-decoration:none;color:inherit;display:block"><h2>🎓 University Insight</h2>',
    )
    html = html.replace(
        '<div class="sidebar-header">\n      <h2>🎓 University Insight</h2>',
        '<div class="sidebar-header">\n      <a href="index.html" style="text-decoration:none;color:inherit;display:block"><h2>🎓 University Insight</h2>',
    )

    # 2. 在 nav 开头加首页链接（如果还没有的话）
    if 'href="index.html"' not in html.split('<nav')[1].split('</nav>')[0] if '<nav' in html else True:
        # 找到第一个 nav 链接，在前面插入首页
        html = re.sub(
            r'(<nav[^>]*>\s*)\n(\s*<a href=")',
            r'\1\n    <a href="index.html"><span class="icon">🏠</span>首页</a>\n\2',
            html,
        )

    # 3. 确保收起按钮的 CSS 存在且可见
    # 检查 collapse-btn 样式是否有 display:none
    if '.collapse-btn{' in html:
        # 确保没有被隐藏
        html = re.sub(
            r'(\.collapse-btn\{[^}]*?)display\s*:\s*none([^}]*\})',
            r'\1display:block\2',
            html,
        )

    # 4. 确保 toggleSidebar 函数存在
    if 'function toggleSidebar' not in html:
        toggle_func = """
function toggleSidebar() {
  const sb = document.getElementById('sidebar');
  const btn = document.getElementById('collapseBtn');
  if (sb) {
    sb.classList.toggle('collapsed');
    if (btn) btn.textContent = sb.classList.contains('collapsed') ? '▶' : '◀';
    localStorage.setItem('sidebar_collapsed', sb.classList.contains('collapsed'));
  }
}
"""
        # 在最后一个 </script> 前插入
        last = html.rfind("</script>")
        if last > 0:
            html = html[:last] + toggle_func + html[last:]

    # 5. 页面加载时恢复侧边栏状态
    if "sidebar_collapsed" not in html.split("DOMContentLoaded")[0] if "DOMContentLoaded" in html else True:
        restore = """
document.addEventListener('DOMContentLoaded', () => {
  const sb = document.getElementById('sidebar');
  const btn = document.getElementById('collapseBtn');
  if (sb && localStorage.getItem('sidebar_collapsed') === 'true') {
    sb.classList.add('collapsed');
    if (btn) btn.textContent = '▶';
  }
});"""
        last = html.rfind("</script>")
        if last > 0:
            html = html[:last] + restore + html[last:]

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  ✅ {fname}")

print("\nDone!")
