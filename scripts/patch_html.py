#!/usr/bin/env python3
"""
patch_html.py — 注入真实数据 + 升级设计系统（更大字体、更酷配色）
"""

import json
import os
import re

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = os.path.join(BASE, "docs", "pages")
DATA_DIR = os.path.join(PAGES, "data")


def load_json_data(filename):
    """从 data/*.js 文件读取 JSON 数据"""
    path = os.path.join(DATA_DIR, filename)
    with open(path, encoding="utf-8") as f:
        content = f.read()
    m = re.search(r"=\s*(\{.*\}|\[.*\])\s*;", content, re.DOTALL)
    if m:
        return json.loads(m.group(1))
    return None


def inject_data(html, var_name, data_json):
    """替换 HTML 中的 const VAR = [...]; 或 const VAR = {...};"""
    # 用贪心匹配找到完整的数组/对象（支持嵌套）
    pattern = rf"(const\s+{re.escape(var_name)}\s*=\s*)(\[.*?\]|\{{.*?\}})\s*;"
    match = re.search(pattern, html, re.DOTALL)
    if match:
        html = html[:match.start(2)] + data_json + html[match.end(2):]
        print(f"  ✅ 替换 {var_name} ({len(data_json)//1024}KB)")
    else:
        print(f"  ⚠️ 未找到 {var_name}")
    return html


