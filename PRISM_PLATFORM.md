<p align="center">
  <img src="assets/axiomprism_3d_hero.png" alt="axiomPRISM 2.0.0 Institutional Agency MBS, REMIC & MSR Platform" width="78%" />
</p>

# `axiomPRISM™ 2.0.0` — Institutional Agency MBS, REMIC, Hybrid IRD & MSR Platform

**Enterprise Software Licensing & Independent Quantitative Advisory · December 2026 Release · By Donald A Kayum, MA(Oxon) ACA**

---

## Bridging Reference Theory to Eight-Desk Production Scale

While **Volumes I & II** establish the complete mathematical and desk-execution framework—and the private companion labs illustrate core equations on small synthetic cohorts—running an active **Agency MBS trading desk, bank `ALM` / Treasury book, mortgage REIT, `MSR` servicing portfolio, or `SR 11-7` / `SR 26-2` / `PRA SS1/23` model-validation program** requires industrial throughput, live security coverage, and auditable governance.

**`axiomPRISM™ 2.0.0`** (including the **`MSR v2.3`** & Hybrid IRD upgrade) is the commercial eight-desk institutional valuation, structuring, hedging, and model-risk platform built directly on the unified post-LIBOR architecture of *Volumes I & II*.

---

## Eight-Desk Unified Institutional Architecture

All eight production workstations share a single pure-`float64` `NumPy`/`Numba` valuation engine (zero deep-learning framework overhead, sub-5ms pathwise valuation with exact reverse-mode sensitivities), synchronized market-data services, and deterministic audit trails:

| Desk | Operational Focus | Key Production Deliverables |
| :---: | :--- | :--- |
| **Desk 01** | **TBA & Specified Pools** | Live 12-contract `3F-BGM` `FNCL`/`G2SF` stacks, 5-sieve `W2D`/`CTD` waterfall, double-story sub-additive pay-ups, dollar-roll specialness, and batch `BWIC` screening |
| **Desk 02** | **CMO / REMIC Trading** | Compiled prospectus waterfall execution across `1,385+` real `FNR`/`FHR`/`GNR` deals (`348,000+` tranches) with `< 1e-10` monthly cash-flow conservation |
| **Desk 03** | **CMO Structuring & RCR** | Interactive `TBA`-to-`REMIC` structuring, `PAC`/`TAC`/`NAS`/`VADM`/`Z`/Floater/Inverse classes, `RCR`/`MACR`/`MX` recombination arbitrage & `FFIEC ±300 bps` screens |
| **Desk 04** | **MSR Trading & Hedging (`MSR v2.3`)** | Canonical `GSE` vs. `GNMA` & Non-Judicial vs. Judicial servicing physics, 240-month single-engine parity across MTM & Bulk/`ESS`/Co-Issue Pro Forma, `SABR` PDE option frontier & `T+1` Cash VM survival matrix |
| **Desk 05** | **Portfolio ALM & CUSIP Pricer** | CUSIP pass-through/wrapper/`ARM` valuation, interactive $\mathbb{P}$- vs. $\mathbb{Q}$-measure S-curves, deterministic vs. stochastic CPR, 5-layer pricing uncertainty & Entropic `MRVA` |
| **Desk 06** | **Quantitative Research Lab** | Clean-room 4-channel loan-level competing hazards, multi-moment quadrature, deterministic closing-day & 6-week rate-lock lag calibration, and monotone glass-box estimation |
| **Desk 07** | **MRM Governance & Surveillance** | Three-pillar backtesting (`BKT-1/2/3`), 6-sleeve Adams-MacKay `BOCPD` + 3-month localized drift gating, Beta-Binomial `P3-C` dispersion audits & monthly regulatory PDFs |
| **Desk 08** | **Model Eval & Shadow** | Parallel challenger-vs.-champion shadow verification (`10/10` exit gates), warped $C^2$ multi-dimensional risk cubes, `FRTB MAR32` Hybrid HVaR/ES & multi-deal stress sweeps |

---

## Core Quantitative & Engineering Capabilities (`v2.0.0`)

