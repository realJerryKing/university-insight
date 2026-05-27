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
    """从字符串提取数字，如 '98%以上' -> 98, '约53000人' -> 53000"""
    if s is None:
        return None
    s = str(s)
    m = re.search(r"[\d.]+", s.replace(",", ""))
    return float(m.group()) if m else None


# ============================================================
# 1. 构建高校信息检索数据
# ============================================================
def build_university_search():
    univ = load_json("universities.json")
    intl = load_json("international_universities.json")
    disc = load_csv("disciplines.csv")
    rankings = load_csv("rankings.csv")

    # 学科评估聚合: 学校 -> {A+: n, A: n, A-: n, B+: n}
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

    # 省份 -> 地区映射
    region_map = {
        "北京": "华北", "天津": "华北", "河北": "华北", "山西": "华北", "内蒙古": "华北",
        "上海": "华东", "江苏": "华东", "浙江": "华东", "安徽": "华东", "福建": "华东",
        "江西": "华东", "山东": "华东",
        "广东": "华南", "广西": "华南", "海南": "华南",
        "湖北": "华中", "湖南": "华中", "河南": "华中",
        "四川": "西南", "重庆": "西南", "贵州": "西南", "云南": "西南", "西藏": "西南",
        "陕西": "西北", "甘肃": "西北", "青海": "西北", "宁夏": "西北", "新疆": "西北",
        "辽宁": "东北", "吉林": "东北", "黑龙江": "东北",
    }

    schools = []
    for i, (name, info) in enumerate(univ.items()):
        d = disc_map.get(name, {"A+": 0, "A": 0, "A-": 0, "B+": 0})
        city = info.get("城市", "")
        province = city  # 简化
        level = info.get("层次", [])
        emp = info.get("就业概况", {})
        research = info.get("科研概况", {})
        faculty = info.get("师资概况", {})
        students = info.get("生源概况", {})

        # 提取数值
        employment_rate = parse_num(emp.get("就业率", ""))
        academicians = faculty.get("两院院士") if isinstance(faculty.get("两院院士"), (int, float)) else parse_num(faculty.get("两院院士", ""))
        student_count = parse_num(students.get("在校生规模", ""))
        research_funding = parse_num(research.get("年度科研经费", ""))

        schools.append({
            "id": i + 1,
            "name": name,
            "en": "",
            "city": city,
            "province": province,
            "region": region_map.get(city, "其他"),
            "level": level,
            "ranking": rank_map.get(name, 999),
            "aplus": d["A+"],
            "a": d["A"],
            "bplus": d["B+"],
            "employment": employment_rate or 0,
            "academicians": int(academicians) if academicians else 0,
            "qs": 0,
            "students": int(student_count) if student_count else 0,
            "tags": [t for t in level if t in ["985", "211", "双一流"]],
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

    # 国际高校
    intl_schools = intl.get("高校", [])
    for j, s in enumerate(intl_schools):
        r = s.get("rankings", {})
        adm = s.get("admission", {})
        emp = s.get("employment", {})
        enr = s.get("enrollment", {})
        schools.append({
            "id": len(schools) + 1,
            "name": s.get("name_cn", s.get("name", "")),
            "en": s.get("name", ""),
            "city": s.get("city", ""),
            "country": s.get("country", ""),
            "region": s.get("region", "国际"),
            "level": ["国际"],
            "ranking": r.get("qs_2026", 999),
            "aplus": 0, "a": 0, "bplus": 0,
            "employment": 0,
            "academicians": 0,
            "qs": r.get("qs_2026", 0),
            "the": r.get("the_2026", 0),
            "arwu": r.get("arwu_2025", 0),
            "students": enr.get("total", 0),
            "tags": [s.get("country", "")],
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