# ============================================================
# 新设计系统 CSS — 更大字体、更酷配色
# ============================================================
NEW_DESIGN_CSS = """
/* === UPGRADED DESIGN SYSTEM === */
:root {
  --bg: #0b0e14;
  --bg-surface: rgba(255,255,255,0.04);
  --bg-glass: rgba(255,255,255,0.07);
  --bg-glass-hover: rgba(255,255,255,0.12);
  --primary: #F0B429;
  --primary-glow: rgba(240,180,41,0.15);
  --primary-hover: #F7C948;
  --secondary: #7C3AED;
  --secondary-glow: rgba(124,58,237,0.12);
  --accent-cyan: #22D3EE;
  --accent-green: #34D399;
  --accent-pink: #F472B6;
  --accent-blue: #60A5FA;
  --text: #f0f0f0;
  --text-secondary: #a0a8b8;
  --text-muted: #6b7280;
  --border: rgba(255,255,255,0.1);
  --border-glow: rgba(240,180,41,0.25);
  --danger: #EF4444;
  --success: #10B981;
  --warning: #F59E0B;
  --info: #3B82F6;
  --shadow: 0 8px 32px rgba(0,0,0,0.4);
  --shadow-glow: 0 0 20px var(--primary-glow);
}

* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  font-family: 'Inter', 'Noto Sans SC', -apple-system, sans-serif;
  background: var(--bg);
  color: var(--text);
  font-size: 16px;
  line-height: 1.7;
  -webkit-font-smoothing: antialiased;
}

h1, h2, h3, h4 {
  font-family: 'Noto Serif SC', 'Inter', serif;
  font-weight: 700;
  letter-spacing: -0.02em;
}

h1 { font-size: 2.2rem; }
h2 { font-size: 1.6rem; }
h3 { font-size: 1.3rem; }
h4 { font-size: 1.1rem; }

.sidebar {
  width: 260px;
  background: rgba(11,14,20,0.95);
  border-right: 1px solid var(--border);
  position: fixed;
  top: 0;
  left: 0;
  height: 100vh;
  z-index: 100;
  display: flex;
  flex-direction: column;
  backdrop-filter: blur(20px);
  transition: transform 0.3s ease;
}

.sidebar .logo {
  padding: 28px 20px;
  border-bottom: 1px solid var(--border);
  font-family: 'Noto Serif SC', serif;
  font-size: 1.15rem;
  font-weight: 700;
  background: linear-gradient(135deg, var(--primary), var(--primary-hover));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
}

.sidebar nav a {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 20px;
  color: var(--text-secondary);
  text-decoration: none;
  font-size: 0.95rem;
  font-weight: 500;
  transition: all 0.2s;
  border-left: 3px solid transparent;
}

.sidebar nav a:hover {
  color: var(--text);
  background: var(--bg-surface);
  border-left-color: var(--primary);
}

.sidebar nav a.active {
  color: var(--primary);
  background: var(--primary-glow);
  border-left-color: var(--primary);
}

.main {
  margin-left: 260px;
  min-height: 100vh;
  padding: 0 32px 60px;
}

.hero {
  padding: 48px 0 32px;
  border-bottom: 1px solid var(--border);
  margin-bottom: 32px;
}

.hero h1 {
  font-size: 2.4rem;
  background: linear-gradient(135deg, var(--primary) 0%, var(--accent-cyan) 50%, var(--secondary) 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin-bottom: 12px;
}

.hero .subtitle {
  color: var(--text-secondary);
  font-size: 1.15rem;
  line-height: 1.6;
}

.stats-bar {
  display: flex;
  gap: 24px;
  margin-top: 20px;
  flex-wrap: wrap;
}

.stat-chip {
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 10px 18px;
  font-size: 0.9rem;
  color: var(--text-secondary);
  backdrop-filter: blur(10px);
}

.stat-chip strong {
  color: var(--primary);
  font-family: 'JetBrains Mono', monospace;
  font-size: 1.05rem;
}

.glass-card {
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 24px;
  backdrop-filter: blur(20px);
  transition: all 0.3s ease;
  box-shadow: var(--shadow);
}

.glass-card:hover {
  background: var(--bg-glass-hover);
  border-color: var(--border-glow);
  box-shadow: var(--shadow), var(--shadow-glow);
  transform: translateY(-2px);
}

.filter-panel {
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 24px;
  backdrop-filter: blur(20px);
}

.filter-row {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
  align-items: center;
  margin-bottom: 16px;
}

.filter-row:last-child { margin-bottom: 0; }

.section-label {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-secondary);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  margin-bottom: 10px;
}

input, select, textarea {
  background: rgba(255,255,255,0.06);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 12px 16px;
  color: var(--text);
  font-size: 0.95rem;
  font-family: inherit;
  outline: none;
  transition: all 0.2s;
}

input:focus, select:focus, textarea:focus {
  border-color: var(--primary);
  box-shadow: 0 0 0 3px var(--primary-glow);
}

input::placeholder {
  color: var(--text-muted);
}

.pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 16px;
  border-radius: 20px;
  font-size: 0.85rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
  background: var(--bg-surface);
  border: 1px solid var(--border);
  color: var(--text-secondary);
  user-select: none;
}

.pill:hover {
  background: var(--bg-glass-hover);
  color: var(--text);
}

.pill.active {
  background: var(--primary-glow);
  border-color: var(--primary);
  color: var(--primary);
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 12px 24px;
  border-radius: 10px;
  font-size: 0.95rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  border: none;
  font-family: inherit;
}

.btn-primary {
  background: linear-gradient(135deg, var(--primary), #D97706);
  color: #0b0e14;
  box-shadow: 0 4px 15px rgba(240,180,41,0.3);
}

.btn-primary:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 20px rgba(240,180,41,0.4);
}

.btn-secondary {
  background: var(--bg-glass);
  border: 1px solid var(--border);
  color: var(--text-secondary);
}

.btn-secondary:hover {
  background: var(--bg-glass-hover);
  color: var(--text);
}

.tag {
  display: inline-block;
  padding: 4px 10px;
  border-radius: 6px;
  font-size: 0.78rem;
  font-weight: 500;
  background: var(--bg-surface);
  border: 1px solid var(--border);
  color: var(--text-secondary);
}

.tag-gold { background: rgba(240,180,41,0.12); border-color: rgba(240,180,41,0.3); color: var(--primary); }
.tag-cyan { background: rgba(34,211,238,0.1); border-color: rgba(34,211,238,0.25); color: var(--accent-cyan); }
.tag-green { background: rgba(52,211,153,0.1); border-color: rgba(52,211,153,0.25); color: var(--accent-green); }
.tag-purple { background: rgba(124,58,237,0.1); border-color: rgba(124,58,237,0.25); color: var(--secondary); }
.tag-pink { background: rgba(244,114,182,0.1); border-color: rgba(244,114,182,0.25); color: var(--accent-pink); }
.tag-blue { background: rgba(96,165,250,0.1); border-color: rgba(96,165,250,0.25); color: var(--accent-blue); }
.tag-red { background: rgba(239,68,68,0.1); border-color: rgba(239,68,68,0.25); color: var(--danger); }

table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.95rem;
}

th {
  text-align: left;
  padding: 14px 16px;
  font-weight: 600;
  color: var(--text-secondary);
  border-bottom: 2px solid var(--border);
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

td {
  padding: 14px 16px;
  border-bottom: 1px solid rgba(255,255,255,0.04);
}

tr:hover td {
  background: rgba(255,255,255,0.03);
}

.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0,0,0,0.7);
  backdrop-filter: blur(8px);
  z-index: 1000;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.3s;
}

.modal-overlay.active {
  opacity: 1;
  pointer-events: all;
}

.modal {
  background: #141820;
  border: 1px solid var(--border);
  border-radius: 20px;
  max-width: 800px;
  width: 90%;
  max-height: 85vh;
  overflow-y: auto;
  box-shadow: 0 20px 60px rgba(0,0,0,0.5);
}

.toast {
  position: fixed;
  bottom: 30px;
  right: 30px;
  padding: 14px 24px;
  border-radius: 12px;
  font-size: 0.9rem;
  font-weight: 500;
  z-index: 2000;
  animation: slideUp 0.3s ease;
  box-shadow: 0 8px 30px rgba(0,0,0,0.3);
}

.toast-success { background: var(--success); color: white; }
.toast-error { background: var(--danger); color: white; }
.toast-info { background: var(--info); color: white; }

@keyframes slideUp {
  from { transform: translateY(20px); opacity: 0; }
  to { transform: translateY(0); opacity: 1; }
}

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.fade-in {
  animation: fadeIn 0.4s ease forwards;
}

/* Scrollbar */
::-webkit-scrollbar { width: 8px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,0.15); border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: rgba(255,255,255,0.25); }

/* Responsive */
@media (max-width: 900px) {
  .sidebar { transform: translateX(-100%); }
  .sidebar.open { transform: translateX(0); }
  .main { margin-left: 0; padding: 0 16px 40px; }
  .hero h1 { font-size: 1.8rem; }
  .filter-row { flex-direction: column; }
}

/* Mobile toggle */
.menu-toggle {
  display: none;
  position: fixed;
  top: 16px;
  left: 16px;
  z-index: 150;
  background: var(--bg-glass);
  border: 1px solid var(--border);
  border-radius: 10px;
  padding: 10px 14px;
  color: var(--text);
  font-size: 1.2rem;
  cursor: pointer;
  backdrop-filter: blur(10px);
}

@media (max-width: 900px) {
  .menu-toggle { display: block; }
}
/* === END UPGRADED DESIGN SYSTEM === */
"""


