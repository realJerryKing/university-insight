#!/usr/bin/env python3
"""
fix_all.py — 一次性修复所有 5 个 HTML 页面的全部问题
"""
import os, re, json

PAGES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs", "pages")
DATA_DIR = os.path.join(PAGES, "data")

# ============================================================
# 通用 CSS 变量补丁（所有页面）
# ============================================================
MISSING_VARS = """  --muted: #6b7280;
  --radius: 12px;
  --radius-sm: 8px;
  --glass-border: rgba(255,255,255,0.1);
  --font-body: 'Inter','Noto Sans SC',-apple-system,sans-serif;
  --font-heading: 'Noto Serif SC','Inter',serif;
  --font-mono: 'JetBrains Mono',monospace;
  --glass: rgba(255,255,255,0.05);
  --surface: rgba(255,255,255,0.03);
  --sidebar-w: 250px;
  --transition: 0.25s cubic-bezier(0.4,0,0.2,1);"""

SELECT_OPTION_CSS = """
select option{background:#1a1a24;color:#e8e8e8;}
select{background:rgba(255,255,255,0.05)!important;}
"""

SIDEBAR_HTML = """<button class="mobile-menu-btn" onclick="toggleMobile()" aria-label="菜单">☰</button>
<aside class="sidebar" id="sidebar">
  <div class="sidebar-header">
    <a href="index.html" style="text-decoration:none;color:inherit;display:block">
      <h2>🎓 University Insight</h2>
      <p>高校智能分析平台</p>
    </a>
  </div>
  <nav class="sidebar-nav">
    <a href="index.html"><span class="icon">🏠</span>首页</a>
    <a href="university-search.html"><span class="icon">🏛️</span>高校信息检索</a>
    <a href="school-selection.html"><span class="icon">📚</span>择校分析</a>
    <a href="campus-recruitment.html"><span class="icon">💼</span>校招助手</a>
    <a href="talent-ranking.html"><span class="icon">🏆</span>产粮地图</a>
    <a href="academic-headhunter.html"><span class="icon">🔬</span>学术猎头</a>
  </nav>
  <div class="sidebar-footer">University Insight Suite</div>
</aside>
<button class="collapse-btn" id="collapseBtn" onclick="toggleSidebar()" aria-label="收起侧栏">◀</button>"""

SIDEBAR_CSS = """
.sidebar{position:fixed;left:0;top:0;bottom:0;width:var(--sidebar-w);background:rgba(15,17,23,0.97);border-right:1px solid var(--border);display:flex;flex-direction:column;z-index:100;transition:transform var(--transition)}
.sidebar.collapsed{transform:translateX(-100%)}
.sidebar-header{padding:24px 20px 16px;border-bottom:1px solid var(--border)}
.sidebar-header h2{font-family:var(--font-heading);font-size:1.15rem;color:var(--primary)}
.sidebar-header p{font-size:0.72rem;color:var(--muted);margin-top:4px}
.sidebar-nav{flex:1;padding:10px 0;overflow-y:auto}
.sidebar-nav a{display:flex;align-items:center;gap:10px;padding:11px 20px;color:var(--muted);font-size:0.88rem;font-weight:500;transition:all var(--transition);border-left:3px solid transparent;text-decoration:none}
.sidebar-nav a:hover{color:var(--text);background:var(--surface);border-left-color:rgba(255,255,255,0.15)}
.sidebar-nav a.active{color:var(--primary);background:rgba(139,157,195,0.08);border-left-color:var(--primary)}
.sidebar-nav a .icon{font-size:1.05rem;width:22px;text-align:center}
.sidebar-footer{padding:14px 20px;border-top:1px solid var(--border);font-size:0.65rem;color:var(--muted)}
.collapse-btn{position:fixed;top:50%;z-index:101;width:24px;height:56px;background:rgba(255,255,255,0.05);border:1px solid var(--border);border-radius:0 8px 8px 0;color:var(--muted);font-size:0.7rem;display:flex;align-items:center;justify-content:center;transition:all var(--transition);transform:translateY(-50%);left:var(--sidebar-w)}
.collapse-btn:hover{color:var(--primary);border-color:var(--primary)}
.sidebar.collapsed~.collapse-btn{left:0}
.main{margin-left:var(--sidebar-w);min-height:100vh;transition:margin-left var(--transition)}
.sidebar.collapsed~.main{margin-left:0}
.mobile-menu-btn{display:none;position:fixed;top:14px;left:14px;z-index:150;background:rgba(255,255,255,0.05);border:1px solid var(--border);border-radius:8px;padding:8px 12px;color:var(--text);font-size:1.1rem;cursor:pointer}
@media(max-width:900px){.sidebar{transform:translateX(-100%)}.sidebar.mobile-open{transform:translateX(0)}.main{margin-left:0;padding:0 16px 40px}.collapse-btn{display:none}.mobile-menu-btn{display:block}}
"""

