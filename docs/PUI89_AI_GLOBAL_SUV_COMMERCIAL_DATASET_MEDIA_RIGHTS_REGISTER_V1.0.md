# PUI89 AI Global SUV — Commercial Dataset & Media Rights Register v1.0

**Review date:** 30 November 2026  
**Status:** Research screening register; not legal advice. No data downloaded and no models trained.

> Free access is not a licence. Check dataset, image/video, annotation, metadata, sensor-stream, code and pretrained-weight rights separately. Do not download, scrape, train, evaluate, redistribute or integrate an asset until its exact rights and intended use are approved.

## 1. Executive decisions

- **Priority 1 — Zenseact Open Dataset (ZOD), conditional.** The official site states CC BY-SA 4.0 and commercial/non-commercial permission. It offers Frames, 1,473 20-second Sequences and 29 Drives. Access must be requested. Preserve the full notice and attribution; ZOD states it is not intended for military use. ShareAlike implications for proprietary pipelines, trained weights, derivatives and downstream distribution require qualified legal review. Do not assume weights are automatically covered or exempt.
- **Priority 2 — Open Images V7, per-image clearance only.** Google states annotations are CC BY 4.0 and images are listed as CC BY 2.0, but explicitly disclaims any warranty about each image's licence status. Use only images whose original source, creator and exact licence are verified.
- **Supplement — Wikimedia Commons, per-file clearance.** Every file has its own licence and attribution requirements. Verify third-party privacy, publicity, trademark and property rights.
- **Marketing only — Pexels and Pixabay.** Commercial creative use may be permitted, but terms prohibit unauthorised automated extraction/collection, including for machine learning, and restrict bulk/systematic copying. Do not use these sources for training, fine-tuning, validation or AI benchmark datasets. Avoid standalone redistribution.
- **Not cleared for commercial training — nuScenes, BDD100K, WorldFloods, FloodNet, Mapillary Vistas, ACDC, KITTI and other academic datasets unless an applicable written commercial grant is obtained.
- **Flood-road gap:** this review did not establish a free, clearly commercially licensed road-flood image/video dataset. Do not substitute research-only data or assume a repository's code licence covers its dataset.

## 2. Rights register

