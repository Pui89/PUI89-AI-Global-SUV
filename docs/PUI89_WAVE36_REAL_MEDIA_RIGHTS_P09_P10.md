# Wave 36 — Global SUV P09/P10 real-media acquisition gate

**Status: HOLD.** External driving datasets are candidate transfer sources only.

- **M36-004 A2D2:** real multi-camera/LiDAR data; CC BY-ND 4.0 and commercial use stated. ND implications for annotations, transformations and trained weights need legal review.
- **M36-005 ZOD:** real multimodal driving sequences; CC BY-SA 4.0 and commercial use stated. ShareAlike implications and country provenance need review.
- **M36-006 NVIDIA PhysicalAI AV:** 1,700 hours and 306,151 real 20-second clips; licence agreement required. Obtain country-level manifests and exclude China-origin captures before any acquisition.
- **M36-007 RoadData.AI sample:** real road hazard clips but sample licence is evaluation-only; not for training.
- **M36-008 nuScenes/nuImages:** standard terms non-commercial; rejected unless separate commercial licence executed.
- P09 requires permissioned road sequences and independently reviewed hazard labels. P10 requires synchronized evidence, calibrated confidence, abstention and risk-coverage evaluation.
- Advisory-only; no steering, throttle or brake control.
- No downloads, training, vehicle tests or Action runs.

Sources: https://a2d2-dataset.github.io/ ; https://zod.zenseact.com/ ; https://huggingface.co/datasets/nvidia/PhysicalAI-Autonomous-Vehicles ; https://catalog.roaddata.ai/unusual-scenes/ ; https://www.nuscenes.org/
