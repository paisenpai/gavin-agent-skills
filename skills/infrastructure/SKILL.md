---
name: infrastructure
description: Configure containers, orchestration, infrastructure as code and operating environments. Use for reproducibility, drift, service rollout or incident recovery. Skip provider selection and application-only changes.
---

# Infrastructure

Identify target environment, account, region, host or cluster context, state owner and authorization. Compare declared and observed configuration before changing it. Record healthy baseline and stop conditions.

- For Docker and Compose pin reviewed images, exclude local secrets from build contexts, minimize runtime privileges, specify persistent volumes and test rebuild, startup and shutdown. Document which settings differ in staging.
- For Kubernetes distinguish readiness from liveness and slow startup. Set requests and limits from observations. Check rollout capacity, service selectors, storage and termination behavior. Test a failed rollout away from production.
- For Terraform or OpenTofu check backend, workspace, provider locks and state protection. Format, validate and inspect the plan for replacement, deletion, drift or new cost. Protect plan files as sensitive. Replan after drift and apply only within authorization.
- For Linux services verify process identity, port binding, reverse proxy headers, TLS renewal and log rotation. Test configuration before reload and retain a recovery access path.

During incidents preserve redacted timeline evidence, stabilize service with the smallest reversible mitigation and verify from the user path. Confirm error rate, latency, saturation and data integrity. Record a runbook with trigger, owner, safe actions, rollback, tested restore and escalation thresholds.

## Read only as needed

- For container images or Compose services use [build and runtime checks](references/containers.md).
- For infrastructure changes use [plan and rollout review](references/rollout.md).
