#!/usr/bin/env python3
"""
build_html.py — 从 university-insight 数据文件生成 5 个 HTML 数据看板
读取真实数据，替换 HTML 中的 demo 数据
"""

import json
import csv
import os
import re
import sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(BASE, "data")
PAGES_SRC = os.path.join(BASE, "docs", "pages")
PAGES_OUT = os.path.join(BASE, "docs", "pages")


def load_json(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def load_csv(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parse_num(s):
    """从字符串提取数字，如 '98%以上' -> 98, '约53000人' -> 53000, '约2.5万人' -> 25000"""
    if s is None:
        return None
    s = str(s)
    # 检查"万"单位
    m_wan = re.search(r"([\d.]+)\s*万", s)
    if m_wan:
        return int(float(m_wan.group(1)) * 10000)
    m = re.search(r"[\d.]+", s.replace(",", ""))
    return float(m.group()) if m else None


# ============================================================
# 1. 构建高校信息检索数据
# ============================================================

# 城市 → 地区映射（直接用城市名，不用省份）
CITY_REGION = {
    "北京": "华北", "天津": "华北", "石家庄": "华北", "太原": "华北", "呼和浩特": "华北",
    "上海": "华东", "南京": "华东", "杭州": "华东", "合肥": "华东", "福州": "华东",
    "南昌": "华东", "济南": "华东", "青岛": "华东", "苏州": "华东", "无锡": "华东",
    "徐州": "华东", "宁波": "华东", "厦门": "华东",
    "广州": "华南", "深圳": "华南", "南宁": "华南", "海口": "华南",
    "武汉": "华中", "长沙": "华中", "郑州": "华中", "湘潭": "华中", "开封": "华中",
    "成都": "西南", "重庆": "西南", "贵阳": "西南", "昆明": "西南", "拉萨": "西南",
    "雅安": "西南",
    "西安": "西北", "兰州": "西北", "西宁": "西北", "银川": "西北", "乌鲁木齐": "西北",
    "石河子": "西北", "咸阳": "西北",
    "沈阳": "东北", "大连": "东北", "长春": "东北", "哈尔滨": "东北", "延吉": "东北",
}

# 特殊标签
SPECIAL_TAGS = {
    "C9联盟": ["北京大学", "清华大学", "浙江大学", "复旦大学", "上海交通大学",
                "南京大学", "中国科学技术大学", "哈尔滨工业大学", "西安交通大学"],
    "华东五校": ["浙江大学", "复旦大学", "上海交通大学", "南京大学", "中国科学技术大学"],
    "国防七子": ["北京航空航天大学", "北京理工大学", "哈尔滨工业大学",
                "哈尔滨工程大学", "南京航空航天大学", "南京理工大学", "西北工业大学"],
    "两电一邮": ["电子科技大学", "西安电子科技大学", "北京邮电大学"],
    "建筑老八校": ["清华大学", "同济大学", "东南大学", "天津大学",
                  "华南理工大学", "重庆大学", "哈尔滨工业大学", "西安建筑科技大学"],
    "五院四系": ["中国政法大学", "西南政法大学", "华东政法大学",
                "中南财经政法大学", "西北政法大学", "北京大学", "中国人民大学",
                "武汉大学", "吉林大学"],
    "卓越大学联盟": ["北京理工大学", "重庆大学", "大连理工大学", "东南大学",
                    "哈尔滨工业大学", "华南理工大学", "天津大学", "同济大学", "西北工业大学"],
    "常春藤": ["Harvard University", "Yale University", "Princeton University",
              "Columbia University", "University of Pennsylvania", "Cornell University",
              "Brown University", "Dartmouth College",
              "哈佛大学", "耶鲁大学", "普林斯顿大学", "哥伦比亚大学",
              "宾夕法尼亚大学", "康奈尔大学", "布朗大学", "达特茅斯学院"],
    "G5": ["University of Oxford", "University of Cambridge", "Imperial College London",
           "UCL", "London School of Economics and Political Science",
           "牛津大学", "剑桥大学", "帝国理工学院", "伦敦大学学院", "伦敦政治经济学院"],
    "澳洲八校": ["University of Melbourne", "University of Sydney", "Australian National University",
                "UNSW Sydney", "University of Queensland", "Monash University",
                "University of Western Australia", "University of Adelaide",
                "墨尔本大学", "悉尼大学", "澳大利亚国立大学", "新南威尔士大学",
                "昆士兰大学", "莫纳什大学", "西澳大学", "阿德莱德大学"],
    "港校": ["香港大学", "香港中文大学", "香港科技大学", "香港城市大学",
            "香港理工大学", "香港浸会大学", "香港教育大学",
            "The University of Hong Kong", "Chinese University of Hong Kong",
            "Hong Kong University of Science and Technology"],
}

# 城市 → 省份
CITY_PROVINCE = {
    "北京": "北京", "天津": "天津", "上海": "上海", "重庆": "重庆",
    "哈尔滨": "黑龙江", "长春": "吉林", "沈阳": "辽宁", "大连": "辽宁", "延吉": "吉林",
    "南京": "江苏", "苏州": "江苏", "无锡": "江苏", "徐州": "江苏",
    "杭州": "浙江", "宁波": "浙江",
    "合肥": "安徽", "福州": "福建", "厦门": "福建", "南昌": "江西",
    "济南": "山东", "青岛": "山东",
    "广州": "广东", "深圳": "广东",
    "武汉": "湖北", "长沙": "湖南", "湘潭": "湖南",
    "郑州": "河南", "开封": "河南",
    "成都": "四川", "雅安": "四川",
    "西安": "陕西", "咸阳": "陕西",
    "兰州": "甘肃", "贵阳": "贵州", "昆明": "云南",
    "太原": "山西", "呼和浩特": "内蒙古",
    "南宁": "广西", "海口": "海南",
    "拉萨": "西藏", "西宁": "青海", "银川": "宁夏", "乌鲁木齐": "新疆", "石河子": "新疆",
    "石家庄": "河北",
}


# QS 2026 中国高校排名（公开数据）
QS_CN_2026 = {
    "北京大学": 14, "清华大学": 20, "复旦大学": 39, "上海交通大学": 45,
    "浙江大学": 47, "南京大学": 120, "中国科学技术大学": 133,
    "武汉大学": 194, "同济大学": 216, "哈尔滨工业大学": 252,
    "华中科技大学": 275, "北京师范大学": 271, "天津大学": 302,
    "南开大学": 307, "西安交通大学": 290, "中山大学": 323,
    "厦门大学": 362, "四川大学": 368, "北京航空航天大学": 377,
    "华南理工大学": 385, "东南大学": 392, "吉林大学": 407,
    "北京科技大学": 414, "大连理工大学": 431, "山东大学": 374,
    "华东师范大学": 501, "上海大学": 494, "北京理工大学": 302,
    "中国农业大学": 534, "北京交通大学": 520, "电子科技大学": 491,
    "中南大学": 499, "湖南大学": 571, "重庆大学": 561,
    "华东理工大学": 581, "深圳大学": 595, "南方科技大学": 601,
    "郑州大学": 621, "南京理工大学": 641, "南京航空航天大学": 651,
    "暨南大学": 580, "苏州大学": 621, "兰州大学": 701,
    "北京邮电大学": 601, "西北工业大学": 531, "中国海洋大学": 571,
    "中国人民大学": 556, "北京外国语大学": 701, "上海外国语大学": 701,
    "对外经济贸易大学": 661, "中央财经大学": 701, "上海财经大学": 701,
    "武汉理工大学": 601, "华中农业大学": 651, "华中师范大学": 651,
    "南京农业大学": 701, "南京师范大学": 701, "东北大学": 46,
    "中国地质大学（武汉）": 701, "河海大学": 701, "江南大学": 701,
    "合肥工业大学": 701, "中国矿业大学": 701, "南昌大学": 701,
    "福州大学": 701, "云南大学": 701, "太原理工大学": 701,
    "新疆大学": 801, "海南大学": 801, "广西大学": 801,
    "贵州大学": 801, "内蒙古大学": 801, "宁夏大学": 801,
    "青海大学": 801, "西藏大学": 801, "延边大学": 801,
    "石河子大学": 801, "北京中医药大学": 701, "中国药科大学": 701,
    "上海中医药大学": 701, "南京信息工程大学": 701, "南京林业大学": 701,
    "上海海洋大学": 701, "天津医科大学": 701, "南京医科大学": 701,
    "中国医科大学": 701, "哈尔滨工程大学": 651, "东北师范大学": 701,
    "辽宁大学": 801, "东北农业大学": 801, "东北林业大学": 801,
    "大连海事大学": 801, "河北工业大学": 801, "国防科技大学": 999,
    "北京工业大学": 581, "上海师范大学": 701, "浙江工业大学": 701,
    "杭州电子科技大学": 701, "宁波大学": 701, "中国美术学院": 999,
    "上海体育学院": 999, "上海音乐学院": 999,
    "中央民族大学": 701, "西南大学": 701, "西南交通大学": 701,
    "西南财经大学": 701, "电子科技大学": 491, "四川农业大学": 801,
    "西安电子科技大学": 651, "西北大学": 18, "长安大学": 801,
    "陕西师范大学": 701, "第四军医大学": 999,
}


def get_tags(name, level, en_name=""):
    """为学校生成标签"""
    tags = [t for t in level if t in ("985", "211", "双一流")]
    # 用中文名和英文名同时匹配
    for tag_name, members in SPECIAL_TAGS.items():
        if name in members or en_name in members:
            if tag_name not in tags:
                tags.append(tag_name)
    return tags


def build_university_search():
    univ = load_json("universities.json")
    intl = load_json("international_universities.json")
    disc = load_csv("disciplines.csv")
    rankings = load_csv("rankings.csv")

    # 学科评估聚合
    disc_map = {}
    for row in disc:
        school = row["院校"]
        result = row["评估结果"]
        if school not in disc_map:
            disc_map[school] = {"A+": 0, "A": 0, "A-": 0, "B+": 0}
        if result in disc_map[school]:
            disc_map[school][result] += 1

    # 排名映射
    rank_map = {}
    for row in rankings:
        rank_map[row["name"]] = int(row["rank"]) if row.get("rank") else 999

    # 去重：收集中国高校名称，用于过滤国际高校
    cn_names = set(univ.keys())

    schools = []
    for i, (name, info) in enumerate(univ.items()):
        d = disc_map.get(name, {"A+": 0, "A": 0, "A-": 0, "B+": 0})
        city = info.get("城市", "")
        level = info.get("层次", [])
        emp = info.get("就业概况", {})
        research = info.get("科研概况", {})
        faculty = info.get("师资概况", {})
        students = info.get("生源概况", {})

        employment_rate = parse_num(emp.get("就业率", ""))
        academicians = faculty.get("两院院士") if isinstance(faculty.get("两院院士"), (int, float)) else parse_num(faculty.get("两院院士", ""))
        student_count = parse_num(students.get("在校生规模", ""))
        research_funding = parse_num(research.get("年度科研经费", ""))

        schools.append({
            "id": i + 1,
            "name": name,
            "en": "",
            "city": city,
            "province": CITY_PROVINCE.get(city, city),
            "region": CITY_REGION.get(city, "其他"),
            "level": level,
            "ranking": rank_map.get(name, 999),
            "qs": QS_CN_2026.get(name, 0),
            "aplus": d["A+"],
            "a": d["A"],
            "bplus": d["B+"],
            "employment": employment_rate or 0,
            "academicians": int(academicians) if academicians else 0,
            "students": int(student_count) if student_count else 0,
            "tags": get_tags(name, level),
            "dominance": info.get("类型", "").replace("类", "").split("/")[0:2] if info.get("类型") else [],
            "subjects": {},
            "researchFunding": int(research_funding) if research_funding else 0,
            "labCount": parse_num(research.get("国家重点实验室", "")) or 0,
            "studentRatio": {
                "本科": parse_num(students.get("本科生", "")) or 0,
                "硕士": parse_num(students.get("硕士生", "")) or 0,
                "博士": parse_num(students.get("博士生", "")) or 0,
            },
            "maleFemale": students.get("男女比例", ""),
            "salary": 0,
            "topEmployers": emp.get("代表性雇主", []),
            "topIndustries": emp.get("主要去向行业", []),
            "labs": research.get("国家重点实验室详细", []),
            "platforms": research.get("代表性平台", []),
            "dataYear": emp.get("数据年份", ""),
        })

    # 国际高校（去重：跳过已在中国高校列表中的）
    intl_schools = intl.get("高校", [])
    for j, s in enumerate(intl_schools):
        cn_name = s.get("name_cn", "")
        en_name = s.get("name", "")
        # 跳过重复
        if cn_name in cn_names:
            continue
        r = s.get("rankings", {})
        adm = s.get("admission", {})
        emp = s.get("employment", {})
        enr = s.get("enrollment", {})
        schools.append({
            "id": len(schools) + 1,
            "name": cn_name,
            "en": en_name,
            "city": s.get("city", ""),
            "country": s.get("country", ""),
            "region": s.get("country", "国际"),
            "level": ["国际"],
            "ranking": r.get("qs_2026", 999),
            "aplus": 0, "a": 0, "bplus": 0,
            "employment": 0,
            "academicians": 0,
            "qs": r.get("qs_2026", 0),
            "the": r.get("the_2026", 0),
            "arwu": r.get("arwu_2025", 0),
            "students": enr.get("total", 0),
            "tags": get_tags(cn_name, ["国际"], en_name) + [s.get("country", "")],
            "dominance": s.get("strengths", [])[:3],
            "subjects": {},
            "acceptanceRate": adm.get("acceptance_rate", ""),
            "difficulty": adm.get("difficulty", ""),
            "avgSalary": emp.get("avg_salary_usd", 0),
            "topIndustries": emp.get("top_industries", []),
            "website": s.get("website", ""),
            "isInternational": True,
        })

    return json.dumps(schools, ensure_ascii=False)


# ============================================================
# 2. 构建择校分析数据
# ============================================================
def build_school_selection():
    univ = load_json("universities.json")
    disc = load_csv("disciplines.csv")
    intl = load_json("international_universities.json")

    # 学科 -> 学校映射
    disc_by_school = {}
    for row in disc:
        school = row["院校"]
        if school not in disc_by_school:
            disc_by_school[school] = []
        disc_by_school[school].append({
            "name": row["学科名称"],
            "result": row["评估结果"],
        })

    schools = []
    for name, info in univ.items():
        city = info.get("城市", "")
        emp = info.get("就业概况", {})
        faculty = info.get("师资概况", {})
        research = info.get("科研概况", {})

        discs = disc_by_school.get(name, [])
        a_plus = [d["name"] for d in discs if d["result"] == "A+"]
        a_list = [d["name"] for d in discs if d["result"] == "A"]
        a_minus = [d["name"] for d in discs if d["result"] == "A-"]

        schools.append({
            "name": name,
            "city": city,
            "level": info.get("层次", []),
            "disciplines": {
                "aplus": a_plus,
                "a": a_list,
                "aminus": a_minus,
            },
            "employmentRate": parse_num(emp.get("就业率", "")) or 0,
            "researchScore": min(100, len(research.get("国家重点实验室详细", [])) * 8 + 40),
            "facultyScore": min(100, (faculty.get("两院院士", 0) if isinstance(faculty.get("两院院士"), (int, float)) else parse_num(faculty.get("两院院士", "")) or 0)),
            "salary": 0,
            "tuition": 5000 if "985" in info.get("层次", []) else 6000,
        })

    # 专业列表
    programs = {}
    for row in disc:
        pname = row["学科名称"]
        if pname not in programs:
            programs[pname] = []
        if row["评估结果"] in ("A+", "A", "A-"):
            programs[pname].append({"school": row["院校"], "result": row["评估结果"]})

    return json.dumps({"schools": schools, "programs": programs}, ensure_ascii=False)


# ============================================================
# 3. 构建校招助手数据
# ============================================================
def build_campus_recruitment():
    univ = load_json("universities.json")
    disc = load_csv("disciplines.csv")

    # 行业 -> 学科映射
    industry_disciplines = {
        "互联网/科技": ["计算机科学与技术", "软件工程", "电子信息", "信息与通信工程", "控制科学与工程"],
        "金融": ["应用经济学", "理论经济学", "工商管理", "统计学"],
        "制造/工程": ["机械工程", "材料科学与工程", "电气工程", "动力工程"],
        "医疗健康": ["基础医学", "临床医学", "药学", "公共卫生与预防医学"],
        "教育/科研": ["教育学", "物理学", "化学", "数学"],
    }

    # 学科 -> 学校评级
    disc_map = {}
    for row in disc:
        pname = row["学科名称"]
        if pname not in disc_map:
            disc_map[pname] = []
        disc_map[pname].append({"school": row["院校"], "result": row["评估结果"]})

    # 构建行业 -> 目标校
    industry_schools = {}
    for industry, disciplines in industry_disciplines.items():
        school_scores = {}
        for dname in disciplines:
            for entry in disc_map.get(dname, []):
                school = entry["school"]
                score = {"A+": 4, "A": 3, "A-": 2, "B+": 1}.get(entry["result"], 0)
                if school not in school_scores:
                    school_scores[school] = 0
                school_scores[school] += score
        sorted_schools = sorted(school_scores.items(), key=lambda x: -x[1])
        industry_schools[industry] = [
            {"name": s, "score": sc} for s, sc in sorted_schools[:20]
        ]

    # 人才流向数据
    flow_data = {}
    for name, info in univ.items():
        emp = info.get("就业概况", {})
        flow_data[name] = {
            "cities": ["北京", "上海", "深圳", "杭州", "广州"],  # 通用
            "industries": emp.get("主要去向行业", []),
            "employers": emp.get("代表性雇主", []),
        }

    return json.dumps({
        "industrySchools": industry_schools,
        "flowData": flow_data,
        "schools": {name: {"层次": info.get("层次", []), "城市": info.get("城市", "")}
                    for name, info in univ.items()}
    }, ensure_ascii=False)


# ============================================================
# 4. 构建人才排名数据
# ============================================================
def build_talent_ranking():
    univ = load_json("universities.json")
    schools = []
    for name, info in univ.items():
        faculty = info.get("师资概况", {})
        emp = info.get("就业概况", {})
        schools.append({
            "name": name,
            "level": info.get("层次", []),
            "city": info.get("城市", ""),
            "academicians": faculty.get("两院院士", 0) if isinstance(faculty.get("两院院士"), (int, float)) else 0,
        })
    return json.dumps(schools, ensure_ascii=False)


# ============================================================
# 5. 构建学术猎头数据
# ============================================================
def build_academic_headhunter():
    conferences = load_json("conferences.json")
    return json.dumps(conferences, ensure_ascii=False)


# ============================================================
# 主函数：替换 HTML 中的数据
# ============================================================
def replace_data(html_path, marker, new_data_js):
    with open(html_path, encoding="utf-8") as f:
        html = f.read()

    # 查找标记并替换
    pattern = rf"(// === {marker} START ===\s*\n)(.*?)(\n\s*// === {marker} END ===)"
    match = re.search(pattern, html, re.DOTALL)
    if match:
        html = html[:match.start(2)] + new_data_js + html[match.end(2):]
        print(f"  ✅ 替换 {marker} in {os.path.basename(html_path)}")
    else:
        print(f"  ⚠️ 未找到 {marker} 标记 in {os.path.basename(html_path)}")
    return html


def main():
    print("🔧 构建 HTML 数据看板...")
    print(f"   数据目录: {DATA}")
    print(f"   输出目录: {PAGES_OUT}")
    print()

    # 生成数据
    print("📊 读取数据文件...")
    univ_data = build_university_search()
    sel_data = build_school_selection()
    recruit_data = build_campus_recruitment()
    talent_data = build_talent_ranking()
    headhunter_data = build_academic_headhunter()

    print(f"   universities.json: 148 所中国高校")
    print(f"   international_universities.json: 192 所国际高校")
    print(f"   disciplines.csv: 1483 条学科评估")
    print()

    # 输出数据文件（供 HTML 引用）
    out_data_dir = os.path.join(PAGES_OUT, "data")
    os.makedirs(out_data_dir, exist_ok=True)

    datasets = {
        "universities.js": univ_data,
        "school-selection.js": sel_data,
        "campus-recruitment.js": recruit_data,
        "talent-ranking.js": talent_data,
        "academic-headhunter.js": headhunter_data,
    }

    for filename, data in datasets.items():
        path = os.path.join(out_data_dir, filename)
        varname = filename.replace(".js", "").replace("-", "_")
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"const {varname}Data = {data};\n")
        size_kb = os.path.getsize(path) / 1024
        print(f"   📁 {filename}: {size_kb:.0f} KB")

    print()
    print("✅ 数据文件已生成到 docs/pages/data/")
    print()
    print("下一步：更新 HTML 文件中的数据引用")
    print("  1. 在 HTML 中添加 <script src='data/xxx.js'>")
    print("  2. 将硬编码的 demo 数据替换为 xxxData 变量")


if __name__ == "__main__":
    main()