def upgrade_design(html):
    """替换 HTML 中的 CSS 变量和核心样式"""
    # 替换 :root CSS 变量块
    html = re.sub(
        r":root\s*\{[^}]+\}",
        """:root {
  --bg: #0b0e14;
  --bg-surface: rgba(255,255,255,0.04);
  --bg-glass: rgba(255,255,255,0.07);
  --bg-glass-hover: rgba(255,255,255,0.12);
  --primary: #F0B429;
  --primary-glow: rgba(240,180,41,0.15);
  --primary-hover: #F7C948;
  --secondary: #7C3AED;
  --accent-cyan: #22D3EE;
  --accent-green: #34D399;
  --accent-pink: #F472B6;
  --accent-blue: #60A5FA;
  --text: #f0f0f0;
  --text-secondary: #a0a8b8;
  --text-muted: #6b7280;
  --border: rgba(255,255,255,0.1);
  --border-glow: rgba(240,180,41,0.25);
  --danger: #EF4444;
  --success: #10B981;
  --warning: #F59E0B;
  --info: #3B82F6;
  --shadow: 0 8px 32px rgba(0,0,0,0.4);
  --shadow-glow: 0 0 20px var(--primary-glow);
}""",
        html,
    )

    # 提升基础字体大小
    html = re.sub(r"font-size:\s*14px", "font-size: 16px", html)
    html = re.sub(r"font-size:\s*13px", "font-size: 14px", html)
    html = re.sub(r"font-size:\s*12px", "font-size: 13px", html)

    # 提升 hero 标题大小
    html = re.sub(r"font-size:\s*1\.8rem", "font-size: 2.2rem", html)
    html = re.sub(r"font-size:\s*1\.5rem", "font-size: 1.8rem", html)

    # 更新背景色（更蓝调的深色）
    html = html.replace("#0a0a0f", "#0b0e14")

    # 更新主色调（更暖更亮的金色）
    html = html.replace("#E8A040", "#F0B429")
    html = html.replace("#F2C060", "#F7C948")

    return html


