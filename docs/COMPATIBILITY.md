# Discovery matrix · checked 2026-12-22

Rechecked the linked official paths for v0.2. Codex and Copilot observations below are historical v0.1 evidence. For v0.2 the isolated installer verifies files and resources only. Native discovery, automatic selection and successful use are separate checks. No hosted environment or client UI is certified. In particular Windows Codex may ignore a redirected HOME. For live comparisons use separate disposable OS accounts or VMs, verify actual registered paths first and avoid a production profile switch.

Each path is relative to the user's home or to the project root. Install a directory per skill containing SKILL.md with name and description. Match on description, then load the body and only linked resources needed. The local installer checks files. Codex discovery and selected automatic routes were exercised on Windows. The VS Code Copilot SDK also enumerated the Standard profile. Other clients and hosted environments still need live checks.

Agent | Path for both scopes | Activation and constraints | Evidence
---|---|---|---
[Codex CLI, IDE and desktop](https://developers.openai.com/codex/skills/) | .agents/skills | Automatic or `$` in CLI and IDE. Current ChatGPT desktop documentation uses `@`. Symlinks documented for Codex. | Verified through execution in local CLI and app server. IDE and desktop UI untested.
[Claude Code](https://code.claude.com/docs/en/skills) | .claude/skills | Automatic or /name. Managed policy can limit discovery. Personal files stay local. | Supported by official documentation
[Gemini CLI](https://geminicli.com/docs/cli/skills/) | .agents/skills | Alias takes precedence over .gemini at same scope. Check /skills list and allow activation when prompted. | Supported by official documentation
[GitHub Copilot](https://docs.github.com/en/copilot/concepts/agents/about-agent-skills) | .agents/skills | Match by task on supported surfaces. Check client support. Actions runners need their own checkout. | Verified through execution for discovery in the local VS Code SDK. UI and activation untested.
[Antigravity](https://antigravity.google/docs/customization-discovery/?tab=cli) | .agents/skills | Higher-priority .gemini/config/skills can shadow the shared global folder. | Supported by official documentation. CLI setup incomplete.
[Cursor](https://cursor.com/docs/context/skills) | .agents/skills | Check slash menu locally. Vendor page redirects to Agents Window. Recheck installed version before use. | Experimental
[OpenCode](https://opencode.ai/docs/skills/) | .agents/skills | Compatibility directory. Ask to load skill by name with skill tool. Permissions and compatibility settings can restrict it. | Supported by official documentation

Use copy mode outside tested link environments. Claude compatibility scanning in OpenCode or Copilot may expose both directories with all-agent installs. Pick one host path or disable redundant scanning where available. Check for existing aliases, same names in parent directories and global/project shadows. Installing for one agent can expose the package to others.

## Project instructions

Keep application knowledge in one canonical location. Check existing [Codex AGENTS.md instructions](https://developers.openai.com/codex/guides/agents-md/), [Claude Code memory settings](https://code.claude.com/docs/en/memory), [Gemini CLI context](https://geminicli.com/docs/cli/gemini-md/), [Copilot repository instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions) or [Cursor rules](https://cursor.com/docs/context/rules). Where a client needs a separate file, use the [short pointer pattern](../skills/project-init/references/layout.md) and verify it in a fresh session.

Reload a trusted workspace and ask for a specific skill and its source path. Test an adjacent unrelated prompt too. When selectors are missing, explicitly ask the agent to read the chosen SKILL.md and resolve references relative to it. Bundled Python tools need a permitted shell and Python 3.9+. Read the manual workflow when scripts are unavailable. Local discovery does not imply hosted availability. Never sync credentials.
