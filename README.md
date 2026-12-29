# Usage-Based Insurance (UBI) Auto Telematics Pricing Lab (`telematics-ubi-auto-pricing-lab`)

> **Beginner-Friendly Bilingual Guide (English Primary + 中文详解)**  
> A **zero-dependency** InsurTech P&C auto ratemaking engine combining **telematics driving behavior scoring** (hard braking, rapid acceleration, night driving, speeding), **Bühlmann Credibility ($Z = \frac{m}{m + K}$)** mileage weighting, renewal premium relativities, and native **local LM Studio (`http://localhost:1234/v1`)** actuarial briefs.  
> 零依赖车险 UBI 车联网精算定价引擎：结合急刹/急加速/夜间驾驶/超速行为评分与 **Bühlmann 信度理论 ($Z=\frac{m}{m+K}$)**，自动测算续保折扣与加费，并原生接入本地 **LM Studio** 生成精算简报。

---

## Step-by-Step Quickstart | 零基础分步运行指南

```bash
git clone https://github.com/TurkeyKai/telematics-ubi-auto-pricing-lab.git
cd telematics-ubi-auto-pricing-lab
PYTHONPATH=src python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m telematics_ubi --report docs/sample_ubi_report.html
open docs/sample_ubi_report.html
```

---

## Author | 作者

**Kai Teng (滕凯)** — Honours B.Sc. Specialist in Actuarial Science, University of Toronto · SOA Affiliate Member · [Portfolio](https://turkeykai.github.io)