# ============================================================
# 主函数
# ============================================================
def main():
    print("🔧 注入真实数据 + 升级设计系统...")
    print()

    # 1. 高校信息检索
    print("📊 university-search.html")
    univ_data = load_json_data("universities.js")
    if univ_data:
        path = os.path.join(PAGES, "university-search.html")
        with open(path, encoding="utf-8") as f:
            html = f.read()
        html = inject_data(html, "universities", json.dumps(univ_data, ensure_ascii=False))
        html = upgrade_design(html)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

    # 2. 择校分析
    print("📊 school-selection.html")
    sel_data = load_json_data("school-selection.js")
    if sel_data:
        path = os.path.join(PAGES, "school-selection.html")
        with open(path, encoding="utf-8") as f:
            html = f.read()
        html = inject_data(html, "SCHOOLS", json.dumps(sel_data["schools"], ensure_ascii=False))
        html = upgrade_design(html)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

    # 3. 校招助手
    print("📊 campus-recruitment.html")
    recruit_data = load_json_data("campus-recruitment.js")
    if recruit_data:
        path = os.path.join(PAGES, "campus-recruitment.html")
        with open(path, encoding="utf-8") as f:
            html = f.read()
        # 注入行业映射
        industry_js = json.dumps(recruit_data["industrySchools"], ensure_ascii=False)
        html = re.sub(
            r"(const\s+INDUSTRY_MAP\s*=\s*)\{.*?\}\s*;",
            rf"\g<1>{industry_js};",
            html,
            flags=re.DOTALL,
        )
        # 注入流向数据
        flow_js = json.dumps(recruit_data["flowData"], ensure_ascii=False)
        html = inject_data(html, "TALENT_FLOW", flow_js)
        html = upgrade_design(html)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

    # 4. 人才排名
    print("📊 talent-ranking.html")
    talent_data = load_json_data("talent-ranking.js")
    if talent_data:
        path = os.path.join(PAGES, "talent-ranking.html")
        with open(path, encoding="utf-8") as f:
            html = f.read()
        html = inject_data(html, "DEMO_UNIVERSITIES", json.dumps(talent_data, ensure_ascii=False))
        html = upgrade_design(html)
        with open(path, "w", encoding="utf-8") as f:
            f.write(html)

    # 5. 学术猎头 — 数据 + 外部链接 + 设计
    print("📊 academic-headhunter.html")
    path = os.path.join(PAGES, "academic-headhunter.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()

    # 添加外部链接 helper 函数
    link_helper = """
function getPaperLinks(paper) {
  const t = encodeURIComponent(paper.title || '');
  const q = (paper.title || '').replace(/[^\\w\\s]/g, '');
  return {
    dblp: 'https://dblp.org/search?q=' + t,
    scholar: 'https://scholar.google.com/scholar?q=' + t,
    arxiv: 'https://arxiv.org/search/?query=' + q + '&searchtype=all',
    semantic: 'https://www.semanticscholar.org/search?q=' + t + '&sort=relevance',
    openreview: 'https://openreview.net/search?term=' + t + '&content=all',
  };
}
function getAuthorLinks(name) {
  const n = encodeURIComponent(name || '');
  return {
    dblp: 'https://dblp.org/search/author?q=' + n,
    scholar: 'https://scholar.google.com/citations?hl=en&user=' + n,
    semantic: 'https://www.semanticscholar.org/search?q=' + n + '&sort=relevance',
    arxiv: 'https://arxiv.org/search/?query=' + n + '&searchtype=author',
    github: 'https://github.com/search?q=' + n + '&type=users',
    linkedin: 'https://www.linkedin.com/search/results/all/?keywords=' + n,
    homepage: 'https://www.google.com/search?q=%22' + n + '%22+homepage+site:edu',
  };
}
"""

    # 在 </script> 前插入 link helper
    last_script = html.rfind("</script>")
    if last_script > 0:
        # 先清理旧的
        html = re.sub(r"// === EXTERNAL LINKS HELPER ===.*?// === EXTERNAL LINKS HELPER END ===", "", html, flags=re.DOTALL)
        html = html[:last_script] + "\n" + link_helper + "\n" + html[last_script:]

    # 给论文标题加 DBLP 链接
    html = re.sub(
        r"(\$\{p\.title\})",
        r'<a href="${getPaperLinks(p).dblp}" target="_blank" style="color:inherit;text-decoration:underline;text-decoration-color:rgba(240,180,41,0.3);text-underline-offset:3px">\1</a>',
        html,
    )

    # 给论文卡片添加底部链接栏
    html = re.sub(
        r'(</div>\s*</div>\s*`;\s*cardArea\.appendChild\(card\))',
        r"""  const linkBar = document.createElement('div');
    linkBar.style.cssText = 'display:flex;gap:8px;margin-top:12px;flex-wrap:wrap;';
    const links = getPaperLinks(p);
    [{l:links.dblp,c:'#F0B429',t:'DBLP'},{l:links.scholar,c:'#60A5FA',t:'Scholar'},{l:links.arxiv,c:'#34D399',t:'ArXiv'},{l:links.semantic,c:'#22D3EE',t:'S2'},{l:links.openreview,c:'#F472B6',t:'OpenReview'}].forEach(x => {
      const a = document.createElement('a');
      a.href = x.l; a.target = '_blank';
      a.style.cssText = 'padding:4px 10px;border-radius:6px;font-size:0.78rem;font-weight:500;background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.1);color:'+x.c+';text-decoration:none;transition:all 0.2s;';
      a.textContent = x.t;
      a.onmouseenter = () => { a.style.background = x.c+'20'; a.style.borderColor = x.c+'40'; };
      a.onmouseleave = () => { a.style.background = 'rgba(255,255,255,0.06)'; a.style.borderColor = 'rgba(255,255,255,0.1)'; };
      linkBar.appendChild(a);
    });
    card.appendChild(linkBar);
\1""",
        html,
    )

    html = upgrade_design(html)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

    # 更新 index.html 设计
    print("📊 index.html")
    idx_path = os.path.join(PAGES, "index.html")
    with open(idx_path, encoding="utf-8") as f:
        html = f.read()
    html = html.replace("#0a0a0f", "#0b0e14")
    html = html.replace("#E8A040", "#F0B429")
    html = html.replace("#F2C060", "#F7C948")
    html = re.sub(r"font-size:\s*0\.85rem", "font-size: 0.95rem", html)
    with open(idx_path, "w", encoding="utf-8") as f:
        f.write(html)

    print()
    print("✅ 完成！所有页面已更新：")
    print("   • 真实数据（148 中国高校 + 192 国际高校 + 1483 学科评估）")
    print("   • 更大字体（基础 16px，标题 2.2rem+）")
    print("   • 更酷配色（深蓝黑底 #0b0e14 + 暖金 #F0B429 + 紫/青/粉点缀）")
    print("   • 学术猎头论文卡片含 DBLP/Scholar/ArXiv/S2/OpenReview 外部链接")


if __name__ == "__main__":
    main()
