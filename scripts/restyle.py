#!/usr/bin/env python3
"""
restyle.py — 全局重写 CSS：修复侧边栏 + 全新优雅配色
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

# ============================================================
# 全新 CSS — 优雅深色 + 银蓝配色 + 正确的侧边栏
# ============================================================
NEW_CSS = """
:root {
  --bg: #0f1117;
  --bg-surface: rgba(255,255,255,0.03);
  --bg-glass: rgba(255,255,255,0.05);
  --bg-glass-hover: rgba(255,255,255,0.09);
  --primary: #8B9DC3;
  --primary-glow: rgba(139,157,195,0.12);
  --primary-hover: #A8B8D8;
  --secondary: #6B7FA0;
  --accent-cyan: #5BCFCF;
  --accent-green: #6DD4A0;
  --accent-rose: #D4849A;
  --accent-blue: #7EB0E0;
  --accent-amber: #D4B06D;
  --text: #e2e4e8;
  --text-secondary: #8b90a0;
  --text-muted: #555a6a;
  --border: rgba(255,255,255,0.08);
  --border-hover: rgba(255,255,255,0.15);
  --danger: #E05555;
  --success: #4CAF7A;
  --warning: #D4A03D;
  --info: #5B9BD5;
  --shadow: 0 4px 24px rgba(0,0,0,0.35);
  --shadow-glow: 0 0 16px var(--primary-glow);
  --font-body: 'Inter','Noto Sans SC',-apple-system,system-ui,sans-serif;
  --font-heading: 'Noto Serif SC','Inter',Georgia,serif;
  --font-mono: 'JetBrains Mono','Fira Code',monospace;
  --glass: rgba(255,255,255,0.05);
  --surface: rgba(255,255,255,0.03);
  --sidebar-w: 250px;
  --transition: 0.25s cubic-bezier(0.4,0,0.2,1);
}

html{font-size:16px;scroll-behavior:smooth}
body{font-family:var(--font-body);background:var(--bg);color:var(--text);min-height:100vh;overflow-x:hidden;line-height:1.7;-webkit-font-smoothing:antialiased}
a{color:var(--primary);text-decoration:none}
button{font-family:inherit;cursor:pointer;border:none;outline:none}
input,select,textarea{font-family:inherit;outline:none}

::-webkit-scrollbar{width:6px}
::-webkit-scrollbar-track{background:transparent}
::-webkit-scrollbar-thumb{background:rgba(255,255,255,0.12);border-radius:3px}
::-webkit-scrollbar-thumb:hover{background:rgba(255,255,255,0.2)}

/* === SIDEBAR === */
.sidebar{
  position:fixed;left:0;top:0;bottom:0;width:var(--sidebar-w);
  background:rgba(15,17,23,0.97);border-right:1px solid var(--border);
  display:flex;flex-direction:column;z-index:100;
  transition:transform var(--transition),box-shadow var(--transition);
  backdrop-filter:blur(20px);
}
.sidebar.collapsed{transform:translateX(-100%);box-shadow:none}
.sidebar:not(.collapsed){box-shadow:4px 0 30px rgba(0,0,0,0.3)}

.sidebar-header{
  padding:24px 20px 16px;border-bottom:1px solid var(--border);
}
.sidebar-header h2{
  font-family:var(--font-heading);font-size:1.15rem;
  background:linear-gradient(135deg,var(--primary),var(--accent-cyan));
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
}
.sidebar-header p{font-size:0.72rem;color:var(--text-muted);margin-top:4px}

.sidebar-nav{flex:1;padding:10px 0;overflow-y:auto}
.sidebar-nav a{
  display:flex;align-items:center;gap:10px;padding:11px 20px;
  color:var(--text-secondary);font-size:0.88rem;font-weight:500;
  transition:all var(--transition);border-left:3px solid transparent;
}
.sidebar-nav a:hover{color:var(--text);background:var(--surface);border-left-color:var(--border-hover)}
.sidebar-nav a.active{color:var(--primary);background:var(--primary-glow);border-left-color:var(--primary)}
.sidebar-nav a .icon{font-size:1.05rem;width:22px;text-align:center}

