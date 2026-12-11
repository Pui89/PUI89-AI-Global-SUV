# PUI89 Global Automotive Brand Benchmark — 2026-12-11

**Status: DOCUMENTED / RESEARCH BENCHMARK ONLY.** This register adds a non-China automotive brand shortlist derived from the Sanook article published 8 December 2026, which reports Focus2move's *World Cars Brand Ranking 2026* for January–October 2026. It does not establish engineering superiority, SUV-specific sales leadership, PUI89 adoption, supplier selection, or any product capability.

## 1. Source and interpretation

- Sanook article: https://www.sanook.com/auto/101175/
- Primary ranking cited by the article: Focus2move, *World Cars Brand Ranking 2026* (1 December 2026): https://www.focus2move.com/world-cars-brand-ranking/
- Reporting period: January–October 2026; not a full-year 2026 result.
- The ranking is by **vehicle brand**, not automotive group.
- The reported percentage is year-on-year sales change for the stated period, not market share, quality, profitability, or SUV sales.
- The article reports total global sales of 70,249,114 vehicles for the period, down 3.5%.

## 2. Eligible non-China brands

The article's top ten contains nine non-China entries. BYD is excluded from PUI89 sourcing and technology benchmarking under the zero-China-origin / zero-China-controlled-resource policy.

| Report rank | Brand as reported | Origin in article | Jan–Oct 2026 YoY | PUI89 research questions (not adoption decisions) |
|---:|---|---|---:|---|
| 1 | Toyota | Japan | -4.0% | Full-hybrid system architecture, durability evidence, serviceability, global parts support, SUV packaging |
| 2 | Volkswagen | Germany | -16.1% | Vehicle systems engineering, platform integration, cabin/HMI, software lifecycle and diagnostics |
| 3 | Hyundai | South Korea | -3.9% | SUV packaging, hybrid/EV architecture comparisons, driver-assistance integration and manufacturing quality |
| 4 | Ford | United States | -8.7% | SUV and all-terrain engineering, body/chassis trade-offs, durability, towing and service procedures |
| 5 | Kia | South Korea | +4.2% | SUV product packaging, cabin usability, hybrid architecture comparisons and customer-facing feature integration |
| 6 | Honda | Japan | -4.9% | Full-hybrid architecture, powertrain efficiency evidence, reliability, packaging and serviceability |
| 8 | Chevrolet | United States | -4.6% | SUV/truck platform trade-offs, chassis durability, thermal management and repair ecosystem |
| 9 | Nissan | Japan | -9.6% | SUV architecture, hybrid/electrified powertrain comparisons, driver-assistance and diagnostic strategy |
| 10 | Maruti (Maruti Suzuki) | India | +23.4% | Cost-conscious vehicle engineering, compact-SUV packaging, manufacturing scale and regional serviceability |

**Identity note:** the source ranks “Maruti”; the article describes Maruti Suzuki as a major Indian manufacturer. Preserve the reported rank label and do not silently treat it as a separate global automotive group ranking.

## 3. Application to PUI89 AI Global SUV

The current PUI89 direction remains a five-seat, petrol-primary Full HEV research concept, RWD-first with AWD capability under study. No powertrain, platform, supplier, sensor package or production vehicle is selected. This benchmark does not change those decisions.

Prioritise comparative desk research in these workstreams:

1. Full HEV architecture and energy-flow comparisons (Toyota, Honda, Hyundai, Kia; compare evidence rather than brand claims).
2. SUV body/chassis, all-terrain durability and ride/handling engineering (Ford, Chevrolet, Nissan, Toyota, Volkswagen, Hyundai, Kia).
3. Vehicle software, diagnostics, HMI and driver-advisory integration (Volkswagen, Hyundai, Kia, Ford, Nissan, Honda).
4. Reliability, repairability, parts availability and lifecycle service cost (all eligible brands; verify by market and model).
5. Packaging, manufacturing scale and cost discipline (Maruti Suzuki, Hyundai, Kia, Toyota).

These are research prompts. They are not findings that any brand is best in a category. Compare like-for-like vehicle classes, model years, powertrain types, markets and test protocols.

## 4. Real image/video and dataset intake — mandatory gates

**A brand ranking or public webpage is not permission to train.** The Sanook article and manufacturer websites may be used as discovery and factual-reference sources; their embedded photographs, video, brochures, press assets and third-party media are not automatically cleared for AI training, adaptation, redistribution or commercial publication.

For each candidate media asset, record at minimum:

- Asset ID; exact source page and direct asset URL; creator/rightsholder; access date.
- Exact licence or written permission and evidence of commercial-use, adaptation and AI/ML training rights where applicable.
- Country of origin and control/provenance checks for the asset, hosting/source organisation, dataset, model and dependencies.
- Subject, make/model/year where verifiable, scene/weather/road context, camera viewpoint, modality, resolution, duration/frame rate and metadata integrity.
- Intended use: discovery, quarantined review, annotation, test, validation or training.
- Duplicate/leakage group, privacy/consent review, safety review and required attribution.
- Gate decision and reviewer: PASS, CONDITIONAL/HOLD or REJECT.

### Gate A — discovery and quarantine

Lawfully accessible media may be catalogued into quarantine for review. No assumption of training permission. Do not bypass access controls, scrape restricted services, or use media with unclear provenance.

### Gate B — rights, origin and suitability

PASS only when the exact asset's rights allow the intended commercial use and relevant AI/ML training, adaptation and processing; provenance is traceable; the resource is not China-origin or China-controlled; privacy/safety requirements are met; and the media is technically suitable. If any material condition is unclear, mark CONDITIONAL/HOLD. Reject prohibited, misrepresented, unlawfully obtained or policy-incompatible material.

### Gate C — training release

Only Gate-B-PASS assets may be proposed for training, and training begins only after the required PUI89 approval. Keep train/validation/test splits separated by source, vehicle, capture session and route where relevant. Record dataset version, labels, transformations and model/run lineage.

**Free access is not commercial permission.** Maintain the zero-cost rule: no paid API, subscription, hosted GPU or paid cloud. Do not use Kaggle. Do not use China-origin or China-controlled resources. Do not start a training run merely because an image or video can be viewed or downloaded.

## 5. Current implementation and evidence status

| Item | Status |
|---|---|
| Brand shortlist from cited ranking | DOCUMENTED |
| Non-China shortlist | 9 brands; BYD excluded |
| Brand-specific research questions | SPECIFIED |
| Manufacturer media discovered | NOT YET VERIFIED in this register |
| Asset-level commercial AI-training rights | NOT YET VERIFIED |
| Approved media assets from this benchmark | 0 established by this document |
| New annotations, training runs or validation results | NOT CLAIMED |
| Supplier/platform/product decisions | No change |

This document creates a research and intake route only. It does not add images/videos, grant licences, approve any dataset, train a model, or validate PUI89 AI Global SUV performance.

## 6. Source

Sanook, “เปิด 10 ยี่ห้อรถยนต์ ‘ขายดีที่สุดในโลก’ ปี 2026 Toyota ครองแชมป์ BYD ติดลิสต์!”, 8 December 2026: https://www.sanook.com/auto/101175/

Focus2move, *World Cars Brand Ranking 2026*, cited as published 1 December 2026: https://www.focus2move.com/world-cars-brand-ranking/
