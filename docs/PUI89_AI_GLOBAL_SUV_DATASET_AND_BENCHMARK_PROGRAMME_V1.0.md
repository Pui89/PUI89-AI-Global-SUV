# PUI89 AI Global SUV — Dataset & Benchmark Programme v1.0

**Status:** SPECIFIED / proposed research programme. No dataset has been downloaded, no model has been trained, and no benchmark result is claimed.

**Purpose:** Establish a lawful, reproducible, low-cost route from public image/video data to software-only perception experiments for the PUI89 AI Global SUV. The programme supports the proposed 360° vehicle-intelligence architecture while keeping the driver in control.

## 1. Scope and safety boundary

Initial work is camera-first and software-only:
1. Road-user and vehicle object detection.
2. Semantic and instance segmentation of roads, drivable areas, lanes, obstacles and relevant scene elements.
3. Multi-object tracking and cross-frame association.
4. Road/weather/visibility condition recognition.
5. Monocular or stereo depth estimation where source data supports evaluation.
6. 3D perception and camera/radar/LiDAR fusion only when synchronised, calibrated, licensed sensor data is available.
7. Temporal scene understanding, motion prediction and uncertainty estimation.
8. Evidence-linked driver advisories and risk analysis.

Cabin perception and AI Companion tasks are separate workstreams and must not be mixed into road-scene benchmarks without an explicit scope.

**Authority boundary:** all outputs are advisory and read-only. No autonomous steering, throttle, braking, propulsion, actuator, CAN or safety-critical ECU command path is in scope. Unknown water depth/current/passability remains **UNKNOWN — DO NOT ENTER**.

## 2. Dataset selection and licence register

Publicly downloadable or free-of-charge data is not automatically approved for commercial model training, evaluation, redistribution or product integration.