.sidebar-footer{
  padding:14px 20px;border-top:1px solid var(--border);
  font-size:0.65rem;color:var(--text-muted);line-height:1.5;
}

/* === COLLAPSE BUTTON === */
.collapse-btn{
  position:fixed;top:50%;z-index:101;
  width:24px;height:56px;
  background:var(--bg-glass);border:1px solid var(--border);
  border-radius:0 8px 8px 0;
  color:var(--text-muted);font-size:0.7rem;
  display:flex;align-items:center;justify-content:center;
  transition:all var(--transition);
  backdrop-filter:blur(10px);
  transform:translateY(-50%);
  left:var(--sidebar-w);
}
.collapse-btn:hover{color:var(--primary);border-color:var(--primary);background:var(--primary-glow)}
.sidebar.collapsed ~ .collapse-btn{left:0}

/* === MAIN === */
.main{
  margin-left:var(--sidebar-w);min-height:100vh;
  padding:0 32px 60px;
  transition:margin-left var(--transition);
}
.sidebar.collapsed ~ .main{margin-left:0}

/* === HERO === */
.hero{padding:44px 0 28px;border-bottom:1px solid var(--border);margin-bottom:28px}
.hero h1{
  font-family:var(--font-heading);font-size:2rem;
  background:linear-gradient(135deg,var(--text) 0%,var(--primary) 50%,var(--accent-cyan) 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;
  margin-bottom:10px;
}
.hero .subtitle{color:var(--text-secondary);font-size:1.05rem}
.stats-bar{display:flex;gap:20px;margin-top:18px;flex-wrap:wrap}
.stat-item{
  background:var(--bg-glass);border:1px solid var(--border);
  border-radius:12px;padding:14px 22px;text-align:center;min-width:100px;
  transition:all var(--transition);
}
.stat-item:hover{border-color:var(--border-hover);transform:translateY(-2px)}
.stat-item .num{
  font-family:var(--font-mono);font-size:1.5rem;font-weight:700;color:var(--primary);
}
.stat-item .label{font-size:0.78rem;color:var(--text-muted);margin-top:4px}

/* === GLASS CARDS === */
.glass-card{
  background:var(--bg-glass);border:1px solid var(--border);
  border-radius:14px;padding:22px;backdrop-filter:blur(16px);
  transition:all var(--transition);box-shadow:var(--shadow);
}
.glass-card:hover{
  background:var(--bg-glass-hover);border-color:var(--border-hover);
  box-shadow:var(--shadow),var(--shadow-glow);transform:translateY(-2px);
}

/* === FILTER PANEL === */
.filter-panel{
  background:var(--bg-glass);border:1px solid var(--border);
  border-radius:14px;padding:22px;margin-bottom:22px;backdrop-filter:blur(16px);
}
.filter-toggle{
  display:flex;align-items:center;justify-content:space-between;
  cursor:pointer;user-select:none;
}
.filter-toggle h3{font-size:0.95rem;color:var(--text);font-weight:600}
.filter-toggle .arrow{
  transition:transform var(--transition);color:var(--text-muted);font-size:0.8rem;
}
.filter-toggle .arrow.open{transform:rotate(180deg)}
.filter-body{margin-top:16px}
.filter-row{display:flex;gap:12px;flex-wrap:wrap;align-items:center;margin-bottom:14px}
.filter-row:last-child{margin-bottom:0}
.filter-group{display:flex;flex-direction:column;gap:6px}
.filter-group label{font-size:0.78rem;font-weight:600;color:var(--text-secondary);text-transform:uppercase;letter-spacing:0.06em}
.search-input{flex:1;min-width:200px}
.search-input input{width:100%}

/* === INPUTS === */
input,select,textarea{
  background:rgba(255,255,255,0.04);border:1px solid var(--border);
  border-radius:8px;padding:10px 14px;color:var(--text);
  font-size:0.9rem;transition:all var(--transition);
}
input:focus,select:focus,textarea:focus{
  border-color:var(--primary);box-shadow:0 0 0 3px var(--primary-glow);
}
input::placeholder{color:var(--text-muted)}
select option{background:var(--bg);color:var(--text)}

/* === PILLS === */
.pill{
  display:inline-flex;align-items:center;gap:5px;
  padding:7px 14px;border-radius:18px;font-size:0.82rem;font-weight:500;
  cursor:pointer;transition:all var(--transition);
  background:var(--bg-surface);border:1px solid var(--border);color:var(--text-secondary);
  user-select:none;
}
.pill:hover{background:var(--bg-glass-hover);color:var(--text)}
.pill.active{background:var(--primary-glow);border-color:var(--primary);color:var(--primary)}
.pill-grid{display:flex;flex-wrap:wrap;gap:8px}

/* === BUTTONS === */
.btn{
  display:inline-flex;align-items:center;gap:8px;
  padding:10px 20px;border-radius:8px;font-size:0.9rem;font-weight:600;
  cursor:pointer;transition:all var(--transition);border:none;font-family:inherit;
}
.btn-primary{
  background:linear-gradient(135deg,var(--primary),var(--secondary));
  color:var(--bg);box-shadow:0 3px 12px rgba(139,157,195,0.2);
}
.btn-primary:hover{transform:translateY(-1px);box-shadow:0 5px 18px rgba(139,157,195,0.3)}
.btn-secondary{
  background:var(--bg-glass);border:1px solid var(--border);color:var(--text-secondary);
}
.btn-secondary:hover{background:var(--bg-glass-hover);color:var(--text)}
.btn-sm{padding:6px 12px;font-size:0.8rem;border-radius:6px}

/* === TAGS === */
.tag{
  display:inline-block;padding:3px 9px;border-radius:5px;
  font-size:0.75rem;font-weight:500;
  background:var(--bg-surface);border:1px solid var(--border);color:var(--text-secondary);
}
.tag-gold{background:rgba(212,176,109,0.1);border-color:rgba(212,176,109,0.25);color:var(--accent-amber)}
.tag-cyan{background:rgba(91,207,207,0.08);border-color:rgba(91,207,207,0.2);color:var(--accent-cyan)}
.tag-green{background:rgba(109,212,160,0.08);border-color:rgba(109,212,160,0.2);color:var(--accent-green)}
.tag-rose{background:rgba(212,132,154,0.08);border-color:rgba(212,132,154,0.2);color:var(--accent-rose)}
.tag-blue{background:rgba(126,176,224,0.08);border-color:rgba(126,176,224,0.2);color:var(--accent-blue)}
.tag-purple{background:rgba(139,157,195,0.08);border-color:rgba(139,157,195,0.2);color:var(--primary)}
.tag-red{background:rgba(224,85,85,0.08);border-color:rgba(224,85,85,0.2);color:var(--danger)}

/* === TABLES === */
table{width:100%;border-collapse:collapse;font-size:0.9rem}
th{
  text-align:left;padding:12px 14px;font-weight:600;color:var(--text-secondary);
  border-bottom:2px solid var(--border);font-size:0.8rem;
  text-transform:uppercase;letter-spacing:0.04em;
}
td{padding:12px 14px;border-bottom:1px solid rgba(255,255,255,0.03)}
tr:hover td{background:rgba(255,255,255,0.02)}

/* === MODAL === */
.modal-overlay{
  position:fixed;inset:0;background:rgba(0,0,0,0.65);backdrop-filter:blur(6px);
  z-index:1000;display:flex;align-items:center;justify-content:center;
  opacity:0;pointer-events:none;transition:opacity 0.25s;
}
.modal-overlay.active{opacity:1;pointer-events:all}
.modal{
  background:#181c25;border:1px solid var(--border);border-radius:16px;
  max-width:800px;width:92%;max-height:85vh;overflow-y:auto;
  box-shadow:0 16px 50px rgba(0,0,0,0.5);
}
.modal-header{
  padding:20px 24px;border-bottom:1px solid var(--border);
  display:flex;justify-content:space-between;align-items:center;
}
.modal-header h2{font-size:1.2rem;font-weight:700}
.modal-body{padding:24px}
.modal-close{
  background:none;border:none;color:var(--text-muted);font-size:1.3rem;
  cursor:pointer;padding:4px 8px;border-radius:6px;transition:all var(--transition);
}
.modal-close:hover{color:var(--text);background:var(--surface)}

/* === TABS === */
.tabs{display:flex;gap:4px;margin-bottom:20px;border-bottom:1px solid var(--border);padding-bottom:0}
.tab{
  padding:10px 18px;font-size:0.88rem;font-weight:500;color:var(--text-muted);
  cursor:pointer;border-bottom:2px solid transparent;transition:all var(--transition);
  background:none;border-top:none;border-left:none;border-right:none;
}
.tab:hover{color:var(--text)}
.tab.active{color:var(--primary);border-bottom-color:var(--primary)}

/* === VIEW TOGGLE === */
.view-toggle{
  display:flex;background:var(--glass);border:1px solid var(--border);
  border-radius:8px;overflow:hidden;
}
.view-toggle button{
  padding:8px 16px;font-size:0.82rem;color:var(--text-muted);
  background:none;border:none;transition:all var(--transition);
}
.view-toggle button.active{background:var(--primary-glow);color:var(--primary)}
.view-toggle button:hover:not(.active){color:var(--text)}

/* === TOOLBAR === */
.toolbar{
  display:flex;justify-content:space-between;align-items:center;
  margin-bottom:18px;flex-wrap:wrap;gap:10px;
}
.result-count{font-size:0.85rem;color:var(--text-muted)}
.result-count strong{color:var(--primary);font-family:var(--font-mono)}

/* === TOAST === */
.toast{
  position:fixed;bottom:28px;right:28px;padding:12px 22px;border-radius:10px;
  font-size:0.88rem;font-weight:500;z-index:2000;
  animation:slideUp 0.3s ease;box-shadow:0 6px 24px rgba(0,0,0,0.3);
}
.toast-success{background:var(--success);color:white}
.toast-error{background:var(--danger);color:white}
.toast-info{background:var(--info);color:white}

/* === ANIMATIONS === */
@keyframes slideUp{from{transform:translateY(16px);opacity:0}to{transform:translateY(0);opacity:1}}
@keyframes fadeIn{from{opacity:0;transform:translateY(8px)}to{opacity:1;transform:translateY(0)}}
.fade-in{animation:fadeIn 0.35s ease forwards}

/* === SORT BAR === */
.sort-bar{
  display:flex;gap:8px;align-items:center;padding:8px 0;flex-wrap:wrap;
}
.sort-bar select{padding:6px 10px;font-size:0.82rem;border-radius:6px}

/* === GAUGE / PROGRESS === */
.gauge-bar{
  width:100%;height:6px;background:var(--bg-surface);border-radius:3px;overflow:hidden;
}
.gauge-fill{
  height:100%;border-radius:3px;transition:width 0.5s ease;
}

/* === BADGE === */
.badge{
  display:inline-flex;align-items:center;justify-content:center;
  min-width:20px;height:20px;padding:0 6px;border-radius:10px;
  font-size:0.7rem;font-weight:700;
}

/* === RESPONSIVE === */
@media(max-width:900px){
  .sidebar{transform:translateX(-100%)}
  .sidebar.mobile-open{transform:translateX(0)}
  .main{margin-left:0;padding:0 16px 40px}
  .hero h1{font-size:1.6rem}
  .filter-row{flex-direction:column}
  .collapse-btn{display:none}
  .mobile-menu-btn{display:block!important}
  .stats-bar{gap:10px}
  .stat-item{padding:10px 14px;min-width:70px}
  .stat-item .num{font-size:1.2rem}
}
.mobile-menu-btn{
  display:none;position:fixed;top:14px;left:14px;z-index:150;
  background:var(--bg-glass);border:1px solid var(--border);
  border-radius:8px;padding:8px 12px;color:var(--text);
  font-size:1.1rem;cursor:pointer;backdrop-filter:blur(10px);
}

/* === PRINT === */
@media print{
  .sidebar,.collapse-btn,.mobile-menu-btn,.filter-panel,.toolbar,.modal-overlay{display:none!important}
  .main{margin-left:0!important;padding:0!important}
  .glass-card{break-inside:avoid}
}
"""


def restyle_file(fname):
    path = os.path.join(PAGES, fname)
    with open(path, encoding="utf-8") as f:
        html = f.read()

    # 1. 替换整个 <style>...</style> 块
    html = re.sub(
        r"<style>.*?</style>",
        f"<style>\n{NEW_CSS}\n</style>",
        html,
        flags=re.DOTALL,
        count=1,
    )

    # 2. 确保 sidebar HTML 结构正确（收起按钮在 sidebar 之后、main 之前）
    # 检查 collapse-btn 是否在正确位置
    if '<button class="collapse-btn"' not in html:
        # 在 <aside ... </aside> 之后插入
        html = re.sub(
            r'(</aside>\s*)',
            r'\1\n<button class="collapse-btn" id="collapseBtn" onclick="toggleSidebar()" aria-label="收起侧栏">◀</button>\n',
            html,
        )

    # 3. 确保 toggleSidebar 函数存在且正确
    if 'function toggleSidebar' not in html:
        toggle = """
function toggleSidebar() {
  const sb = document.getElementById('sidebar');
  const btn = document.getElementById('collapseBtn');
  if (!sb) return;
  sb.classList.toggle('collapsed');
  if (btn) btn.textContent = sb.classList.contains('collapsed') ? '▶' : '◀';
  try { localStorage.setItem('sidebar_collapsed', sb.classList.contains('collapsed')); } catch(e) {}
}
"""
        last = html.rfind("</script>")
        if last > 0:
            html = html[:last] + toggle + html[last:]

    # 4. 确保页面加载时恢复状态
    if 'sidebar_collapsed' not in html or 'DOMContentLoaded' not in html:
        restore = """
document.addEventListener('DOMContentLoaded', function() {
  try {
    if (localStorage.getItem('sidebar_collapsed') === 'true') {
      const sb = document.getElementById('sidebar');
      const btn = document.getElementById('collapseBtn');
      if (sb && !sb.classList.contains('collapsed')) {
        sb.classList.add('collapsed');
        if (btn) btn.textContent = '▶';
      }
    }
  } catch(e) {}
});
"""
        last = html.rfind("</script>")
        if last > 0:
            html = html[:last] + restore + html[last:]

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"  ✅ {fname}")


def main():
    print("🎨 重写设计系统 + 修复侧边栏...")
    for f in FILES:
        restyle_file(f)

    # index.html 单独处理
    idx = os.path.join(PAGES, "index.html")
    with open(idx, encoding="utf-8") as f:
        html = f.read()
    html = html.replace("#0a0a0f", "#0f1117")
    html = html.replace("#E8A040", "#8B9DC3")
    html = html.replace("#F2C060", "#A8B8D8")
    html = html.replace("#F0B429", "#8B9DC3")
    html = html.replace("#F7C948", "#A8B8D8")
    with open(idx, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✅ index.html")

    print("\n✅ 完成！")
    print("   配色：深蓝黑底 #0f1117 + 银蓝主色 #8B9DC3 + 青/绿/粉点缀")
    print("   侧边栏：收起/展开按钮已修复，状态保存到 localStorage")


if __name__ == "__main__":
    main()
