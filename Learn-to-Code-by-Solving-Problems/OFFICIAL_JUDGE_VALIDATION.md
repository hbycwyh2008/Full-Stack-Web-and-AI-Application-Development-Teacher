# 官方在线评测记录

核查日期：2026-12-08（北京时间）。源代码取自 `main` 的 25 份主例题 Notebook，共 77 个 Python 版本。每道题记录 Notebook blob SHA，用于追溯所查版本。原书 V1 和其他源代码均未修改。

**官方评测：0 次提交，0 条官方判定。** 表中「—」表示无提交数据。首轮候选依据 Notebook 的算法说明与已有本地测试选定，仍待官方验证。其余历史版本等首轮完成后再按教学价值和平台规则筛选。

- **DMOJ**：浏览器停在 Cloudflare 安全验证页，未能逐题核实语言菜单。官方 AI 政策禁止在评级比赛使用 AI、禁止使用评测资源训练 AI，并对所有用户设置提交限速。本文范围仅覆盖归档练习。尚未核实当前账号限额和归档批量提交规则。[AI 政策](https://dmoj.ca/post/292-dmoj-ai-policy) · [评测帮助](https://dmoj.ca/help/)
- **USACO**：下列 6 道原题均已核对为历史题，页面均提示登录后可在 Analysis Mode 提交。站点规则要求使用官方界面，禁止借助脚本提交。官方通用说明列出 Python 3.6.9，逐题下拉菜单仍待登录后确认。需要由用户在页面上手动提交。[官方规则](https://usaco.org/index.php?page=instructions)
- **Timus**：已核对归档题 2144（Cleaning the Room）和站点提交表单。表单提供 Python 3.12 x64、PyPy 3.10 x64，要求 JUDGE_ID。题面时限 0.5 秒、内存限制 256 MB，均为题目限制。[提交表单](https://acm.timus.ru/submit.aspx?space=1&num=2144) · [评测指南](https://acm.timus.ru/help.aspx?topic=judge)

本地 CI 单独记录：35 份 Notebook、77 版本、52,352 次高级比较、5 个预期历史失败、0 个未预期失败。[GitHub Actions 47941178414](https://github.com/hbycwyh2008/Full-Stack-Web-and-AI-Application-Development-Teacher/actions/runs/47941178414)

School Trip V1–V5 有可复现的浮点截断缺陷。单组输入依次为 `543`、`0.60 0.29 0.10 0.01`、`100`（完整输入重复 10 组）。V1–V5 得到 `NO`，预期 `YES`。V6 直接解析十进制比例为精确分数。

| 平台 | 题目数 | 版本数 | 官方提交 |
|---|---:|---:|---:|
| DMOJ | 18 | 59 | 0 |
| USACO | 6 | 16 | 0 |
| Timus | 1 | 2 | 0 |

### 1. Word Count

[Notebook](Chapter_01/01_Word_Count.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/dmopc15c7p2) · 源 blob `7c837d2447ac0306f9112a0200646235dd7123d5`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 2. Cone Volume

[Notebook](Chapter_01/02_Cone_Volume.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/dmopc14c5p1) · 源 blob `ef4cad611f744165026dd5b06c29e6bf6aeb20c0`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 3. Winning Team

[Notebook](Chapter_02/03_Winning_Team.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ccc19j1) · 源 blob `4c857b069ea149c2ca14d3ebb8ed2f075fbcdba4`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 4. Telemarketers

[Notebook](Chapter_02/04_Telemarketers.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ccc18j1) · 源 blob `d4bbcb5b13cb843acd0eccef56530d3c4ccc5e45`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V4 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 5. Three Cups

[Notebook](Chapter_03/05_Three_Cups.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/coci06c5p1) · 源 blob `2c815f598fd2948477073910283d353e914dc892`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V4 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 6. Occupied Spaces

[Notebook](Chapter_03/06_Occupied_Spaces.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ccc18j2) · 源 blob `84c22482ad5066a7a068a8e229d803578e92cb00`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 7. Data Plan

[Notebook](Chapter_03/07_Data_Plan.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/coci16c1p1) · 源 blob `508587c11d7d325c27e383cf1f3601aaf68d78a4`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 8. Slot Machines

[Notebook](Chapter_04/08_Slot_Machines.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ccc00s1) · 源 blob `170ef40010c7de1c265d6736bdaa79219ac3bcbe`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V4 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 9. Song Playlist

[Notebook](Chapter_04/09_Song_Playlist.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ccc08j2) · 源 blob `b4fbfbb52f81d47eed961300b4d5a8e40b8f11c4`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 10. Secret Sentence

[Notebook](Chapter_04/10_Secret_Sentence.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/coci08c3p2) · 源 blob `9d636da3024fec8d1dfb32d93f7bcc9fa4038f4c`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V4 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 11. Village Neighborhood

[Notebook](Chapter_05/11_Village_Neighborhood.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ccc18s1) · 源 blob `e527ec25a4232e93299d862c578455e30050b1c6`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V4 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V5 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 12. School Trip

[Notebook](Chapter_05/12_School_Trip.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ecoo17r1p1) · 源 blob `e9e3c211eb311088f1c33db3aae70279f7ec2531`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 已知浮点截断错误（本地 XFAIL） |
| V2 | 历史 | 未提交 | — | — | — | — | — | 已知浮点截断错误（本地 XFAIL） |
| V3 | 历史 | 未提交 | — | — | — | — | — | 已知浮点截断错误（本地 XFAIL） |
| V4 | 历史 | 未提交 | — | — | — | — | — | 已知浮点截断错误（本地 XFAIL） |
| V5 | 历史 | 未提交 | — | — | — | — | — | 已知浮点截断错误（本地 XFAIL） |
| V6 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 13. Baker Bonus

[Notebook](Chapter_05/13_Baker_Bonus.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ecoo17r3p1) · 源 blob `c24d247e86016fe826c6bb4adb65cf0be69ee997`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V4 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 14. Card Game

[Notebook](Chapter_06/14_Card_Game.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ccc99s1) · 源 blob `30a5fa1282d7e0b7a91476e166c9e06de9c6b2c9`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 15. Action Figures

[Notebook](Chapter_06/15_Action_Figures.ipynb) · [Timus 原题](https://acm.timus.ru/problem.aspx?space=1&num=2144) · 源 blob `45abb32991dc1d5f2e49bbb38c808ce533e07963`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | 待用户在 Timus 表单输入 JUDGE_ID |

### 16. Essay Formatting

[Notebook](Chapter_07/16_Essay_Formatting.ipynb) · [USACO 原题](https://usaco.org/index.php?page=viewproblem2&cpid=987) · 源 blob `49a51242aa75677d553c1517bf448d4fc9a3a31e`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Analysis Mode 需用户登录并手动提交 |

### 17. Farm Seeding

[Notebook](Chapter_07/17_Farm_Seeding.ipynb) · [USACO 原题](https://usaco.org/index.php?page=viewproblem2&cpid=916) · 源 blob `101b07f155bbccbc9343dedebdf56b7fecc0ce7c`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Analysis Mode 需用户登录并手动提交 |

### 18. Email Addresses

[Notebook](Chapter_08/18_Email_Addresses.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/ecoo19r2p1) · 源 blob `f60bb2f29b7319e5b0dbbf92fb9f5e4b4be28aa8`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 已有本地压力测试标记为低效，跳过 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 19. Common Words

[Notebook](Chapter_08/19_Common_Words.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/cco99p2) · 源 blob `5ec1be60fa81ce36e0021e3af17cfbef27ba2c35`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 20. Cities and States

[Notebook](Chapter_08/20_Cities_and_States.ipynb) · [USACO 原题](https://usaco.org/index.php?page=viewproblem2&cpid=667) · 源 blob `1392cb326319ef6c0f591c7573f9bd24ddc1bb74`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Analysis Mode 需用户登录并手动提交 |

### 21. Lifeguards

[Notebook](Chapter_09/21_Lifeguards.ipynb) · [USACO 原题](https://usaco.org/index.php?page=viewproblem2&cpid=784) · 源 blob `b32421d3a2626006b0685c1296f05748ff492ca0`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Analysis Mode 需用户登录并手动提交 |

### 22. Ski Hills

[Notebook](Chapter_09/22_Ski_Hills.ipynb) · [USACO 原题](https://usaco.org/index.php?page=viewproblem2&cpid=376) · 源 blob `6f91b6055bbdc05dd60f8ee73d93e1ee032144fe`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Analysis Mode 需用户登录并手动提交 |

### 23. Cow Baseball

[Notebook](Chapter_09/23_Cow_Baseball.ipynb) · [USACO 原题](https://usaco.org/index.php?page=viewproblem2&cpid=359) · 源 blob `e16fc2712c97640c0ec24461ff3118b5c9d61cf4`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 已有本地压力测试标记为低效，跳过 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 已有本地压力测试标记为低效，跳过 |
| V3 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V4 | 首轮候选 | 未提交 | — | — | — | — | — | Analysis Mode 需用户登录并手动提交 |

### 24. Longest Scarf

[Notebook](Chapter_10/24_Longest_Scarf.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/dmopc20c2p2) · 源 blob `f60ca86b8d5e989f0fc7198e28165aa1e39d2101`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |

### 25. Ribbon Painting

[Notebook](Chapter_10/25_Ribbon_Painting.ipynb) · [DMOJ 原题](https://dmoj.ca/problem/dmopc17c4p1) · 源 blob `76eda2bc2f415cb755399d067524d65157457163`

| 版本 | 优先级 | 官方判定 | Submission ID / 链接 | 语言 | 提交日期 | 用时 | 内存 | 未提交原因 |
|---|---|---|---|---|---|---|---|---|
| V1 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V2 | 历史 | 未提交 | — | — | — | — | — | 历史版本，待首轮后筛选 |
| V3 | 首轮候选 | 未提交 | — | — | — | — | — | Cloudflare 安全验证未通过，题目语言待核实 |
