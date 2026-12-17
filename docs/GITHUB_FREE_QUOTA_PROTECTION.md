# GitHub Free Quota Protection — PUI89 AI Global SUV

**Policy:** FREE-FIRST / NO UNAPPROVED GITHUB ACTIONS.

## Last known account usage (historical snapshot, not live billing)
- GitHub Actions: 2,000 / 2,000 minutes used; displayed billable amount was $0 after discount.
- Codespaces storage: 4.37 GB-month was previously observed.
- These figures came from an earlier user-provided account snapshot. They are not a live quota read and may have changed.

## Immediate operating rules
1. Do not trigger, rerun, or approve GitHub Actions without explicit user approval.
2. Do not use Codespaces.
3. Prefer local standard-library Python tests, GitHub API file operations, and repository evidence artifacts.
4. Do not assume that a $0 billable display means unlimited usage or that Actions minutes have reset.
5. Avoid commits to `main`, PR creation, or PR updates when an existing `push` / `pull_request` workflow could start automatically.
6. Never merge a PR without explicit approval.

## Workflows found in the current repository baseline
The four existing workflows include automatic event triggers:
- `.github/workflows/daily-project-progress.yml`: scheduled daily run.
- `.github/workflows/pui89-security-audit.yml`: scheduled weekly, push and pull-request runs.
- `.github/workflows/pui89-automation-quality.yml`: push and pull-request runs.
- `.github/workflows/quality.yml`: push and pull-request runs.

**Important:** creating/updating a pull request or pushing to the default branch can start these workflows. This quota guard does not silently modify or disable existing workflows.

## How to stop automatic hosted-minute consumption now
Repository owner action required:
1. Open repository **Settings → Actions → General**.
2. Under **Actions permissions**, select **Disable actions** if no Actions are to run at all; save the setting.
3. If Actions must remain available, keep them disabled operationally and do not dispatch workflows until explicit approval and quota confirmation.
4. Check **Settings → Billing and licensing → Usage** (or the account's current billing/usage page) to confirm actual minutes and storage.

The connected GitHub capability used for this implementation can read workflow definitions and repository files, but it does not expose a supported workflow-disable or billing-budget write operation. No unsupported API call is attempted.

## Local guard
Run without installing packages:
```bash
python .github/scripts/audit_actions_budget.py --root .
```
Exit code 1 means automatic workflow triggers were detected; inspect the JSON report. This is a static source audit, not a live quota monitor and not a GitHub enforcement setting.

## Status
- Guard script: IMPLEMENTED on this branch.
- Workflow inventory: DOCUMENTED from repository files.
- Live billing/quota: NOT VERIFIED in this session.
- Repository Actions disabled: NOT DONE; requires repository Settings owner action.
- No GitHub Actions triggered by this work.
- No PR opened and no merge performed, to avoid pull-request-triggered workflows.
