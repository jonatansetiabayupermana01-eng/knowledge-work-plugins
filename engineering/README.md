# Engineering Plugin

A software engineering plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Helps with standups, code review, architecture decisions, incident response, debugging, and technical documentation. Works with any engineering team — standalone with your input, supercharged when you connect your source control, project tracker, and monitoring tools.

## Installation

```bash
claude plugin marketplace add .
claude plugin install engineering@work-plugins
```

## Commands

Explicit workflows you invoke with a slash command:

| Command | Description |
|---|---|
| `/standup` | Generate a standup update from your recent activity — commits, PRs, tickets, and chat |
| `/code-review` | Review code changes — security, performance, style, and correctness |
| `/debug` | Structured debugging session — reproduce, isolate, diagnose, and fix |
| `/architecture` | Create or evaluate architecture decisions — ADR format with trade-off analysis |
| `/incident-response` | Run an incident response workflow — triage, communicate, mitigate, and write postmortem |
| `/deploy-checklist` | Pre-deployment checklist — verify tests, review changes, check dependencies, confirm rollback plan |

All commands work **standalone** (paste code, describe your system, upload files) and get **supercharged** with MCP connectors.

## Skills

Domain knowledge Claude uses automatically when relevant:

| Skill | Description |
|---|---|
| `code-review` | Review code for bugs, security issues, performance, and maintainability |
| `incident-response` | Triage and manage production incidents — status updates, runbooks, postmortems |
| `system-design` | Design systems and services — architecture diagrams, API design, data modeling |
| `tech-debt` | Identify, categorize, and prioritize technical debt — build a remediation plan |
| `testing-strategy` | Design test strategies — unit, integration, e2e coverage, test plan creation |
| `documentation` | Write and maintain technical documentation — READMEs, API docs, runbooks, onboarding guides |

## Example Workflows

### Morning Standup

```
/standup
```

If your tools are connected, I'll pull your recent commits, PR activity, and ticket updates. Otherwise, tell me what you worked on and I'll format it.

### Code Review

```
/code-review https://github.com/org/repo/pull/123
```

Share a PR link, paste a diff, or point to files. Get a structured review covering security, performance, correctness, and style.

### Debugging an Issue

```
/debug Users are getting 500 errors on the checkout page
```

Walk through a structured debugging process: reproduce, isolate, diagnose, fix. I'll help you think through it systematically.

### Architecture Decision

```
/architecture Should we use a message queue or direct API calls between services?
```

Get a structured ADR with options analysis, trade-offs, and a recommendation.

### Incident Response

```
/incident-response The payments service is returning 503s
```

Start an incident workflow: triage severity, draft communications, track timeline, and generate a postmortem when resolved.

### Pre-Deploy Check

```
/deploy-checklist auth-service v2.3.0
```

Get a customized deployment checklist based on your service and what's changing.

## Standalone + Supercharged

Every command and skill works without any integrations:

| What You Can Do | Standalone | Supercharged With |
|-----------------|------------|-------------------|
| Standup updates | Describe your work | Source control, Project tracker, Chat |
| Code review | Paste diff or code | Source control (pull PRs automatically) |
| Debug sessions | Describe the problem | Monitoring (pull logs and metrics) |
| Architecture decisions | Describe the system | Knowledge base (find prior ADRs) |
| Incident response | Describe the incident | Monitoring, Incident management, Chat |
| Deploy checklists | Describe the deploy | CI/CD, Source control |

## MCP Integrations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your tools for a richer experience:

| Category | Examples | What It Enables |
|---|---|---|
| **Source control** | GitHub, GitLab | PR diffs, commit history, branch status |
| **Project tracker** | Linear, Jira, Asana | Ticket status, sprint data, assignments |
| **Monitoring** | Datadog, New Relic | Logs, metrics, alerts, dashboards |
| **Incident management** | PagerDuty, Opsgenie | On-call schedules, incident tracking, paging |
| **Chat** | Slack, Teams | Team discussions, standup channels |
| **Knowledge base** | Notion, Confluence | ADRs, runbooks, onboarding docs |

See [CONNECTORS.md](CONNECTORS.md) for the full list of supported integrations.

## Settings

Create a local settings file at `engineering/.claude/settings.local.json` to personalize:

```json
{
  "name": "Your Name",
  "title": "Software Engineer",
  "team": "Your Team",
  "company": "Your Company",
  "techStack": ["Python", "TypeScript", "PostgreSQL", "AWS"],
  "defaultBranch": "main",
  "deployProcess": "canary"
}
```

The plugin will ask you for this information interactively if it's not configured.

## Skill guide

| Skill | When to use it |
|---|---|
| [api-design](skills/api-design/SKILL.md) | Design REST endpoints, HTTP semantics, pagination, filtering, retries and error responses. |
| [architecture](skills/architecture/SKILL.md) | Record architecture decisions and define terms in a project glossary. |
| [benchmark](skills/benchmark/SKILL.md) | Measure web page performance, HTTP latency or build and test duration before and after a change. |
| [code-review](skills/code-review/SKILL.md) | Review code changes for security, performance, and correctness. |
| [contract-first](skills/contract-first/SKILL.md) | Align independently deployed API or event consumers and providers using a versioned schema, compatible fixtures and contract tests. |
| [database-migrations](skills/database-migrations/SKILL.md) | Plan or implement database schema changes, data backfills and index rollouts. |
| [debug](skills/debug/SKILL.md) | Structured debugging session — reproduce, isolate, diagnose, and fix. |
| [deploy-checklist](skills/deploy-checklist/SKILL.md) | Pre-deployment verification checklist. |
| [documentation](skills/documentation/SKILL.md) | Document a project and trace an onboarding path through its code. |
| [incident-response](skills/incident-response/SKILL.md) | Run an incident response workflow — triage, communicate, and write postmortem. |
| [mcp-server-patterns](skills/mcp-server-patterns/SKILL.md) | Design, implement or debug a Model Context Protocol server. |
| [prototype](skills/prototype/SKILL.md) | Build a disposable interactive experiment to answer a specific question about business logic, state transitions or a UI layout. |
| [python-testing](skills/python-testing/SKILL.md) | Write, run or troubleshoot Python tests with pytest fixtures, parametrization, exception checks and mocks. |
| [standup](skills/standup/SKILL.md) | Generate a standup update from recent activity. |
| [system-design](skills/system-design/SKILL.md) | Design systems, services, and architectures. |
| [tech-debt](skills/tech-debt/SKILL.md) | Identify, categorize, and prioritize technical debt. |
| [testing-strategy](skills/testing-strategy/SKILL.md) | Design a test plan and verify the change before a pull request. |
| [pr](skills/pr/SKILL.md) | Use when writing a PR body. |
| [conventional-commit-review](skills/conventional-commit-review/SKILL.md) | Reviews staged changes and drafts a Conventional Commits-compliant commit message with the right type, scope, and length. |
| [implement](skills/implement/SKILL.md) | Manual only. `/engineering:implement` · Implement a piece of work based on a spec or set of tickets. |
| [implement-spec](skills/implement-spec/SKILL.md) | Manual only. `/engineering:implement-spec` · Implement the result of /to-spec and /to-tickets in code. |

See [source credits](THIRD-PARTY-NOTICES.md).