### 1. Clean-Room 4-Channel Prepayment Physics & Full Agency Collateral Coverage
- **Four-Channel Competing Hazards & Multi-Moment Quadrature:** Separates Voluntary Refinancing, Housing Turnover, Partial Curtailment, and Involuntary Delinquency / Ginnie Mae `EBO` buyouts with exact multi-moment loan-level quadrature, deterministic U.S. business closing-day normalization (`n_closing_days / 21`), and causal 6-week primary mortgage rate-lock lags (`0` monotonicity violations across `−400..+400 bps`).
- **Blind Out-of-Sample Performance:** Wins **`9 / 9` blind 18-month out-of-sample sleeves** (`54.6%` single-pool / `59.8%` 4-channel OOT $R^2$, `2.18%` `>= 6M` survival MAE) while reducing proper `CRPS` error by **`38.5%`** and restoring nominal 90% coverage from `74.2%` to **`89.4%`**.
- **Complete Collateral & Wrapper Coverage:** `UMBS` (`30Y`, `20Y`, `15Y`, `10Y`), `GNMA I & II`, `UMBS Supers`, `FNMA Megas`, `FHLMC Giants`, `GNMA Platinums`, modified/reperforming pools (`RPL`), and post-LIBOR `SOFR` / `CMT` Agency Hybrid `ARM`s (`7/7` hard monotonic economic constraints).

### 2. Smooth $C^2$ Calibration, Sub-5ms Adjoint Greeks & 5-Layer Pricing Uncertainty
- **Smooth Orthogonal $\mathbb{Q}$-Measure Calibration:** Orthogonal smooth S-curves and $C^2$ Gaussian-process parameter allocation deliver **`0.9883` unseen holdout price $R^2$** and **`0.498y` OAD MAE** (`N = 1,224` pools) while eliminating decision-tree convexity kinks.
- **Single-Pass Reverse-Mode Sensitivities:** Exact forward-month payment-delay discounting and zero terminal principal-cutoff leaks deliver simultaneous `PV`, `WAL`, `1Y CPR`, `OAD`, `OASD`, `9`-pillar par `SOFR` `KRD`s, and calibration gradients in **`~4.2 ms`** (`< 1e-6` parity vs. central finite differences), with explicit raw decimal and street `/100` `OAC` conventions.
- **5-Layer Pricing Uncertainty & Entropic `MRVA`:** Combines coupled CIR stochastic prepayment volatility, a positive-weight 7-point Unscented Transform, strictly non-negative skew-aware Entropic `MRVA` (`ASC 820` / `CRR AVA`), deep-premium duration guards, and zero-double-counting 4-bucket `OAS` attribution.

### 3. Three-Agency CMO / REMIC & Strip Studio (`FNR` · `FHR` · `GNR`)
- **Compiled Prospectus Bytecode Waterfalls:** Executes real `FNMA`, `FHLMC`, and `GNMA` REMIC prospectus rules across **`1,385+` real deals (`348,000+` tranches)**—covering `SEQ`, `PAC`/`TAC` (`I` & `II`), Companion/Support, `VADM`, `NAS`, `Z`-Accrual, Capped `SOFR` Floaters, Inverse Floaters, Notional Inverse `IIO`s, and Trust `IO`/`PO` strips with `< 1e-10` monthly cash-flow conservation.
- **Exchangeable `RCR` / `MACR` / `MX` Arbitrage & Decrement Gates:** Machine-precision recombination parity and automated issuance-to-seasoned prospectus decrement `WAL` verification.

### 4. Institutional `MSR v2.3`, Hybrid QuantLib/Numba IRD & Capital Survival Suite
- **Canonical Agency & Judicial Splits + Single-Engine Parity:** Full `GSE` vs. `GNMA` and Non-Judicial vs. Judicial foreclosure/advancing splits (`4`-month GSE stop-advance vs. uncapped GNMA advancing & `EBO` optionality), 120-month 6-way expense attribution, Servicing Tail-Drag Crossover, GAAP (`0%`) vs. Economic Retention (`35%`) hedge-mismatch bridge, and exact **`$0.000M` 240-month cash-flow parity** between Mark-to-Market valuation and Commercial Bulk / Excess-Strip (`ESS`) / Co-Issue Acquisition Pro Forma.
- **Hybrid QuantLib + Numba IRD & Agency TBA Engine:** Anchored to daily `SOFR` discount factors (`18,000+` nodes), a **`91 / 91` butterfly-free Pure Normal `SABR (β = 0)` 1D PDE skew engine (`0.35 bp` RMSE)**, Global Regularized RFR Caplet Strip (`1.03 bp` ATM RMSE), `12` live `3F-BGM` Agency TBAs, and a 6-structure Option Strike & Collar Carry Frontier.
- **Non-Linear `T+1` Cash VM Trap & Two-Sided Enterprise Survival Matrix:** Explicitly separates long-option **`$0` selloff Cash VM** from symmetric Swap/TBA margin calls, simultaneously modeling rally warehouse borrowing-base calls + GNMA advancing drains against selloff Cash VM + **`Basel III` `25%` CET1 cliff** + **`GNMA APM 22-09` `6%` RBCR**.

