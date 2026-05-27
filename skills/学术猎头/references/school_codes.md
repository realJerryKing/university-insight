# 目标学校名称映射

## 港澳新地区

| 中文名 | DBLP 机构关键词 | S2 机构关键词 | 缩写 |
|--------|----------------|---------------|------|
| 香港大学 | the university of hong kong | University of Hong Kong | HKU |
| 香港中文大学 | chinese university of hong kong | CUHK | CUHK |
| 香港科技大学 | hong kong university of science and technology | HKUST | HKUST |
| 香港理工大学 | hong kong polytechnic university | PolyU | PolyU |
| 香港城市大学 | city university of hong kong | CityU | CityU |
| 香港中文大学(深圳) | CUHK-Shenzhen | CUHK-SZ | CUHK-SZ |
| 新加坡国立大学 | national university of singapore | NUS | NUS |
| 南洋理工大学 | nanyang technological university | NTU | NTU |
| 澳门大学 | university of macau | University of Macau | UM |

## 国内重点院校

| 中文名 | DBLP 机构关键词 | S2 机构关键词 | 缩写 |
|--------|----------------|---------------|------|
| 清华大学 | tsinghua university | Tsinghua | THU |
| 北京大学 | peking university | Peking | PKU |
| 浙江大学 | zhejiang university | Zhejiang | ZJU |
| 上海交通大学 | shanghai jiao tong university | SJTU | SJTU |
| 复旦大学 | fudan university | Fudan | FDU |
| 中国科学院 | chinese academy of sciences | CAS | CAS |
| 哈尔滨工业大学 | harbin institute of technology | HIT | HIT |
| 华中科技大学 | huazhong university of science and technology | HUST | HUST |
| 武汉大学 | wuhan university | Wuhan | WHU |
| 西北工业大学 | northwestern polytechnical university | NPU | NPU |
| 南京大学 | nanjing university | §"nanjing university" | NJU |
| 东南大学 | southeast university | SEU | SEU |
| 南开大学 | nankai university | NKU | NKU |

**注意**：南京大学需使用 `§` 前缀精确匹配，避免南京理工/南航误匹配。港大需使用 `the university of hong kong` 全称，避免 CUHK/CityU 误匹配。

## 欧美及其他

| 中文名 | DBLP 机构关键词 | S2 机构关键词 | 缩写 |
|--------|----------------|---------------|------|
| 斯坦福大学 | stanford university | Stanford | Stanford |
| 麻省理工学院 | massachusetts institute of technology | MIT | MIT |
| 卡内基梅隆大学 | carnegie mellon university | CMU | CMU |
| 哈佛大学 | harvard university | Harvard | Harvard |
| 加州大学伯克利 | university of california berkeley | UC Berkeley | UCB |
| 伊利诺伊大学 | university of illinois | UIUC | UIUC |
| 加州大学圣地亚哥 | university of california san diego | UCSD | UCSD |
| 约翰霍普金斯大学 | johns hopkins university | JHU | JHU |
| 普林斯顿大学 | princeton university | Princeton | Princeton |
| 康奈尔大学 | cornell university | Cornell | Cornell |
| 华盛顿大学 | university of washington | UW | UW |
| 牛津大学 | university of oxford | Oxford | Oxford |
| 剑桥大学 | university of cambridge | Cambridge | Cambridge |
| 帝国理工学院 | imperial college london | Imperial | IC |
| 伦敦大学学院 | university college london | UCL | UCL |
| 伦敦国王学院 | king's college london | KCL | KCL |
| 苏黎世联邦理工 | eth zurich | ETH | ETH |
| 洛桑联邦理工 | epfl | EPFL | EPFL |
| 巴黎文理研究大学 | psl research university | PSL | PSL |
| 巴黎萨克雷大学 | université paris-saclay | Paris-Saclay | Saclay |
| 法国国家信息与自动化研究所 | inria | INRIA | INRIA |
| 马克斯普朗克研究所 | max planck | MPI | MPI |
| 慕尼黑工业大学 | technical university of munich | TUM | TUM |
| 韩国科学技术院 | kaist | KAIST | KAIST |
| 东京大学 | university of tokyo | UTokyo | UTokyo |
| 宾夕法尼亚大学 | university of pennsylvania | UPenn | UPenn |
| 悉尼大学 | university of sydney | USyd | USyd |

## 匹配规则

1. **精确匹配优先**：使用 `§` 前缀表示精确匹配（JSON-quoted）
2. **一作/通讯过滤**：`matchSchool` 只看一作和通讯作者机构，合作者来自目标学校不误入
3. **缩写识别**：支持直接输入缩写（如 HKU、MIT）进行搜索
4. **去重**：同一篇论文中多个作者来自同一学校，只计一次
