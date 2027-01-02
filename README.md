# UFO-TRADE Starter · Local-First Quantitative A-Share Review Architecture

[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](#)
[![Local-First BYOK](https://img.shields.io/badge/Architecture-Local--First%20BYOK-f59e0b)](#)
[![Zero Look-Ahead](https://img.shields.io/badge/Backtest-Zero%20Look--Ahead-10b981)](#)
[![Advisory-Free](https://img.shields.io/badge/Positioning-Analytics%20Software%20Only-6366f1)](#compliance-disclaimer--免责声明)

> **Stop letting LLMs hallucinate K-line indicators.**
> 面向 A 股复盘与量化研究者的 **纯本地（Local-First）· 纯 Python 确定性指标 + 无未来函数回测 + BYOK 双模型架构**。零服务器月租、零行情转售风险、100% 本地隐私。

![UFO-TRADE BYOK Deterministic Architecture](./assets/architecture_169.png)

---

## 🚀 Online Sandbox 2.0 & Waitlist / 在线交互试玩与预约

- 🧪 **[免安装浏览器在线试玩 Starter 2.0（六方资金博弈罗盘 / RRG 行业轮动回放 / 涨跌停精算 / 未来函数毒化测试）](https://ufo-trade.cloud.run/starter?utm_source=github)**
- 👉 **[30 秒加入 Waitlist（获取 Pro 本地部署包首发早鸟通知 / 定制咨询）](https://ufo-trade.cloud.run/?utm_source=github&utm_campaign=ufo_starter)**

---

## 1. Core Engineering Philosophy / 三大不可妥协的工程铁律

1. **Deterministic Python vs. LLM 解耦**：所有均线、缠论笔/中枢、ICT VOB 订单块、神奇九转、VRVP 筹码峰、国家队 6 宽基 ETF、题材 7 阶段周期象限与组合回测均由 **纯 Python 代码确定性计算**，严禁将原始 K 线丢给大模型估算数值。
2. **Strict Zero Look-Ahead（严禁未来函数）**：任何指标计算与历史回测强制经过 `timestamp <= as_of` 物理截断，内置未来函数回归校验（向历史序列末尾追加极端未来 K 线后，历史某时点计算结果必须完全一致）。
3. **100% Local-First + BYOK（零月租、守合规）**：用户自带 Gemini / DeepSeek / 本地免费 Ollama，运行于用户本地电脑或自有 Docker 环境；不提供收费荐股、不提供盘中喊单、不转售第三方商用实时行情。

---

## 2. Visual Previews / 真实终端与复盘海报输出

| 缠论 + ICT VOB + 神奇九转同屏 | 严格无未来函数 A 股组合回测 | 国家队 6 宽基 ETF 资金追踪 |
| :---: | :---: | :---: |
| ![Chart Showcase](./assets/chart_showcase.png) | ![Backtest Showcase](./assets/backtest_showcase.png) | ![National Team Showcase](./assets/national_team_showcase.png) |

---

## 3. What's Included in This Free Starter / 本开源仓库包含什么？

本仓库为轻量级工程演示包，开箱即用、零第三方依赖：

- [`starter/zero_lookahead_guard.py`](./starter/zero_lookahead_guard.py)：A 股全板块涨跌停精确计算（主板 ±10% / 创业板·科创板 ±20% / 北交所 ±30% / ST ±5%，精确四舍五入至分）+ 未来函数物理截断与自动化回归验证器。
- [`starter/byok_prompt_template.md`](./starter/byok_prompt_template.md)：将确定性 JSON 快照安全喂给本地 Ollama / BYOK 大模型的结构化复盘 Prompt（内置禁用词护栏，杜绝大模型编造点位或输出违规荐股措辞）。
- [`tests/test_zero_lookahead.py`](./tests/test_zero_lookahead.py)：可直接用 `pytest` 运行的离线单元测试。

### Quick Run / 10 秒体验
```bash
python3 starter/zero_lookahead_guard.py
pytest -q
```

---

## 4. Open-Core Editions / 版本对比

| 能力维度 | 🌱 Free Starter（本仓库） | 💎 Pro 本地版（BYOK 买断） | 🛠️ B 端 / 博主 / 团队定制 |
| :--- | :---: | :---: | :---: |
| A 股涨跌停与无未来函数校验脚本 | ✅ | ✅ | ✅ |
| 结构化复盘防幻觉 Prompt 模板 | ✅ | ✅ | ✅ |
| 缠论 + VOB + 神奇九转 + VRVP 原生终端 | — | ✅ | ✅ |
| 国家队 6 宽基 + 题材 7 阶段象限 + 连板天梯 | — | ✅ | ✅ |
| 组合级 T+1 回测（含滑点压测 & 牛熊拆解） | — | ✅ | ✅ |
| 一键导出 3:4 / 长图 / 16:9 脱敏复盘海报 | — | ✅ | ✅ 白标品牌定制 |
| 自有通达信公式转 Python 回测 & 专属交付 | — | — | ✅ |

---

## Compliance Disclaimer / 免责声明

> **English**: UFO-TRADE is strictly a local data visualization, historical statistics, and post-market review software tool operating under a Bring-Your-Own-Key (BYOK) model. It does **not** constitute investment advice, stock recommendations, trading signals, or return guarantees.
>
> **中文**：本仓库及相关工具严格定位于「公开盘面数据可视化、历史形态统计与复盘效率软件工具」，不构成任何证券投资建议、买卖指导或收益承诺。股市有风险，决策须谨慎。
