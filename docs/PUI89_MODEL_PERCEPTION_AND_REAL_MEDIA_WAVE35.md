# PUI89 AI Global SUV — Multi-Model Perception & Real-Media Integration (Wave 35)

## P09 — Temporal road-hazard and water-risk perception
Candidate stack: Grounding DINO / RT-DETR / D-FINE; SAM 2.1 / SegFormer; Depth Anything V2 Small relative depth; FoundationStereo / RAFT-Stereo geometry; MMTracking, RAFT/MMFlow and Video Depth Anything for temporal cues.

## P10 — Evidence-conditioned safe hazard reasoning (ECHO-Safe)
Candidate stack: Perception Encoder / Florence-2 evidence representation; Grounding DINO event grounding; XGBoost / calibrated logistic regression; deep ensembles, temperature scaling and conformal risk-coverage wrappers.

## Real media required
Use permissioned real vehicle/dash video, road stills, synchronized vehicle speed/IMU and calibrated camera/stereo data. Include rain, night, glare, standing water, potholes, debris and contradictory/missing sensor evidence. Require measured distance/water depth and expert event adjudication. Split by route/trip/vehicle/weather.

## Use boundary
AI is advisory only. No steering, throttle or braking commands. Monocular relative depth is not metric distance or calibrated water depth. All model candidates remain HOLD/DISCOVERY_ONLY.