| Source | Useful content | Published rights position | PUI89 decision |
|---|---|---|---|
| [ZOD](https://zod.zenseact.com/) / [licence](https://zod.zenseact.com/license/) | Road scenes, object/lane/sign/ego-road labels, sequences, LiDAR, radar, navigation | Official CC BY-SA 4.0; commercial and non-commercial use; access request required; retain notice; not intended for military use | **CONDITIONAL PRIORITY 1.** Human approval required before requesting access. Preserve licence/version/attribution. Obtain legal review of ShareAlike before mixing with proprietary pipelines or distributing weights/products. |
| [Open Images V7](https://storage.googleapis.com/openimages/web/factsfigures_v7.html) | Still-image object detection/classification | Annotations CC BY 4.0; images listed CC BY 2.0; Google disclaims warranty of each image's licence status | **CONDITIONAL PRIORITY 2.** Small individually verified subset only. Record image ID, original URL, creator, exact licence and evidence. Reject unclear provenance. Not temporal driving video. |
| [Wikimedia Commons](https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/en) | Supplementary road, weather, vehicle and flood images/videos | File-specific licence and attribution; users should verify copyright and third-party rights | **SUPPLEMENT.** Per-file review only. Prefer CC0/public domain or CC BY with clear provenance. CC BY-SA requires separate review. No bulk scraping. |
| [Pexels terms](https://www.pexels.com/terms-of-service/) / [AI & ML FAQ](https://help.pexels.com/hc/en-us/articles/27292485713945-AI-and-ML-FAQ) | Website, pitch deck, explanatory and marketing visuals | Commercial creative use subject to restrictions and third-party rights; unauthorised automated collection for ML and bulk/systematic copying prohibited | **MARKETING ONLY.** No training, fine-tuning, validation or dataset creation. Review model/property releases, brands/logos and standalone restrictions per asset. |
| [Pixabay terms](https://pixabay.com/service/terms/) / [licence summary](https://pixabay.com/service/license-summary/) | Website and presentation visuals | Commercial use subject to prohibited uses; unauthorised data mining, scraping, automated collection and bulk/systematic copying prohibited | **MARKETING ONLY.** No AI dataset use. Per-asset provenance and third-party rights review. |
| [nuScenes](https://www.nuscenes.org/) | Multi-camera/radar/LiDAR, 3D and temporal driving scenes | Official site says free for non-commercial use; commercial licence requires contacting rights holder | **HOLD.** No commercial training/evaluation until written commercial licence is obtained and approved. |
| [BDD100K data licence](https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst) | 100K driving videos, images, GPS/IMU and labels | Data terms allow educational/research/not-for-profit use; commercial use restricted to BDD/BAIR members and affiliates. BSD licence in repository covers code, not data. | **EXCLUDE** unless PUI89 obtains applicable written commercial rights. |
| [WorldFloods](https://spaceml-org.github.io/ml4floods/content/worldfloods_dataset.html) | Satellite flood segmentation | Dataset and pretrained models stated to use a non-commercial Creative Commons licence | **EXCLUDE** from commercial training absent separate permission. |
| [FloodNet](https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2023WR036806) | Urban flood sensor data | Published data statement says data, hardware designs and software are CC BY-NC-SA 4.0 | **EXCLUDE** from commercial training absent separate permission. |
| [Sen1Floods11 repository](https://github.com/EOEPCA/Sen1Floods11-Dataset) | Satellite flood segmentation | Repository/code licence does not establish rights to imagery and labels; reviewed public materials do not establish a complete commercial dataset licence | **HOLD — RIGHTS UNCLEAR.** Obtain written confirmation covering imagery and labels. |
| [Mapillary Vistas](https://www.mapillary.com/dataset/vistas) | Street-scene segmentation | Exact dataset release may have non-commercial/share-alike terms; do not conflate platform imagery rights with Vistas dataset rights | **HOLD/EXCLUDE** until exact release licence explicitly permits PUI89 commercial use. |
| ACDC, KITTI and other academic driving sets | Adverse weather, depth, 3D and driving benchmarks | Rights vary by dataset, component and release | **NOT APPROVED** until exact official data terms are checked. |

## 3. Licence interpretation and safeguards

- CC BY licences generally permit commercial use subject to attribution and notices, but do not clear privacy, publicity, trademark, patent or other third-party rights.
- CC BY-SA permits commercial use, but ShareAlike may apply when Adapted Material is shared. Whether a trained model, weights, transformed dataset or output is an adaptation is fact-specific and legally unsettled. Obtain qualified advice before relying on a proprietary model boundary.
- CC BY-NC and CC BY-NC-SA do not meet PUI89's commercial-use requirement without separate permission.
- A code repository licence does not necessarily cover images, videos, annotations, metadata, sensor data or model weights.
- Record the exact intended use: TRAIN, FINE-TUNE, VALIDATION, TEST, DEMO, MARKETING or REDISTRIBUTION.
- Unknown origin, uploader, original source or licence is marked UNKNOWN and excluded from commercial training until verified. A platform's country or server location does not establish the origin of every asset.
- This register is a conservative engineering screening aid, not a legal opinion or warranty of title.

## 4. Research-task mapping

| SUV task | Candidate source | Limitation / evidence needed |
|---|---|---|
| Vehicle, pedestrian, cyclist and general object detection | ZOD Frames; individually cleared Open Images | Verify class mapping, labels, source rights and domain gaps. |
| Road, lane, traffic sign and ego-road perception | ZOD Frames/Sequences | ZOD sequence labels are keyframe-based for the described tasks; do not assume dense labels on every frame. |
| Segmentation | ZOD where labels support it; separately cleared Commons files for supplementary manual work | Verify masks and licence; do not infer ground truth from unlabelled stock media. |
| Tracking and temporal association | ZOD Sequences/Drives | Verify timestamps, frame rate, synchronisation and label availability. |
| 3D and sensor fusion | ZOD multimodal sensor data | Verify calibration, coordinate frames and actual sensor coverage. |
| Surround/360 awareness | ZOD LiDAR and available sensors as a research component | ZOD is not a full surround-camera dataset and does not match the proposed production SUV sensor layout. |
| Weather, lighting and visibility | ZOD; individually cleared Commons assets | Label conditions explicitly and report per-condition performance. |
| Motion prediction and risk advisory | ZOD Sequences/Drives | Define event labels before claiming prediction performance. |
| Flooded-road/water-depth/current risk | No fully cleared free commercial dataset identified in this review | Separate rights-acquisition gap. Seek written commercial rights, commissioned original capture with releases, or controlled synthetic data clearly labelled synthetic. Do not use WorldFloods/FloodNet/Sen1Floods11 commercially without clearance. |
| Cabin occupancy, voice and companion | Separate workstream | Requires separate datasets, consent/privacy assessment and rights review. |

**360° caveat:** ZOD supports multimodal/temporal research but does not prove that a complete production 360° perception system can be trained from it alone. Compare proposed vehicle sensors with actual dataset sensors individually.

## 5. Required asset provenance record

One record per file or dataset release:

- Asset ID, dataset/release version, image/video/sequence ID
- Official page and direct original source URL
- Creator/uploader and original source, not only a mirror
- Creator/source country or evidence; UNKNOWN if not established
- Exact data licence/version/URL/date checked
- Separate rights for image/video, annotations, metadata, sensors, code and pretrained weights
- Intended use and commercial status: CLEARED, CONDITIONAL, NOT CLEARED, PROHIBITED or UNKNOWN
- Attribution, ShareAlike/NC/ND obligations and notices
- Privacy, identifiable people, number plates, property, trademarks and release review
- Download date, checksum, local path, custodian and approval reference
- Modifications, derived labels, dataset split and retention/deletion notes

## 6. Train/validation/test protocol

1. Split by drive/sequence/event, never random adjacent frames. Keep near-duplicates from one drive in one split.
2. Version manifests and checksums; never commit raw datasets to Git.
3. Lock the final test split; do not tune thresholds or select models against it.
4. Record dataset/licence version, class map, preprocessing, seed, code commit, model/dependency versions and hardware.
5. Report per-class/per-condition metrics, failure examples and uncertainty calibration.
6. Use external-domain tests where rights permit. European road data cannot establish Thai-road performance.
7. Keep synthetic and real-world test data separate; never call synthetic results field validation.

Suggested metrics: detection mAP/precision/recall; segmentation mIoU; tracking HOTA/IDF1; depth MAE/RMSE; 3D AP only with valid 3D labels; prediction ADE/FDE; event hazard recall, false warnings/hour, warning lead time, calibration error and latency.

## 7. Low-cost workflow

**ChatGPT:** research official terms; prepare dataset comparisons, class maps, annotation guides, scripts and experiment plans; analyse user-provided reports. ChatGPT output is not legal clearance or proof of a download/test.

**GitHub:** store bilingual docs, source register, metadata-only manifests, licence snapshots, scripts, configs, checksums and reports. Use feature branches and PRs; protect main; no auto-merge. Do not commit copyrighted media, raw datasets, credentials or private access links.

**Local laptop:** begin with a tiny rights-cleared sample and CPU-friendly preprocessing. Use the existing RTX 3050 Laptop GPU only if a suitable local environment already exists and the user approves exact installation/runtime steps. No paid cloud GPU, metered API, new account, package installation, model download or dataset download without explicit approval. Record actual runtime/RAM/VRAM/storage; make no performance claim before experiments.

## 8. Next actions

1. Review this register; keep the PR unmerged.
2. Decide whether to request ZOD access. No request is sent by this document.
3. If approved, obtain ZOD access/terms and archive the exact licence notice before download.
4. Define a small ZOD pilot and review CC BY-SA implications for resulting artefacts before training.
5. Create an Open Images candidate manifest only for individually verified images.
6. Keep Pexels/Pixabay/Commons in a separate creative-media register; never mix into training manifests unless the specific asset terms permit it.
7. Treat flood-road data as a separate rights-acquisition workstream. No commercial flood dataset is approved here.

## 9. Official references

- ZOD: https://zod.zenseact.com/ | licence: https://zod.zenseact.com/license/ | access: https://zod.zenseact.com/download/ | sequences: https://zod.zenseact.com/sequences/
- Open Images V7: https://storage.googleapis.com/openimages/web/factsfigures_v7.html
- CC BY-SA 4.0 legal code: https://creativecommons.org/licenses/by-sa/4.0/legalcode.en
- CC guidance on AI training: https://creativecommons.org/using-cc-licensed-works-for-ai-training-2/
- Wikimedia Commons reuse: https://commons.wikimedia.org/wiki/Commons:Reusing_content_outside_Wikimedia/en
- Pexels terms: https://www.pexels.com/terms-of-service/ | AI/ML FAQ: https://help.pexels.com/hc/en-us/articles/27292485713945-AI-and-ML-FAQ
- Pixabay terms: https://pixabay.com/service/terms/
- nuScenes: https://www.nuscenes.org/
- BDD100K data licence: https://github.com/bdd100k/bdd100k/blob/master/doc/source/license.rst
- WorldFloods: https://spaceml-org.github.io/ml4floods/content/worldfloods_dataset.html
- FloodNet: https://agupubs.onlinelibrary.wiley.com/doi/full/10.1029/2023WR036806

---
*PUI89 AI Global SUV — review date 30 November 2026.*
