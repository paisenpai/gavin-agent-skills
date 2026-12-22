---
name: cloud-engineering
description: Select hosting, plan a deployment or compare cloud costs and portability. Skip changes limited to pipeline or infrastructure syntax.
---

# Cloud engineering

Capture region, residency, workload shape, peak concurrency, runtime behavior, storage growth, outbound traffic, uptime and tolerable data loss and downtime. Separate hard constraints from estimates. Include local or static delivery for tight budgets.

1. Compare viable compute models such as functions, managed containers and VMs against startup latency, sustained load and operational ownership. Trace DNS, TLS, CDN, origin, private networking, object storage and database access. Isolate environments and assign narrow workload identities.
2. Use the [provider checks](references/providers.md) for the shortlisted options. Verify current prices, quotas, eligibility and service limits directly before cost recommendations. Estimate idle, expected and peak monthly costs with units, region, date and sources. Include backups, logs, egress and minimum capacity. If rates are unknown, show the formula and defer ranking.
3. Define spending alerts, resource owner, expiry and cleanup. Check whether a hard limit exists separately. Obtain authorization before creating billable resources. Document portable configuration, data export and provider-specific dependencies.
4. Design for the required outage scope. Set alarms for user-visible failures, test restore in isolation, and compare recovery time and lost writes to objectives. Rehearse deployment and rollback in an authorized environment.

Return the recommendation with trade-offs, assumptions, verification evidence and remaining cost or reliability risks.

## Read only as needed

- For a hosting shortlist or student budget use the [selection worksheet](references/selection.md).
- For availability or migration use [cutover and cleanup](references/recovery.md).