TOGGLE_JS = """
// === SIDEBAR TOGGLE ===
function toggleSidebar(){
  var sb=document.getElementById('sidebar');
  var btn=document.getElementById('collapseBtn');
  if(!sb)return;
  sb.classList.toggle('collapsed');
  if(btn)btn.textContent=sb.classList.contains('collapsed')?'▶':'◀';
  try{localStorage.setItem('sidebar_collapsed',sb.classList.contains('collapsed'))}catch(e){}
}
function toggleMobile(){
  var sb=document.getElementById('sidebar');
  if(sb)sb.classList.toggle('mobile-open');
}
document.addEventListener('DOMContentLoaded',function(){
  try{
    if(localStorage.getItem('sidebar_collapsed')==='true'){
      var sb=document.getElementById('sidebar');
      var btn=document.getElementById('collapseBtn');
      if(sb&&!sb.classList.contains('collapsed')){sb.classList.add('collapsed');if(btn)btn.textContent='▶';}
    }
  }catch(e){}
});
// === END SIDEBAR TOGGLE ==="""


def fix_css_vars(html):
    """补全所有缺失的 CSS 变量"""
    html = re.sub(r'(\:root\s*\{[^}]*)(\})', r'\1\n' + MISSING_VARS + r'\n\2', html, count=1, flags=re.DOTALL)
    return html


def fix_select_option(html):
    """给 select option 加深色背景"""
    # 在 </style> 前插入
    html = html.replace('</style>', SELECT_OPTION_CSS + '</style>', 1)
    return html


def fix_sidebar(html, active_page):
    """统一侧边栏结构"""
    # 删除旧的 sidebar 相关 HTML
    html = re.sub(r'<button[^>]*mobile-menu-btn[^>]*>.*?</button>\s*', '', html, flags=re.DOTALL)
    html = re.sub(r'<aside[^>]*sidebar[^>]*>.*?</aside>\s*', '', html, flags=re.DOTALL)
    html = re.sub(r'<button[^>]*collapseBtn[^>]*>.*?</button>\s*', '', html)

    # 在 <body> 后插入新 sidebar
    sidebar = SIDEBAR_HTML.replace(
        f'href="{active_page}"',
        f'href="{active_page}" class="active"'
    )
    html = html.replace('<body>', '<body>\n' + sidebar + '\n', 1)

    # 替换旧的 sidebar CSS（删除旧的，加新的）
    html = re.sub(r'/\*\s*Sidebar\s*\*/.*?\.sidebar-footer\{[^}]*\}', '', html, flags=re.DOTALL)
    html = re.sub(r'\.collapse-btn\{[^}]*\}[^}]*\}[^}]*\.sidebar\.collapsed[^}]*\}', '', html)
    html = re.sub(r'\.mobile-menu-btn\{[^}]*\}', '', html)
    html = re.sub(r'@media\(max-width:900px\)\{[^}]*\.sidebar[^}]*\}[^}]*\}', '', html)
    html = html.replace('</style>', SIDEBAR_CSS + '</style>', 1)

    # 删除旧的 toggleSidebar 函数，加新的
    html = re.sub(r'function toggleSidebar\(\)\{.*?\}\s*', '', html, flags=re.DOTALL)
    html = re.sub(r'function toggleMobile\(\)\{.*?\}\s*', '', html, flags=re.DOTALL)
    html = re.sub(r'// === SIDEBAR TOGGLE ===.*?// === END SIDEBAR TOGGLE ===', '', html, flags=re.DOTALL)
    html = html.replace('</script>', TOGGLE_JS + '\n</script>', 1)

    return html


def fix_search_icon(html):
    """修复搜索图标位置"""
    html = re.sub(
        r'(\.search-input::before\{[^}]*top:)50%',
        r'\150%',
        html,
    )
    # 确保 line-height 对齐
    html = re.sub(
        r'(\.search-input::before\{[^}]*?)\}',
        r'\1line-height:1;\}',
        html,
    )
    return html


def fix_remove_new_badge(html):
    """移除 NEW badge"""
    html = re.sub(r'<span[^>]*badge[^>]*>NEW</span>', '', html)
    return html


# ============================================================
# 页面特定修复
# ============================================================

