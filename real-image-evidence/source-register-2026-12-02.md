# Real-image source register — Global SUV

Checked 2026-12-02. Candidate only; no image downloaded or accepted.

## Image Dataset for Roadway Flooding
- Source: https://data.mendeley.com/datasets/t395bwcvbw/1
- DOI: https://doi.org/10.17632/t395bwcvbw.1
- Creators: Cem Sazara, Mecit Cetin, Khan Iftekharuddin; Old Dominion University.
- 441 annotated roadway flood images; page states CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Decision: PENDING. Inspect archive, source provenance, annotation schema and privacy before selecting a small subset.

## Bandung Pothole Image Dataset
- Source: https://data.mendeley.com/datasets/rgymy6dwdd/1
- DOI: https://doi.org/10.17632/rgymy6dwdd.1
- Creator: Sabdaul Ulum Jamaludin; Binus University, Indonesia.
- 50 annotated real road-damage images across sunny, cloudy, wet/after-rain and night conditions; page states CC BY 4.0.
- Decision: PENDING. Candidate road-hazard robustness, not vehicle/sensor or PUI89 SUV evidence.

## Additional candidate triage — Zenseact Open Dataset (ZOD)
- Official source: https://zod.zenseact.com/
- Publisher/creator: Zenseact; dataset collected across 14 European countries over two years using instrumented vehicles. Individual frame capture country is not yet verified.
- Frames subset: 100,000 curated camera images; associated sequences/drives include RGB, LiDAR, radar, GNSS/IMU and vehicle data. Official page reports CC BY-SA 4.0 and states commercial and non-commercial use are permitted: https://creativecommons.org/licenses/by-sa/4.0/ . Images are described as anonymized for faces and license plates.
- Relevance: strong real road/sensor perception candidate; images are from production collection vehicles, not PUI89 SUV evidence. ShareAlike obligations and exact frame-level terms/third-party rights still need review.
- Decision: PENDING / HOLD pending review of exact selected frames, full license implications, anonymization and asset-level provenance. No download.

## Rejected candidate — Road Surface Image Dataset with Detailed Annotations
- Source: https://data.mendeley.com/datasets/w86hvkrzc5/1
- Although the page states CC BY 4.0, it explicitly says the images were captured in China. Reject under PUI89's no-China-origin dataset rule; do not download.

Gate: 0 accepted / 0 downloaded / 0 hashed / 0 perception runs.

## New multimodal dataset lead — Zenseact Edge AnnotationZ (2026-12-02)
- Official dataset information: https://www.ai.se/en/research-innovation/technology-infrastructure/datasets/zenseact-edge-annotatationz-dataset
- Dataset is part of Zenseact Open Dataset; owner Zenseact AB. Source/company origin Sweden. Capture area: around Warsaw, Poland (as stated by AI Sweden dataset page).
- 6,666 real traffic sequences; each includes three consecutive 8MP RGB images at 30 Hz, corresponding LiDAR, high-precision GPS/OXTS and vehicle-bus data (including IMU, velocity/acceleration, steering-wheel and brake-pedal signals). Annotated road/object tasks are described.
- Licence: CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ ; retain Zenseact's full required privacy/use notice. Face/plate anonymization is described by AI Sweden.
- Intended use: road-hazard perception and sensor-fusion evaluation only; no vehicle actuation and no PUI89 SUV prototype claim.
- Access requires a request to Zenseact; no contact or account creation is authorized. ShareAlike, exact release/file terms and selected-frame rights review remain open.
- Decision: DISCOVERED / SOURCE VERIFIED / LICENCE VERIFIED / RIGHTS REVIEW REQUIRED / ACCESS BLOCKED / NOT DOWNLOADED. No local hashes or inference.