### 5. Closed-Loop MRM Governance & `FRTB MAR32` Readiness
- **Three-Pillar Backtesting & Multi-Sleeve `BOCPD`:** Automated `BKT-1/2/3` validation across `1.85M` pool-months, 6-sleeve conjugate Normal-Inverse-Gamma `BOCPD` (`h = 1/18`) with 3-month localized drift gating, Beta-Binomial `P3-C` overdispersion diagnostics, `FRTB MAR32` Hybrid Historical VaR/ES, and monthly regulatory PDF packs aligned with `FRB SR 11-7`, `SR 26-2`, `UK PRA SS1/23`, `OCC 2026-13`, `ASC 310-20`, `ASC 860-50`, and `FFIEC ±300 bps`.

---

## Three-Tier Ecosystem Comparison

| Capability Dimension | Private Companion Labs (`Labs 01–08`) | *Agency MBS* Volumes I & II (`584` pp.) | **`axiomPRISM™ 2.0.0`** Enterprise Platform & Advisory |
| :--- | :--- | :--- | :--- |
| **Access Model** | Controlled Verified-Reader / Faculty Access | Print Hardcover / Paperback, Kindle & Team Digital | Commercial Institutional License / Advisory |
| **Target Use Case** | University `MFE` coursework & intuition | Complete mathematical & desk reference | Eight-desk live trading, `ALM`, `MSR v2.3` hedging & `MRM` |
| **Collateral Scope** | `12` synthetic `CSV` teaching pools | Full `UMBS`, `GNMA I/II`, `ARM`, Wrapper & `MSR` theory | Full live Agency `CUSIP` universe, 4-Ch hazards & servicing tapes |
| **CMO / REMIC Scope** | `1` stylized `5`-class classroom trust | Full `SEQ`/`PAC`/`NAS`/`IIO`/`RCR` & seasoned drift math | Compiled `FNR`/`FHR`/`GNR` studio (`1,385+` deals, `348k+` tranches) |
| **IRD, MSR & Uncertainty** | Stylized 9-bucket Explain & `MSR` intro | `ASC 310-20`/`860-50`, `FFIEC`, `MAR32`, `SR 26-2`, Euler `ES` | Pure Normal `SABR` PDE (`0.35 bp`), `T+1` Cash VM trap, 5-layer `MRVA` & `6`-sleeve `BOCPD` |

---

## Institutional Demos, Model Validation & Advisory Engagements

Led by **Donald A Kayum, MA(Oxon) ACA** (four decades across JPMorgan, Credit Suisse, ABN Amro, HSBC, and independent U.S. & European advisory—spanning fixed income & commodities in the 1980s–early 1990s, interest rate & credit derivatives through the 1990s–2000s, and credit derivatives, structured credit & asset-backed securities from the late 2000s to date), institutional engagements are available across four tracks:

1. **`axiomPRISM™ 2.0.0` Platform Demonstrations & Enterprise Licensing** (Eight-desk walkthroughs covering TBA/Spec Pools, REMIC Trading/Structuring, `MSR v2.3` + Hybrid IRD/SABR, Portfolio ALM, and MRM Governance)
2. **Independent Model Risk Validation & Benchmarking** (`FRB SR 11-7` / `SR 26-2`, `PRA SS1/23`, `OCC 2026-13`, `FHFA AB 2017-03`, and `FRTB MAR32 PLA` shadow-model benchmarking)
3. **Portfolio, `REMIC` & `MSR` Valuation & Capital Advisory** (`ASC 860-50` fair-value governance, `ASC 310-20`, `ASC 820`/`AVA`, `FFIEC ±300 bps`, `Basel III` / `GNMA RBCR`)
4. **Structured-Mortgage & Fixed-Income Litigation / Expert Witness Support**

To schedule an executive walkthrough of **`axiomPRISM™ 2.0.0`** or discuss an advisory engagement, open a request via **[Institutional Inquiry Form →](https://github.com/dkayum62/agency-mbs/issues/new?template=02_prism_and_desk_licensing.yml)**.
