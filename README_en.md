<div align="center">

# 🎓 University Insight

**A One-Stop Solution for University Information + Talent Analysis + Ranking Insights**

Covering 323+ Universities · 4 Functional Modules · Outcome-Oriented Rankings

[![OpenCode](https://img.shields.io/badge/OpenCode-Compatible-blue.svg)](https://github.com/sst/opencode)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-purple.svg)](https://docs.anthropic.com/en/docs/claude-code)
[![Hermes Agent](https://img.shields.io/badge/Hermes_Agent-Compatible-purple.svg)](https://hermes-agent.nousresearch.com/)
[![OpenClaw](https://img.shields.io/badge/OpenClaw-Compatible-orange.svg)](https://github.com/openclaw)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

[中文](README.md) | [English](#-features)

> Let AI Agent be your university intelligence + talent analysis assistant

</div>

---

## ✨ Features

- **100% Compatible** — Fully includes all data and capabilities of university-info-skill
- **Talent Ranking** — Outcome-oriented university ranking based on internal employee data
- **JD Parsing** — Natural language input, automatic job requirement analysis
- **Multi-dimensional Metrics** — 6 primary indicators covering professional ability, AI capability, potential, etc.
- **Data Security** — Raw data not stored, only anonymized metrics retained
- **Global Coverage** — 323+ universities, 27 countries/regions
- **Smart Supplementation** — Automatically fetches latest info via Web Search when local data is insufficient

---

## 🚀 Installation & Update

```bash
# Install
mkdir -p ~/.opencode/skills
git clone https://github.com/MRLMRML/university-insight.git /tmp/university-insight
cp -r /tmp/university-insight ~/.opencode/skills/university-insight
bash ~/.opencode/skills/university-insight/install.sh

# Update
cd ~/.opencode/skills/university-insight && git pull
```

**After installation, 4 Skills will be automatically registered:**

| Skill | Purpose | Data Requirement |
|-------|---------|------------------|
| 🏛️ **University Info Search** | General queries (disciplines/rankings/employment/faculty/scores) | Ready to use |
| 📚 **School Selection Analysis** | Student scenarios (exam difficulty/value-for-money/transfer suggestions) | Ready to use |
| 💼 **Campus Recruitment Assistant** | HR-specific (target school filtering/strategy/ROI estimation) | Ready to use |
| 🏆 **Talent Ranking** | Talent analysis (talent portrait/matching/outcome-oriented ranking) | Requires data import |

---

## 📖 Usage Examples

### Ready to Use (No Additional Data Required)

```
# University Info Search
> What are the A+ disciplines of Tsinghua University?
> Compare Zhejiang University and Shanghai Jiao Tong University
> Which universities are strongest in Computer Science?

# School Selection Analysis
> How difficult is it to get into Peking University for graduate school?
> Which universities offer the best value for money?

# Campus Recruitment Assistant
> Our company is in the chip industry, which universities should we recruit from?
> Help me generate a campus recruitment strategy report
```

### Talent Ranking (Requires Data Import)

```
# First use (automatically guides data import)
> Which universities produce the best-performing engineers?

# After data import
> Which universities produce the best-performing engineers?
> Help me analyze which universities to recruit from for this position [paste JD]
> Which universities are recommended for algorithm engineers?
```

---

## 📊 Data Overview

| Category | Count |
|----------|-------|
| Chinese Universities | 148 (including all 147 Double First-Class) |
| International Universities | 175 (27 countries/regions) |
| Discipline Evaluations | 1,483 (95 disciplines A+/A/A-/B+) |
| Academic Conferences | 50 (44 international + 6 domestic) |
| Competitions | 48 (28 international + 20 domestic) |
| Laboratories | 56 (36 domestic + 20 international) |
| Subject Rankings | 10 subjects QS 2026 TOP20 |

---

## 🎯 Talent Ranking Feature

### Metrics System

| Metric | Weight | Description |
|--------|--------|-------------|
| Professional Ability | 20% | Core job skills |
| AI Capability | 20% | AI tool usage and collaboration |
| Performance | 15% | Task output and project contribution |
| Potential & Growth | 25% | Learning ability, adaptability, growth speed |
| Culture Fit | 10% | Value alignment, team integration |
| Business Contribution | 10% | Revenue/cost/customer satisfaction contribution |

### Position Categories (9 types)

| Category | Example Positions |
|----------|-------------------|
| Technical | Software Engineer, Algorithm Engineer, Data Engineer |
| Product | Product Manager, Product Designer |
| Design | UI/UX Designer, Industrial Designer |
| R&D | R&D Engineer, Process Engineer |
| Production | Production Engineer, Quality Engineer |
| Operations | User Operations, Content Operations |
| Marketing | Marketing, Brand Management |
| Functional | HR, Finance, Legal |
| Management | Team Lead, Department Manager |

---

## 📈 Data Management

```bash
# Check data freshness
python scripts/update/check_updates.py

# Update public data
python scripts/update/update_all.py

# Import employee data
python scripts/import/import_employee_data.py --input <file>

# Generate report
python scripts/generate_report.py --type overall --top 10

# Backup data
python scripts/backup_data.py

# Restore data
python scripts/backup/restore_data.py --backup <backup_dir>
```

---

## 📁 Directory Structure

```
university-insight/
│
├── SKILL.md                          # Entry point
├── README.md                         # Chinese documentation
├── README_en.md                      # English documentation
├── install.sh                        # One-click installation
├── LICENSE                           # MIT License
│
├── skills/
│   ├── University Info Search/       # General queries
│   ├── School Selection Analysis/    # Student scenarios
│   ├── Campus Recruitment Assistant/ # HR-specific
│   └── Talent Ranking/              # Talent analysis
│
├── data/
│   ├── universities.db               # University data
│   ├── disciplines.csv               # Discipline evaluations
│   ├── templates/                    # Data templates
│   └── rank-insight/                 # Talent ranking data
│
├── scripts/
│   ├── import/                       # Data import
│   ├── update/                       # Data update
│   ├── backup/                       # Backup & restore
│   └── generate_report.py            # Report generation
│
└── docs/
    ├── index.html                    # Data dashboard
    └── 功能和使用方法.md              # Detailed documentation
```

---

## ⚠️ Disclaimer

- This Skill focuses on information retrieval and talent analysis, not providing admission advice or score predictions
- Talent rankings are based on internal enterprise data, for reference only, not as sole decision basis
- Employment/research data is approximate reference, please refer to official announcements
- Raw data is not stored, only anonymized metrics retained

---

## 📄 License

[MIT](LICENSE)

---

## 📧 Contact Us

Cooperation contact: [realJerryKing@163.com](mailto:realJerryKing@163.com)

Welcome the following forms of cooperation:

- 📊 **Data Co-building** — Supplement university employment/research/lab/admission data
- 🐛 **Error Correction** — Found data errors? Submit Issue or PR with source links
- 💡 **Feature Suggestions** — Have ideas for new query scenarios or data dimensions? Welcome to discuss
- 🌍 **Internationalization** — Help supplement university data for more countries/regions
- 🏫 **University-Enterprise Cooperation** — Data cooperation with universities/education institutions/recruitment platforms
- 📝 **Documentation Translation** — Help translate or optimize multilingual documentation
