---
name: cicd
description: Create or improve CI pipelines, release automation and deployment gates in GitHub Actions, GitLab CI or equivalent systems. Use for automated delivery changes. Skip one-off local checks.
---

# CI/CD

Inventory triggers, runner trust, existing required checks, build commands and destination environments. Trace which code and inputs each job executes and what credentials it receives.

1. Keep untrusted pull requests isolated from publish credentials, privileged runners and shared writable release caches. Use read-only defaults. Grant only job-specific permissions. Keep untrusted event values out of inline shell code. Prefer scoped, short-lived credentials.
2. Run fast lint and unit checks before costly integration builds. Validate infrastructure plans without applying them. Cache dependencies by platform, tool version and lockfile. Verify a cold run. Avoid duplicate triggers while preserving required checks. Cancel superseded validations only where safe.
3. Pin external actions or includes to reviewed immutable revisions. Build once for release and record source revision, artifact digest and retention. Check semantic version and changelog against compatibility. Promote the same verified artifact with environment-specific configuration.
4. Serialize deployments to each environment. Respect existing release approvals. Define health probes, observation period, abort threshold and a compatible previous artifact or migration recovery.
5. Validate syntax and event selection with existing tools. Exercise a failing change and a clean build. Distinguish local checks from observed hosted runs. Report permissions added and release steps still untested.

For Actions check the [secure use reference](https://docs.github.com/en/actions/reference/security/secure-use) against the selected runner and event.

## Read only as needed

- For failed builds or release design use [pipeline diagnosis and promotion](references/pipeline.md).
- For a dependency-free Python project on a trusted GitLab runner with Python installed adapt the [unittest job](templates/gitlab-unittest.yml). This standalone JSON document is valid YAML. Merge its job mapping into existing pipelines after checking [GitLab syntax](https://docs.gitlab.com/ci/yaml/) and lint the merged configuration.
