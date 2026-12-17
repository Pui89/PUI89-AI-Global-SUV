#!/usr/bin/env python3
"""Audit GitHub Actions workflow triggers without running GitHub Actions.

Standard-library only. Exit 1 when automatic triggers could consume hosted minutes.
This is a local advisory guard; it does not change GitHub repository settings.
"""
from __future__ import annotations
import argparse
import json
import re
from pathlib import Path

AUTO_EVENTS = {
    "schedule", "push", "pull_request", "pull_request_target",
    "workflow_run", "release", "create", "deployment", "deployment_status",
    "issues", "issue_comment", "discussion", "discussion_comment",
    "check_run", "check_suite", "status", "watch", "fork",
}

def workflow_events(path: Path) -> set[str]:
    text = path.read_text(encoding="utf-8")
    events: set[str] = set()
    in_on = False
    base_indent = None
    for line in text.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        indent = len(line) - len(line.lstrip())
        stripped = line.strip()
        if re.match(r"^(?:on|['\"]on['\"]):\s*(?:#.*)?$", stripped):
            in_on = True
            base_indent = indent
            continue
        if in_on:
            if indent <= (base_indent or 0) and not stripped.startswith(("-", "{")):
                break
            match = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*):(?:\s|$)", stripped)
            if match:
                events.add(match.group(1))
            # Also handle compact array form: on: [push, pull_request]
            if stripped.startswith("["):
                events.update(re.findall(r"[A-Za-z_][A-Za-z0-9_-]*", stripped))
    return events

def audit(root: Path) -> dict:
    folder = root / ".github" / "workflows"
    workflows = []
    if folder.exists():
        for path in sorted(folder.glob("*.y*ml")):
            events = workflow_events(path)
            automatic = sorted(events & AUTO_EVENTS)
            workflows.append({
                "path": str(path.relative_to(root)).replace("\\", "/"),
                "events": sorted(events),
                "automatic_triggers": automatic,
                "manual_only": not automatic and "workflow_dispatch" in events,
            })
    flagged = [w for w in workflows if w["automatic_triggers"]]
    return {
        "policy": "FREE_FIRST_NO_UNAPPROVED_GITHUB_ACTIONS",
        "workflow_count": len(workflows),
        "automatic_trigger_workflow_count": len(flagged),
        "manual_only_workflow_count": sum(w["manual_only"] for w in workflows),
        "workflows": workflows,
        "status": "HOLD_AUTOMATIC_ACTIONS_PRESENT" if flagged else "PASS_NO_AUTOMATIC_TRIGGERS_DETECTED",
        "limitations": [
            "Static trigger audit only; does not read live GitHub billing/quota.",
            "Does not disable workflows or change repository settings.",
            "Workflow syntax is inspected conservatively without a YAML dependency.",
        ],
    }

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", default=".")
    parser.add_argument("--json-out")
    args = parser.parse_args()
    result = audit(Path(args.root).resolve())
    rendered = json.dumps(result, indent=2, sort_keys=True)
    print(rendered)
    if args.json_out:
        out = Path(args.json_out)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(rendered + "\n", encoding="utf-8")
    raise SystemExit(1 if result["automatic_trigger_workflow_count"] else 0)

if __name__ == "__main__":
    main()
