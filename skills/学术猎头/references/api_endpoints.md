# API 端点参考

## DBLP API

### 作者搜索
```
GET https://dblp.org/search/author/api?q={NAME}&format=json&h=20
```
- `q`: 作者姓名（支持空格分隔）
- `format`: json 或 xml
- `h`: 返回数量上限（默认 20）
- 返回：`result.hits.hit[]` → `info.author`, `info.pid`, `info.affiliation`

### 论文搜索
```
GET https://dblp.org/search/publ/api?q={QUERY}&format=json&h=100
```
- 支持复合查询：`venue:ICLR year:2025`
- 返回：`result.hits.hit[]` → `info.title`, `info.authors.author[]`, `info.year`, `info.venue`

### 作者发表列表
```
GET https://dblp.org/author/pid/api?q={PID}&format=json
```
- `pid`: DBLP 作者 ID（从搜索结果获取）
- 返回完整发表列表，含标题、会议、年份、合作者

### 按会议+年份查询
```
GET https://dblp.org/search/publ/api?q=venue:{CONF}+year:{YEAR}&format=json&h=100
```
- 示例：`venue:ICLR year:2025`

## Semantic Scholar API

### 作者搜索
```
GET https://api.semanticscholar.org/graph/v1/author/search?query={NAME}&fields=papers,hIndex,citationCount,affiliations,name,url&limit=20
```
- 返回：`data[]` → `authorId`, `name`, `affiliations`, `hIndex`, `citationCount`, `paperCount`
- 注意：免费 API 有速率限制（100 次/5 分钟）

### 作者论文列表
```
GET https://api.semanticscholar.org/graph/v1/author/{AUTHOR_ID}/papers?fields=title,year,venue,citationCount,authors,externalIds&limit=1000
```
- `AUTHOR_ID`: S2 作者 ID
- 返回论文列表，含引用数和外部 ID（ArXiv ID 等）

### 论文搜索
```
GET https://api.semanticscholar.org/graph/v1/paper/search?query={TITLE}&fields=title,authors,year,venue,citationCount&limit=10
```

## OpenReview API

### 搜索作者
```
GET https://api.openreview.net/notes/search?query={NAME}&limit=25&content=all
```

### 搜索论文
```
GET https://api.openreview.net/notes/search?query={TITLE}&limit=10&content=all
```

## ArXiv API

### 论文搜索
```
GET http://export.arxiv.org/api/query?search_query=au:{NAME}+AND+ti:{TITLE}&start=0&max_results=10
```
- `au:` 作者搜索
- `ti:` 标题搜索
- 返回 Atom XML 格式

## 使用策略

### 并行查询模式
```
1. 发起 DBLP 作者搜索 + S2 作者搜索（并行）
2. DBLP 有结果 → 用 pid 直查发表列表
3. S2 有结果 → 用 authorId 查论文列表
4. 合并去重，DBLP 优先
5. S2 数据补充引用数和 h-index
```

### 降级策略
- DBLP 超时（1.5 秒）→ 仅显示 S2 结果
- S2 限流 → 仅显示 DBLP 结果
- 两者都无结果 → 提示用户尝试不同拼写

### 姓名变体生成
输入 "luo ping" → 生成变体列表：
1. "luo ping"（原样）
2. "Ping Luo"（首字母大写，倒序）
3. "Luo Ping"（首字母大写，原序）
4. "P. Luo"（缩写）
5. "Luo P."（缩写倒序）

每个变体依次查询 DBLP 和 S2，结果合并去重。
