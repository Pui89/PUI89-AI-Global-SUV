# Real-image evidence and repeatable perception

**Purpose:** a small, high-value set of real images with explicit commercial-use rights—not decorative illustrations.

## Gate status

This PR adds the evidence workflow only. The manifest is intentionally empty: **0 accepted images, 0 verified hashes, 0 AI perception runs**. No model or product performance is claimed.

## Required per-image evidence

Record the exact source page and direct file URL, creator, license ID and canonical license URL, attribution, source capture date, saved source/license evidence, labels/split, and SHA-256. Set `commercial_use_verified: true` only after manually checking the exact asset's rights. Set `third_party_rights_review: "clear"` only after checking privacy/personality, trademarks, property and embedded third-party rights. The conservative allowlist is CC0-1.0, CC-BY-4.0, CC-BY-2.0, or PUBLIC-DOMAIN with asset-specific proof. Dataset-level terms do not automatically clear underlying images.

## Local reproducible workflow

1. Place reviewed images in `real-image-evidence/images/` and rights captures in `real-image-evidence/rights-evidence/`.
2. Complete `manifest.json`.
3. Use Python 3 standard library only: `python real-image-evidence/verify.py --write-hashes`, then `python real-image-evidence/verify.py`.
4. Run an already-installed local model (no download) with `python real-image-evidence/verify.py --predict-command "python path/to/local_predict.py --image {image}"`. The command must contain `{image}`; optional `{id}` is substituted. JSONL records image ID, hash, exact command, output and exit code. Pin model/weights hashes, preprocessing, thresholds and annotation version in the benchmark record.

## Product focus

road-hazard-perception. Only real camera/sensor images relevant to this use case; exclude renders, promotional artwork and unrelated images.

## Status

- Commercial rights and provenance accepted: **0**
- SHA-256 verified real images: **0**
- AI inference on accepted images: **0**
- Physical prototype validation: **not established**
