<div align="center">

<img src="assets/hero_books_and_prism_banner.png" alt="Agency MBS Volumes I & II and axiomPRISM 2.0.0 Institutional Platform — Donald A Kayum, MA(Oxon) ACA" width="100%" />

<br/>

[![Showcase Website](https://img.shields.io/badge/Web%20Portal-Books%20%26%20axiomPRISM%202.0.0-C9A24B?style=for-the-badge)](https://donaldkayum.com/agency-mbs/)
[![Platforms & Research](https://img.shields.io/badge/Donald%20A%20Kayum-Platforms%20%26%20Research-1E416E?style=for-the-badge)](https://donaldkayum.com/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Donald%20Kayum-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/donald-kayum-3bb85a83/)
[![Order Volume I on Amazon](https://img.shields.io/badge/Amazon-Volume%20I%20(US%20%2F%20UK)-FF9900?style=for-the-badge&logo=amazon&logoColor=white)](https://amazon.com/dp/1065636415)
[![Order Volume II on Amazon](https://img.shields.io/badge/Amazon-Volume%20II%20(US%20%2F%20UK)-FF9900?style=for-the-badge&logo=amazon&logoColor=white)](https://amazon.com/dp/106563644X)
[![Amazon Author Page](https://img.shields.io/badge/Amazon-Author%20Page-232F3E?style=for-the-badge&logo=amazon&logoColor=white)](https://amazon.com/author/donaldkayum)
[![57 Chapters](https://img.shields.io/badge/Two--Volume%20Set-57%20Chapters%20%C2%B7%20774%20pp.-0C1D36?style=for-the-badge)](BOOK_CONTENTS.md)
[![axiomPRISM 2.0.0](https://img.shields.io/badge/Enterprise%20Suite-axiomPRISM%202.0.0%20%C2%B7%20MSR%20v2.3-A63827?style=for-the-badge)](PRISM_PLATFORM.md)
[![Request Lab Access](https://img.shields.io/badge/Companion%20Labs-Request%20Reader%20%2F%20Faculty%20Access-1B6B5A?style=for-the-badge)](https://github.com/dkayum62/agency-mbs/issues/new?template=01_companion_lab_access.yml)
[![12-Week Syllabus](https://img.shields.io/badge/MFE%20%26%20Desk%20Course-12--Week%20Syllabus-1E416E?style=for-the-badge)](SYLLABUS.md)

</div>

---

## Official Portal: *Agency MBS* (Volumes I & II) & The `axiomPRISM™ 2.0.0` Platform

Authored by **Donald A Kayum, MA(Oxon) ACA**, this repository serves as the official public portal for a unified **three-tier quantitative fixed-income ecosystem** spanning U.S. Single-Family Agency Pass-Throughs (`UMBS`, `FNMA`, `FHLMC`, `GNMA I & II`), Specified Pools, `IO`/`PO` Strips, Three-Agency `CMO`/`REMIC` Waterfalls, Hybrid Interest Rate Derivatives (`IRD`), and Mortgage Servicing Rights (`MSRs`):

| Tier | Offering | Access & Audience |
| :--- | :--- | :--- |
| **Tier 1 · Companion Python Labs** | **8 Verified-Access Jupyter Notebooks + [12-Week Syllabus](SYLLABUS.md)** | **Controlled Reader & Faculty Access:** Self-contained `NumPy` / `SciPy` labs illustrating core mathematical laws across Volumes I & II. **[Request Access →](https://github.com/dkayum62/agency-mbs/issues/new?template=01_companion_lab_access.yml)** |
| **Tier 2 · Two-Volume Reference** | ***Agency MBS* — Volumes I & II** *(`57` Chapters · `774` Print pp. · `87` Figures & Plates)* | **Print Hardcover / Paperback, Kindle & Team Digital Packs:** Complete post-LIBOR theory, behavioral physics, `8`-ch. `MSR`/pipeline manual, prospectus `REMIC`s & Re-REMICs, `GAAP`/`FFIEC`/`MAR32` governance & playbooks. **[Explore All 57 Chapters →](BOOK_CONTENTS.md)** |
| **Tier 3 · Enterprise Platform** | **[`axiomPRISM™ 2.0.0` Eight-Desk Suite & Advisory](PRISM_PLATFORM.md)** | **Commercial License & Independent Advisory:** Eight live desks covering `CUSIP` pass-throughs/wrappers/`ARMs`, `1,385+` real `FNR`/`FHR`/`GNR` `REMIC` trusts (`348k+` tranches), `MSR v2.3` + `SABR` PDE hedging, 5-layer pricing uncertainty, and `SR 11-7` / `SR 26-2` / `SS1/23` validation. **[Request Briefing →](https://github.com/dkayum62/agency-mbs/issues/new?template=02_prism_and_desk_licensing.yml)** |

---

## What's New in `axiomPRISM™ 2.0.0` (December 2026 Release)

<p align="center">
  <img src="assets/showcase_v200_platform_benchmarks.png" alt="axiomPRISM 2.0.0 Out-of-Sample Prepayment Validation and MSR v2.3 T+1 Cash VM Frontier" width="100%" />
</p>

- **Clean-Room 4-Channel Loan-Level Prepayments & Multi-Moment Quadrature:** Separates Voluntary Refinancing, Turnover, Curtailment, and Involuntary `EBO` buyouts with deterministic business closing-day scaling and 6-week rate-lock lag physics—winning **`9 / 9` blind 18-month out-of-sample sleeves** (`59.8%` 4-channel OOT $R^2$, `2.18%` `>= 6M` survival MAE, `0` monotonicity violations across `−400..+400 bps`).
- **Smooth $C^2$ Risk-Neutral Calibration & 5-Layer Pricing Uncertainty:** Orthogonal smooth S-curves and $C^2$ Gaussian-process parameter allocation deliver `0.9883` unseen holdout price $R^2$ (`0.498y` OAD MAE, `N = 1,224`), wrapped in coupled CIR prepayment volatility, a positive-weight 7-point Unscented Transform, strictly non-negative skew-aware Entropic `MRVA` (`ASC 820` / `CRR AVA`), and zero-double-counting 4-bucket OAS attribution.
- **Institutional `MSR v2.3` & Hybrid QuantLib/Numba IRD Engine:** Canonical `GSE` vs. `GNMA` and Non-Judicial vs. Judicial servicing physics with exact `$0.000M` 240-month parity across Mark-to-Market and Commercial Bulk / `ESS` / Co-Issue Acquisition Pro Forma, `91/91` butterfly-free Pure Normal `SABR (β = 0)` PDE skew (`0.35 bp` RMSE), Global Regularized RFR Caplet Strip (`1.03 bp`), non-linear `T+1` Cash VM liquidity trap analysis (`$0` selloff VM on long options), and a Two-Sided Enterprise Survival Matrix (`Basel III` `25%` CET1 cliff + `GNMA APM 22-09` `6%` RBCR).
- **Closed-Loop MRM Surveillance & Eight-Desk Production Architecture:** Eight integrated desks (`TBA`, `REMIC Trading`, `REMIC Structuring`, `MSR v2.3`, `Portfolio ALM`, `Quant Lab`, `MRM Governance`, `Model Eval`) verified with 6-sleeve Bayesian Online Changepoint Detection (`BOCPD`), 3-month localized drift gating, `−38.5%` proper `CRPS` reduction (`89.4%` nominal 90% coverage), and `FRTB MAR32` Hybrid Historical VaR/ES.

---

## Why Domain Physics Matters on an Agency MBS Desk

<p align="center">
  <img src="assets/showcase_monotone_vs_trees_and_remic.png" alt="Monotone Projection vs Step-Trees on MBS OAC and Agency REMIC PAC Collar Conservation" width="100%" />
</p>

- **Left (`Lab 03` · Vol. I Ch. 9–11 & Ch. 24):** Unconstrained decision trees (`XGBoost` / random forests) fit piecewise-constant leaves with zero slope inside leaves and discontinuous jumps at split thresholds—corrupting finite-difference Option-Adjusted Convexity (`OAC`) and failing Basel `FRTB MAR32` P&L Attribution (`PLA`) gates. Shape-constrained monotone surfaces restore clean institutional Greeks.
- **Right (`Lab 07` · Vol. I Ch. 21–23 & Vol. II Ch. 18–23):** Agency `REMIC` waterfalls slice timing and caplet optionality across `PAC`, `Support`, `Z`, `SOFR Floater`, and `Inverse IO` habitats while conserving `100%` of monthly collateral principal, interest, and arbitrage-free market value (`< 1e-10` in production, `< 1e-13` in synthetic lab benchmarks).

---

## The Two-Volume Reference Series (`57` Chapters · `774` Print Pages)

<table>
<tr>
<td width="50%" valign="top">

### Volume I — Core Quantitative Treatise
***Agency MBS: Markets, Modeling, Valuation, and Risk***  
*From Borrower Behavior to Portfolio Risk*
- **Scope:** `27` Chapters (`7` Parts) · `5` Appendices · `410` Print pp. (`7.0 × 10.0 in`) · `30` Vector Figures
- **Hardcover ISBN-13:** `978-1-0656364-0-3` ([Amazon US](https://amazon.com/dp/1065636407) · [Amazon UK](https://amazon.co.uk/dp/1065636407))
- **Paperback ISBN-13:** `978-1-0656364-1-0` ([Amazon US](https://amazon.com/dp/1065636415) · [Amazon UK](https://amazon.co.uk/dp/1065636415))
- **Digital PDF / Kindle:** `978-1-0656364-2-7` · Kindle `B0H6LZPSTT` ([Amazon US](https://amazon.com/dp/B0H6LZPSTT) · [Amazon UK](https://amazon.co.uk/dp/B0H6LZPSTT))
- **Highlights:** `UMBS`/`GNMA` calendars & float · `SOFR` `OIS` stripping & `3F Displaced BGM` · Equity/`PMI`/`MIP` (`HUD ML 2023-05`) · Glass-box monotone prepayment lattices, jump `PIDE`s & Empirical Bayes · `Supers`/`Platinums`, `SOFR ARMs` & `5`-state `EBO`s · $\mathbb{P}\to\mathbb{Q}$ `OAS` calibration · `REMIC` algebra · `SR 26-2`, `MAR32`, `ASC 310-20`, `Basel III 250% RWA` & Euler `RAROC`.

</td>
<td width="50%" valign="top">

### Volume II — Applied Industrial Desk Manual
***Agency MBS: Convexity on the Desk***  
*Trading, Financing, Structuring, Servicing, and Hedging*
- **Scope:** `30` Chapters (`5` Parts) · `3` Appendices · `364` Print pp. (`7.0 × 10.0 in`) · `57` Figure Plates
- **Hardcover ISBN-13:** `978-1-0656364-3-4` ([Amazon US](https://amazon.com/dp/1065636431) · [Amazon UK](https://amazon.co.uk/dp/1065636431))
- **Paperback ISBN-13:** `978-1-0656364-4-1` ([Amazon US](https://amazon.com/dp/106563644X) · [Amazon UK](https://amazon.co.uk/dp/106563644X))
- **Digital PDF / Kindle:** `978-1-0656364-5-8` · Kindle `B0H24NJNJM` ([Amazon US](https://amazon.com/dp/B0H24NJNJM) · [Amazon UK](https://amazon.co.uk/dp/B0H24NJNJM))
- **Highlights:** `3`-month `TBA` rolls/flies, two-pillar `UMBS`/`GNMA` pay-ups, `4`-bucket `OAS`/`MRVA` & shaded `BWIC`s · `IO`/`PO` `9-KRD` conservation & `Min-ES` hedging · `8`-chapter Single-Family `MSR` & pipeline manual (`Split Base/XSIO`, `T+1` Cash `VM` trap, `ASC 860-50`, `Basel III 25% CET1` & `GNMA APM 22-09`) · `FNR`/`FHR`/`GNR` prospectus `REMIC`s & Two-Layer `Re-REMIC`s · `±400 bp` risk cubes, `9`-bucket Explain, `FRTB MAR32 PLA`, `ROAC` & stress playbooks.

</td>
</tr>
</table>

> **Full 57-Chapter Table of Contents & Team / Enterprise Desk Pack Licensing:** **[BOOK_CONTENTS.md](BOOK_CONTENTS.md)**

---

## 8 Companion Python & Jupyter Labs *(Controlled Reader & Faculty Access)*

Verified book readers, university `MFE` / quantitative-finance instructors, and institutional desk teams can request read access to the private **`agency-mbs-companion-labs`** repository (`NumPy` / `SciPy` / `Pandas` / `Matplotlib`):

| Lab | Quantitative & Desk Concepts | Vol. I Reading | Vol. II Reading |
| :---: | :--- | :--- | :--- |
| **Lab 01** | `32nds` (`100-17+`), `SMM`/`CPR`/`PSA`, `45d`/`50d`/`55d` remittance float & negative convexity | `Ch. 1–4` | `Ch. 1` |
| **Lab 02** | `SOFR` bootstrapping, `ZCB` martingale alignment (`< 1e-13`), `1F-HW` vs. `3F-BGM` `2s10s` twists | `Ch. 5–7` | `Ch. 3` |
| **Lab 03** | **Benchmark:** Unconstrained step-trees vs. 1D/2D monotone projections on `OAD` & `OAC` | `Ch. 9–11, 24` | `Ch. 3, 28` |
| **Lab 04** | `OAS` vs. `ZV-Spread`, `Option Cost` across `2.5%–6.5%` stack & par-bootstrapped `SOFR` `KRD`s | `Ch. 18–19` | `Ch. 3, 6, 26` |
| **Lab 05** | `TBA` dollar-roll implied financing, `W2D`/`CTD` adverse selection & `LLB`/`NY` pay-ups | `Ch. 20` | `Ch. 2, 4–5, 7` |
| **Lab 06** | Exact `PV(IO) + PV(PO) = PV(Pool)` recombination, `IO` negative duration & `CPR01` | `Ch. 23` | `Ch. 8–9` |
| **Lab 07** | `$100M` 5-class `PAC`/`Support`/`Z`/`Floater`/`IIO` REMIC, collar busting & `RCR` parity | `Ch. 21–23` | `Ch. 18–23` |
| **Lab 08** | `$1.00B` 9-bucket Desk P&L Explain, `FRTB MAR32 PLA` gates & `UMBS` vs. `GNMA` `MSR`s | `Ch. 24–27` | `Ch. 10–17, 28–29` |

- **Request Verified Reader / Faculty Lab Access:** **[Submit Companion Lab Access Request →](https://github.com/dkayum62/agency-mbs/issues/new?template=01_companion_lab_access.yml)**
- **Course Adoption Syllabus (`12` Weeks):** **[SYLLABUS.md](SYLLABUS.md)**

---

## Institutional Production & Advisory: The `axiomPRISM™ 2.0.0` Platform

<p align="center">
  <img src="assets/axiomprism_3d_hero.png" alt="axiomPRISM 3D Hexagonal Lattice-Crystal Refracting Agency MBS Analytics" width="76%" />
</p>

For trading desks, bank `ALM` / Treasury groups, mortgage REITs, `MSR` servicers, and `SR 11-7` / `SR 26-2` / `PRA SS1/23` / `FHFA AB 2017-03` validation teams requiring live `CUSIP` stacks, automated `FNR`/`FHR`/`GNR` prospectus `REMIC` waterfalls, sub-5ms pathwise sensitivities, `MSR v2.3` + `SABR` PDE option hedging, or closed-loop MRM governance:

- **Explore `axiomPRISM™ 2.0.0` Capabilities & Eight-Desk Architecture:** **[PRISM_PLATFORM.md](PRISM_PLATFORM.md)**
- **Schedule an `axiomPRISM™ 2.0.0` Demo, Advisory Briefing, or Multi-Seat Book License:** **[Open Institutional Inquiry →](https://github.com/dkayum62/agency-mbs/issues/new?template=02_prism_and_desk_licensing.yml)**

---

*© 2026 Donald A Kayum, MA(Oxon) ACA · London, United Kingdom. All rights reserved ([LICENSE](LICENSE)).*
