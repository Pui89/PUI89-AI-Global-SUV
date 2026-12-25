"""Conservative advisory-only gates for software tests."""
from datetime import datetime, timezone
import math
from .contracts import ActionProposal, Observation

BLOCKED_WORDS = ("steer", "steering", "throttle", "accelerate", "brake", "propulsion", "ignition", "actuator")

def _valid_confidence(value) -> bool:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value) and 0.0 <= value <= 1.0
    except (OverflowError, TypeError, ValueError):
        return False


def is_fresh(timestamp: str, max_age_seconds: int, now=None) -> bool:
    try:
        if not isinstance(timestamp, str) or not timestamp.strip():
            return False
        if isinstance(max_age_seconds, bool) or not isinstance(max_age_seconds, int) or max_age_seconds < 0:
            return False
        parsed = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        if parsed.tzinfo is None or parsed.utcoffset() is None:
            return False
        current = now or datetime.now(timezone.utc)
        if not isinstance(current, datetime) or current.tzinfo is None or current.utcoffset() is None:
            return False
        age = (current - parsed).total_seconds()
        return 0 <= age <= max_age_seconds
    except (OverflowError, TypeError, ValueError):
        return False

def validate_observation(item: Observation, max_age_seconds: int = 10) -> tuple[bool, str]:
    if not isinstance(item, Observation):
        return False, "invalid_observation"
    if not isinstance(item.source, str) or not item.source.strip():
        return False, "missing_source"
    if type(item.integrity_ok) is not bool or not item.integrity_ok:
        return False, "integrity_not_verified"
    if not isinstance(item.quality, str) or item.quality not in {"good", "degraded"}:
        return False, "quality_not_acceptable"
    if not isinstance(item.provenance, str) or not item.provenance.strip() or item.provenance == "unspecified":
        return False, "provenance_missing"
    if item.confidence is not None and not _valid_confidence(item.confidence):
        return False, "confidence_out_of_range"
    if not is_fresh(item.timestamp, max_age_seconds):
        return False, "timestamp_invalid_or_stale"
    return True, "accepted_for_advisory_processing_only"

def validate_proposal(item: ActionProposal) -> tuple[bool, str]:
    if not isinstance(item, ActionProposal):
        return False, "invalid_action_proposal"
    if item.authority != "advisory_only":
        return False, "non_advisory_authority_rejected"
    if type(item.human_approval_required) is not bool or not item.human_approval_required:
        return False, "human_approval_required"
    if not isinstance(item.proposal, str) or not isinstance(item.rationale, str):
        return False, "invalid_proposal_text"
    if not isinstance(item.evidence_refs, tuple) or not item.evidence_refs or any(
        not isinstance(ref, str) or not ref.strip() for ref in item.evidence_refs
    ):
        return False, "evidence_required"
    combined = (item.proposal + " " + item.rationale).lower()
    if any(word in combined for word in BLOCKED_WORDS):
        return False, "physical_vehicle_control_prohibited"
    if item.confidence is not None and not _valid_confidence(item.confidence):
        return False, "confidence_out_of_range"
    return True, "advisory_proposal_accepted"
