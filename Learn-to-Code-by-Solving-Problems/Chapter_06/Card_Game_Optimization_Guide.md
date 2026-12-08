# Problem 14 — Card Game | Optimization Map & Visual Teacher Guide

> **Teacher Handbook · Midnight Ocean**  
> 原书第六章 *Designing Programs with Functions*。先讲书中 V1，再由学生自己发现重复逻辑，最后扩展到对象建模、预处理与流式状态机。

[**Open the complete six-version Jupyter notebook**](14_Card_Game.ipynb) · [Official judge problem](https://dmoj.ca/problem/ccc99s1)

## 一、所有值得讨论的优化方向

| # | Direction | 具体思考与训练目的 | V |
|---:|---|---|---|
| 1 | **Control flow simplification** | 减少重复分支；用 early return/continue；区分跳出循环与结束函数 | V3 |
| 2 | **Boolean logic** | 用 `all` / `any` / `not` 表达“全部无高牌”；反例验证 | V2/V3 |
| 3 | **Function abstraction** | `no_high` → `points_for_card`，参数/返回值清晰化 | V1–V3 |
| 4 | **Data abstraction** | `card -> points` 字典代替四段硬编码条件 | V2–V6 |
| 5 | **Mathematical abstraction** | `i % 2` 判断玩家，`i+1:i+1+k` 推导切片范围 | V2–V6 |
| 6 | **Pure functions** | 将解题逻辑与输入输出分离，更容易单元测试 | V3 |
| 7 | **OOP / encapsulation** | `CardGame` 持有状态与行为；不为 OOP 而堆叠多余的类 | V4 |
| 8 | **Representation** | 保留整副牌，推进索引而不是反复 `pop(0)` | V1–V5 |
| 9 | **Preprocessing** | 最近高牌位置表 `next_high[i]`，将重复查询变为直接比较 | V5 |
| 10 | **Streaming / online algorithm** | 逐张读取，不存整个牌组，降低工作空间到 O(1) | V6 |
| 11 | **State machine / deferred scoring** | pending 候选，遇高牌作废、普通牌倒计时 | V6 |
| 12 | **Testing / differential verification** | 单版本用例、完整 52 张牌、构造牌组与随机对照 | All |
| 13 | **Output and I/O separation** | 返回完整结果或实时输出；按需求选择 | V3/V4/V6 |
| 14 | **Complexity / trade-off analysis** | 区分代码可维护性与真正节省时间、空间 | All |

> **正确结论：** V1 已经是 O(n) 时间（高牌最多检查后面四张）。V5 不是渐近时间优化；V6 的明显不同是 O(1) 工作空间且不保存整副牌。V4 更好组织状态，但不意味着更快。

## 二、版本路线（保留作者原书为 V1）

| Version | 核心差异 | 课堂用途 |
|---|---|---|
| V1 | Textbook Listing 6-1：`no_high` + 条件分支 | **必须先教**，保持原书代码原样 |
| V2 | Dictionary + `points_at` + `all` + `i % 2` | 从分支规则发现数据和函数抽象 |
| V3 | Early Return + `any` + Pure Function | 增强控制流与单元测试能力 |
| V4 | `CardGame` OOP | 对象持有 deck/scores/events、方法负责逻辑 |
| V5 | Nearest-high preprocessing | 预处理 + O(1) 单次查询 |
| V6 | Streaming + pending | 在线算法、状态机、延迟判定、O(1) 工作空间 |

完整、独立可运行的六份 Python 源代码在 [Card Game Notebook](14_Card_Game.ipynb) 中，每个版本可用相同的输入测试。

## 三、V4 OOP 流程图

![V4 CardGame OOP flow](visuals/14_Card_Game_V4_OOP.svg)

[单独打开 V4 OOP SVG](visuals/14_Card_Game_V4_OOP.svg)

教学重点：解释 `__init__` 是建立对象的初始状态；`points_at(i)` 只负责局部规则；`play()` 负责遍历与累计分数。为什么对象重新运行时需要重置分数和事件？因为同一个对象不应继承上一轮游戏的结果。

## 四、V5 预处理流程图

![V5 Nearest High Card preprocessing flow](visuals/14_Card_Game_V5_Preprocessing.svg)

[单独打开 V5 Preprocessing SVG](visuals/14_Card_Game_V5_Preprocessing.svg)

**数学判定：** `p = POINTS.get(deck[i], 0)`，此高牌得分的必要且充分条件是：

1. `p > 0`；
2. `i + p < n`（后面有足够的牌）；
3. `next_high[i] > i + p`（高牌不出现在检查区间）。

从右向左扫描时先赋 `next_high[i] = nearest`，再根据 `deck[i]` 是否为高牌更新 `nearest`；这样索引保持“严格在右侧”的含义。

**复杂度：** O(n) 时间，额外 O(n) 空间。学习目的是预处理和快速区间查询，而不是宣称速度胜过原书。

## 五、V6 流式处理与延迟判定流程图

![V6 Streaming state machine flow](visuals/14_Card_Game_V6_Streaming.svg)

[单独打开 V6 Streaming SVG](visuals/14_Card_Game_V6_Streaming.svg)

保存的状态只有：`pending = (player_index, award, remaining)`。新的普通牌减少 `remaining`；当它降为零时，分数才正式确认。新的高牌将取消上一张高牌尚未完成的机会，然后创建自己的候选。输入结束时没有完成的候选不计分。

| 新读到 | pending 后的状态 | 输出 |
|---|---|---|
| queen (A) | (A, 2, 2) | 无 |
| three (B) | (A, 2, 1) | 无 |
| seven (A) | None | A +2 |
| king (B) | (B, 3, 3) | 无 |
| nine (A) | (B, 3, 2) | 无 |
| jack (B) | (B, 1, 1) | King 机会作废 |
| eight (A) | None | B +1 |

**复杂度：** O(n) 时间、O(1) 工作空间；输出来一条打印一条，不先存入 events 列表。

## 六、How to test one version / 只测试一个版本

1. 在 Jupyter 里 **Restart Kernel**；
2. 运行 Notebook 中的 `run(source, data)` 和 `sample_input` 两个辅助单元；
3. 只运行选择的 **Vx 定义单元**；
4. 运行 `cases = ...` 测试数据单元；
5. 只运行紧跟测试区的 **Test Vx only** 代码单元；
6. 最后才选做 **Run All**：六版本交叉测试和固定种子随机合法牌组测试。

测试对象是输入 52 行的完整程序。书中 10 张牌片段只用于课堂演示，不能直接当成 52 行的评测输入。

## 七、课时建议

本周 ACSL 冲刺：V1 → V2/V3 为主，着重函数接口与条件判断。考试之后将 V4–V6 作为高级编程/算法思维研讨，比较设计简洁性、复杂度和状态表达。**不要求每名学生独立写出六个版本**。

## 验证范围

本版本配套 Notebook 有固定完整牌组用例和固定随机种子的差分测试，并通过 GitHub Actions 的 Python 校验；没有声称已经获得 DMOJ 官方 AC。Markdown 与 SVG 均作为可以独立打开的仓库文件保留，避免只有 Jupyter 输出而图片无法定位。
