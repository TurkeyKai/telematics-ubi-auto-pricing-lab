# Usage-Based Insurance (UBI) Auto Telematics Pricing Lab (`telematics-ubi-auto-pricing-lab`)

[![CI](https://github.com/TurkeyKai/telematics-ubi-auto-pricing-lab/actions/workflows/ci.yml/badge.svg)](https://github.com/TurkeyKai/telematics-ubi-auto-pricing-lab/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-7c2d12) ![Zero Dependencies](https://img.shields.io/badge/Dependencies-Zero%20(Stdlib%20Only)-15803d) ![LM Studio Ready](https://img.shields.io/badge/LM%20Studio-localhost%3A1234%2Fv1-c2410c)

> **UBI Auto Telematics + LM Studio** — Driving behavior risk scorer, Bühlmann credibility ($Z$) renewal pricing & local LM Studio underwriting brief

---

## Overview | 项目背景与核心定位

**English**: `telematics-ubi-auto-pricing-lab` is a clean, deterministic, zero-dependency Python repository (`src/telematics_ubi`) focused on **UBI Auto Telematics + LM Studio** (Usage-Based Insurance (UBI) auto telematics scorer, Buhlmann credibility rating & local LM Studio underwriting brief). Built for actuarial students (SOA / CAS / University of Toronto) and insurance risk practitioners translating IFRS 17, Solvency II, reserving, and credibility formulas into transparent production Python. Includes native **LM Studio (`http://localhost:1234/v1`)** local LLM commentary via `urllib.request` with an automatic deterministic offline fallback.

**中文说明**：`telematics-ubi-auto-pricing-lab` 是一个基于纯 Python 标准库（零第三方依赖）构建的专业开源项目（核心包 `src/telematics_ubi`），聚焦于 **UBI Auto Telematics + LM Studio**（Driving behavior risk scorer, Bühlmann credibility ($Z$) renewal pricing & local LM Studio underwriting brief）。面向精算专业同学（SOA / CAS / 多伦多大学精算方向）与保险风控实践者，将准备金评估、IFRS 17、Solvency II 资本要求、信度理论与寿险精算公式落地为透明可验证的 Python 模块。 原生支持本地 **LM Studio (`http://localhost:1234/v1`)** 大模型接入（仅使用标准库 `urllib.request`，未启动 LM Studio 时自动无缝切换至确定性离线专业备忘录）。

---

## Beginner Step-by-Step Walkthrough | 零基础中英双语分步详解

1. **Step 1 — Configure Model Inputs / 第一步：准备输入参数与样本数据**: Load built-in benchmark inputs or pass custom CLI parameters into `telematics_ubi.engine`.
2. **Step 2 — Execute Core Analytical Engine / 第二步：运行核心数理计算引擎**: Compute exact closed-form / numerical metrics with strict input validation (`ValueError` guards on invalid parameters).
3. **Step 3 — Inspect Warm Editorial SVG Report / 第三步：生成暖色调内联 SVG 可视化报告**: Render a standalone offline HTML dashboard (`docs/sample_ubi_report.html`) summarizing KPIs, tables, and vector charts.
4. **Step 4 — Local LM Studio Commentary (Optional) / 第四步：本地 LM Studio 智能解读（可选）**: Pass `--lm-studio` to query your local OpenAI-compatible model at `http://localhost:1234/v1`; when offline, the engine automatically produces a deterministic audit memo.

### How Beginners Should Read & Run This Project | 初学者源码阅读与学习路径

1. **Start with the Data Structures (`src/telematics_ubi/engine.py`) | 先看输入输出数据结构**：
   Read the `@dataclass` definitions first to see every input parameter and output metric with explicit Python type annotations. 先阅读 `@dataclass` 字段定义，明确模型的输入假设与输出指标含义。
2. **Trace the Mathematical Core (`src/telematics_ubi/engine.py`) | 逐步对照核心计算函数**：
   Follow the pure-Python formulas line by line—no hidden C extensions or black-box libraries obscure the math. 所有数理推导均使用 Python 标准库（如 `math`、`statistics`、`random`）逐行实现，方便与课本公式一一对照。
3. **Generate & Open the Visual Report (`docs/sample_ubi_report.html`) | 生成并查看可视化 HTML 报告**：
   Run the CLI with `--report` (or `--out-html`) and open `docs/sample_ubi_report.html` in any browser to see how parameter changes shift the SVG chart. 在浏览器中打开生成的 HTML 报告，直观观察参数变化对曲线与风险指标的影响。
4. **Read the Unit Tests as Worked Examples (`tests/`) | 将单元测试作为实战例题**：
   Every `test_*` method verifies an economic, actuarial, or boundary invariant (monotonicity, parity, conservation, or validation error). 每个单元测试都对应一个精算/量化性质（如单调性、平价关系、边界条件），可直接作为验证算例学习。

---

## Core Data Models & Public API | 核心数据结构与函数说明

### Data Models (`@dataclass`) | 数据结构
- **`DriverTelematics`** — Fields: `driver_id: str`, `base_annual_premium: float`, `miles_driven: float`, `hard_brakes_per_100mi: float`, `rapid_accel_per_100mi: float`, `night_driving_pct: float`, `speeding_pct: float`
- **`UBIPricingResult`** — Fields: `driver_id: str`, `safety_score: float`, `credibility_z: float`, `raw_telematics_factor: float`, `blended_relativity: float`, `final_annual_premium: float`, `discount_pct: float`, `tier: str`

### Key Functions | 核心接口函数
- **`price_ubi_driver(driver, credibility_k)`** (`src/telematics_ubi/engine.py`) — Score telematics behavior, apply Buhlmann credibility Z, and compute UBI renewal premium.
- **`query_lm_studio_ubi_brief(results, base_url, model, timeout)`** (`src/telematics_ubi/engine.py`) — Query local LM Studio for an InsurTech UBI fleet pricing & coaching summary.
- **`demo_driver_fleet()`** (`src/telematics_ubi/engine.py`) — Core routine in `engine.py`.
- **`generate_html_report(results, brief, mode, output_path)`** (`src/telematics_ubi/report.py`) — Core routine in `report.py`.

---

## CLI Reference & Quickstart | 命令行参数与快速运行

| Flag / 参数 | Default / 默认值 | Description / 说明 |
| :--- | :--- | :--- |
| `--lm-studio` | `False` | Query local LM Studio for pricing memo |
| `--lm-studio-url` | `'http://localhost:1234/v1'` | Model / runtime configuration parameter |
| `--model` | `'local-model'` | Model / runtime configuration parameter |
| `--report` | `None` | Model / runtime configuration parameter |

```bash
# 1) Run the analytical CLI & generate the warm SVG HTML report | 运行核心计算并生成 HTML 报告
PYTHONPATH=src python3 -m telematics_ubi --lm-studio --report docs/sample_ubi_report.html

# 2) Run the full zero-dependency unit test suite | 运行全部零依赖单元测试
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

---

## Unit Test Suite (6 Tests) | 单元测试覆盖清单

All tests run with **zero external packages** and zero network access (any local LM Studio HTTP calls are deterministically mocked in CI):

- `test_safe_high_mileage_driver_earns_discount` (`tests/test_ubi.py`) — Safe high mileage driver earns discount.
- `test_low_mileage_credibility_shrinks_toward_unity` (`tests/test_ubi.py`) — Low mileage credibility shrinks toward unity.
- `test_high_risk_driver_receives_surcharge` (`tests/test_ubi.py`) — High risk driver receives surcharge.
- `test_lm_studio_live_mock_and_offline_fallback` (`tests/test_ubi.py`) — Lm studio live mock and offline fallback.
- `test_invalid_inputs_raise_value_error` (`tests/test_ubi.py`) — Invalid inputs raise value error.
- `test_warm_svg_html_report_generation` (`tests/test_ubi.py`) — Warm svg html report generation.

---

## Project Structure | 项目目录结构

```text
telematics-ubi-auto-pricing-lab/
├── .github/workflows/ci.yml
├── .gitignore
├── LICENSE
├── README.md
├── docs/sample_ubi_report.html
├── pyproject.toml
├── src/telematics_ubi/__init__.py
├── src/telematics_ubi/__main__.py
├── src/telematics_ubi/cli.py
├── src/telematics_ubi/engine.py
├── src/telematics_ubi/report.py
├── tests/test_ubi.py
```

---

## License | 开源协议

Released under the [MIT License](LICENSE) · Created by **Kai Teng (滕凯)** — Actuarial Science Specialist & Statistics/Mathematics Minor @ University of Toronto ([turkeykai.github.io](https://turkeykai.github.io)).