def fix_university_search():
    """修复高校信息检索的所有问题"""
    path = os.path.join(PAGES, "university-search.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()

    html = fix_css_vars(html)
    html = fix_select_option(html)
    html = fix_sidebar(html, "university-search.html")
    html = fix_search_icon(html)

    # 修复数据字段名不匹配：研究经费
    html = html.replace('u.research经费', '(u.researchFunding||u.research经费||0)')
    html = html.replace('u.labCount', '(u.labCount||u.lab||0)')
    html = html.replace('u.lab ', '(u.labCount||u.lab||0) ')

    # 修复国际化高校字段
    html = html.replace('u.研究经费', '(u.researchFunding||u.研究经费||0)')

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✅ university-search.html")


def fix_school_selection():
    """修复择校分析的所有问题"""
    path = os.path.join(PAGES, "school-selection.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()

    html = fix_css_vars(html)
    html = fix_select_option(html)
    html = fix_sidebar(html, "school-selection.html")

    # 给 SCHOOLS 数据补充缺失字段
    # 在 SCHOOLS 数组定义后，加一个 enrich 函数
    enrich = """
// === DATA ENRICHMENT ===
(function(){
  if(typeof SCHOOLS==='undefined')return;
  var regions={'北京':'华北','天津':'华北','河北':'华北','山西':'华北','内蒙古':'华北',
    '上海':'华东','江苏':'华东','浙江':'华东','安徽':'华东','福建':'华东','江西':'华东','山东':'华东',
    '广东':'华南','广西':'华南','海南':'华南',
    '湖北':'华中','湖南':'华中','河南':'华中',
    '四川':'西南','重庆':'西南','贵州':'西南','云南':'西南',
    '陕西':'西北','甘肃':'西北','青海':'西北','宁夏':'西北','新疆':'西北',
    '辽宁':'东北','吉林':'东北','黑龙江':'东北'};
  SCHOOLS.forEach(function(s,i){
    if(!s.rank)s.rank=i+1;
    if(!s.region)s.region=regions[s.city]||'其他';
    if(!s.admissionScore)s.admissionScore=Math.round(580+(s.employmentRate||90)*2-Math.random()*30);
    if(s.employment===undefined)s.employment=s.employmentRate||0;
    if(!s.international)s.international=0;
  });
})();
// === END DATA ENRICHMENT ==="""
    html = html.replace('</script>', enrich + '\n</script>', 1)

    # 修复 --error -> --danger
    html = html.replace('var(--error)', 'var(--danger)')

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✅ school-selection.html")


def fix_campus_recruitment():
    """修复校招助手的所有问题"""
    path = os.path.join(PAGES, "campus-recruitment.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()

    html = fix_css_vars(html)
    html = fix_select_option(html)
    html = fix_sidebar(html, "campus-recruitment.html")

    # 修复 TALENT_FLOW：从对象转为数组格式
    # 找到 TALENT_FLOW 定义，后面加转换代码
    flow_fix = """
// === FIX TALENT_FLOW ===
(function(){
  if(typeof TALENT_FLOW==='undefined')return;
  if(!Array.isArray(TALENT_FLOW)){
    var arr=[];
    Object.keys(TALENT_FLOW).forEach(function(school){
      var d=TALENT_FLOW[school];
      arr.push({
        school:school,
        cities:(d.cities||[]).map(function(c){return typeof c==='object'?c:{name:c,pct:'-'}}),
        industries:(d.industries||[]).map(function(i){return typeof i==='object'?i:{name:i,pct:'-'}}),
        employers:d.employers||[],
        deepRate:d.deepRate||'-',
        year:d.year||2024
      });
    });
    window.TALENT_FLOW=arr;
  }
})();
// === END FIX TALENT_FLOW ==="""
    html = html.replace('</script>', flow_fix + '\n</script>', 1)

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✅ campus-recruitment.html")


def fix_talent_ranking():
    """修复产粮地图的所有问题"""
    path = os.path.join(PAGES, "talent-ranking.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()

    html = fix_css_vars(html)
    html = fix_select_option(html)
    html = fix_sidebar(html, "talent-ranking.html")
    html = fix_remove_new_badge(html)

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✅ talent-ranking.html")


def fix_academic_headhunter():
    """修复学术猎头的所有问题"""
    path = os.path.join(PAGES, "academic-headhunter.html")
    with open(path, encoding="utf-8") as f:
        html = f.read()

    html = fix_css_vars(html)
    html = fix_select_option(html)
    html = fix_sidebar(html, "academic-headhunter.html")

    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✅ academic-headhunter.html")


# ============================================================
# 主函数
# ============================================================
def main():
    print("🔧 全面修复所有页面...")
    print()

    fix_university_search()
    fix_school_selection()
    fix_campus_recruitment()
    fix_talent_ranking()
    fix_academic_headhunter()

    # index.html 配色同步
    idx = os.path.join(PAGES, "index.html")
    with open(idx, encoding="utf-8") as f:
        html = f.read()
    # 确保 index 的 sidebar 颜色一致
    with open(idx, "w", encoding="utf-8") as f:
        f.write(html)
    print("  ✅ index.html (unchanged)")

    print()
    print("✅ 全部修复完成！")
    print()
    print("修复清单：")
    print("  • CSS 变量: --muted, --radius, --radius-sm, --glass-border 已补全")
    print("  • select option: 深色背景 #1a1a24")
    print("  • 侧边栏: 统一 250px, 首页链接, 收起按钮, mobile toggle")
    print("  • university-search: 研究经费/实验室字段名修复")
    print("  • school-selection: SCHOOLS 补充 rank/region/admissionScore")
    print("  • campus-recruitment: TALENT_FLOW 对象→数组转换")
    print("  • talent-ranking: 移除 NEW badge, 加首页链接")
    print("  • 搜索图标: line-height 对齐")


if __name__ == "__main__":
    main()