| Priority | Dataset / media source | Useful content | Current use decision |
|---|---|---|---|
| A — first candidate | [Zenseact Open Dataset (ZOD)](https://zod.zenseact.com/) | 100k curated camera frames; 1,473 sequences and 29 drives with multimodal sensor data; temporal perception and sensor-fusion research | Candidate for commercial and non-commercial research under CC BY-SA 4.0, subject to conditions. Access must first be requested from Zenseact. Retain required notice, attribution and share-alike obligations; observe the stated non-military purpose. |
| B — research-only unless separately licensed | [nuScenes](https://www.nuscenes.org/) | Six cameras, one LiDAR, five radars, IMU/GPS; 360° urban scenes and 3D annotations | Published free-use terms restrict use to non-commercial purposes. Do not use for PUI89 commercial model development unless a suitable written commercial licence covers the intended activity. |
| B — academic/non-commercial only | [ACDC](https://acdc.vision.ee.ethz.ch/) | 4,006 annotated adverse-condition images: fog, night, rain and snow; uncertainty-aware segmentation and detection | Non-commercial research only under the dataset licence. Do not use for commercial training or validation without written permission. |
| C — non-commercial benchmark only | [KITTI](https://www.cvlibs.net/datasets/kitti/) | Stereo, LiDAR, road scenes, depth and 3D perception benchmarks | Published CC BY-NC-SA 3.0 terms prohibit commercial use. Keep outside commercial training/evaluation unless separately licensed. |
| C — legal review required; not a first download | [BDD100K](https://github.com/bdd100k/bdd100k) | Diverse driving videos, images, lane/drivable-area labels and GPS/IMU package | Video package is about 1.8 TB. Licence has specific eligibility and commercial licensing conditions. Do not download or use until the exact licence, intended use and commercial rights have been reviewed and recorded. |
| Visual reference only | [Pexels photos/videos](https://www.pexels.com/license) | Free illustrative photos and video clips for presentations, UI mock-ups and documentation | Do **not** collect, compile or use Pexels content as an AI dataset or for model training/evaluation. Pexels terms prohibit data mining/automated collection for ML purposes. Use only for permitted visual communication after checking third-party rights. |
| Asset-by-asset review | [Wikimedia Commons](https://commons.wikimedia.org/) | Individual images and videos with varied licences | No single licence applies to the whole site. Review each file's exact licence, attribution, commercial-use, derivative-work and privacy conditions. Do not assume an asset is approved for ML training. |

**First action:** ZOD is the preferred first dataset candidate because its published CC BY-SA 4.0 terms permit commercial and non-commercial use. Access is request-based. Before downloading, record approved access, intended use, licence version, attribution/notice obligations and share-alike implications. If conditions are not acceptable for a particular PUI89 use, do not use that data for that purpose.

## 3. Data-use categories

Every item must be assigned before use:
- **TRAIN:** permission explicitly covers model training for the intended PUI89 purpose.
- **VALIDATION:** permission explicitly covers model selection/tuning for the intended purpose.
- **TEST:** permission covers evaluation/reporting; test data remains isolated from training and tuning.
- **QUALITATIVE REFERENCE:** visual inspection or documentation only; not used to train, tune or score a model.
- **REJECTED / HOLD:** provenance, rights, privacy, integrity or intended-use permission is unclear.

Check rights for the dataset, annotations, metadata, maps, derived labels, trained weights and redistribution where relevant. Review third-party rights in identifiable people, vehicle plates, logos, property and location data. Apply privacy minimisation; do not publish raw sensitive footage.

## 4. AI task-to-data mapping

| Task ID | AI task | Required labels / signals | Initial evaluation |
|---|---|---|---|
| SUV-PER-01 | 2D object detection | Class, bounding box, occlusion/visibility | Precision, recall, mAP; per-class and per-condition |
| SUV-PER-02 | Semantic segmentation | Road, lane, sidewalk, drivable area, water/obstacle where labelled | mIoU, class-wise IoU |
| SUV-PER-03 | Instance segmentation | Per-object masks and class | AP, mask IoU |
| SUV-PER-04 | Multi-object tracking | Object IDs across ordered frames | HOTA, IDF1, ID switches |
| SUV-PER-05 | Depth estimation | Ground-truth depth or calibrated stereo/LiDAR reference | MAE, RMSE, threshold accuracy |
| SUV-PER-06 | 3D object perception | 3D boxes, coordinates, dimensions and calibration | 3D AP / dataset-defined metrics |
| SUV-PER-07 | Sensor fusion | Time-aligned camera and supported complementary modalities | Modality ablation; per-condition detection and calibration |
| SUV-PER-08 | Adverse-condition perception | Weather, illumination, visibility and uncertainty labels | Performance by condition; error/uncertainty calibration |
| SUV-PER-09 | Motion prediction | Ordered tracks and future trajectories | ADE, FDE and horizon-specific errors |
| SUV-PER-10 | Risk/advisory research | Evidence-linked events, context, prediction and uncertainty | Event recall at fixed false-alert rate; false alerts/hour; calibration |

Do not claim a task is benchmarkable until labels, coordinate conventions, timestamps, calibration and evaluation protocol are confirmed for the selected dataset.

## 5. Training, validation and test protocol

- Prefer official dataset splits when documented and appropriate.
- For video, split by complete drive, route, scene or recording session—not random adjacent frames.
- Keep test sequences isolated from training, hyperparameter tuning, threshold selection and repeated manual inspection.
- Record cross-dataset tests separately; do not merge incompatible labels or coordinate systems without documented mapping.
- Use validation for model selection; use the test set after configuration and metrics are frozen.
- Report results by class, weather, lighting, visibility, occlusion, distance/range and other supported subgroups.
- Preserve a versioned manifest of file IDs and split membership. Do not commit raw dataset files to GitHub.

A 70/15/15 split may be used only when no official split exists and there are enough independent sequences. The split unit must be a complete sequence/drive, not an individual frame. Record the split seed and manifest.

## 6. Reproducible evidence record

For each dataset and experiment, record:
- Dataset name, publisher, official source URL, version/release and access date.
- Exact licence and terms URL, intended use, restrictions, attribution and approval evidence.
- Downloaded subset, file identifiers, checksums and storage location (never passwords or access tokens).
- Annotation schema/version, units, coordinate frames, camera calibration and timestamp conventions.
- Train/validation/test sequence manifests and split-generation method.
- Model name/version, code commit, configuration, random seed and dependency versions.
- Hardware used, image resolution, batch size, runtime, memory and resource limits.
- Metrics, subgroup results, confidence intervals where appropriate, error examples and limitations.
- Reviewer, review date and decision: ACCEPT / REVISE / REJECT.

Dataset rights must be checked separately from model, code, pretrained-weight and dependency licences. A permissive dataset licence does not make every model or dependency commercially usable.

## 7. Low-cost ChatGPT + GitHub workflow

### ChatGPT — research and engineering assistant

Use ChatGPT to:
- Find official dataset documentation and current licence terms.
- Compare datasets against each defined AI task.
- Draft annotation mappings, data manifests, evaluation protocols and experiment plans.
- Explain metrics and review experiment outputs supplied by the user.
- Draft Python scripts and unit tests for the user to inspect before execution.
- Review code, identify data leakage risks and summarise failure cases.
- Translate and maintain English/Thai documentation parity.

ChatGPT is not proof that a dataset licence is suitable, code has executed, or a model achieved a result. Report only runs and measurements actually performed and retained.

### GitHub — controlled project record

Keep version-controlled documentation, source code, schemas, configuration files, lightweight manifests, test fixtures and experiment summaries in this repository. Use a separate branch and pull request for changes. Keep the main branch protected; do not merge automatically.

Do not upload raw datasets, large video files, personal data, access credentials or licence-restricted media. Store only references, permitted metadata, checksums and reproducibility instructions.

### Local laptop — bounded experiments

Start with a small, authorised sample and short sequences. Use reduced image resolution, small batches and CPU-compatible baselines where possible. Use the existing local GPU only when available and thermally/resource appropriate. This document authorises no cloud GPU, paid API, subscription, new account, package installation or large dataset download.

## 8. Staged implementation gates

| Stage | Work | Exit evidence |
|---|---|---|
| 0 — SPECIFIED | Define tasks, data rights, manifest and evaluation protocol | Reviewed task matrix and licence register |
| 1 — ACCESS REVIEW | Request/confirm ZOD access and review exact terms | Written access and use decision |
| 2 — SAMPLE AUDIT | Inspect a small authorised sample and annotation quality | Sample audit, schema mapping and data-integrity record |
| 3 — BASELINE | Run one small camera-based baseline after approval | Reproducible run, metrics and failure examples |
| 4 — ROBUSTNESS | Evaluate held-out drives and adverse conditions | Sequence-isolated test report and uncertainty/error analysis |
| 5 — MULTIMODAL | Add sensor fusion only with aligned, calibrated and licensed data | Synchronisation/calibration evidence and modality ablation |
| 6 — VEHICLE-SPECIFIC | Plan later controlled bench/vehicle validation | Separate hazard analysis, sensor evidence and qualified review |

No stage is passed by writing this document. Current programme status remains **SPECIFIED** until the corresponding evidence exists.

## 9. Immediate next steps

1. Review this plan and the dataset licence register.
2. If approved, prepare a ZOD access-request draft for the user to send; no request is sent automatically.
3. After access and intended-use permission are confirmed, select a small sample for manual audit.
4. Only then prepare and run the first camera-based detection/segmentation baseline.

**Last reviewed:** 30 November 2026.  
**Evidence boundary:** no dataset download, model training, benchmark execution, commercial licence approval, vehicle integration or physical validation is claimed.
