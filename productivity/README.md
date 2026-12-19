# Productivity Plugin

A productivity plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Task management, workplace memory, and a visual dashboard — Claude learns your people, projects, and terminology so it can act like a colleague, not a chatbot.

## Installation

```
claude plugin marketplace add .
claude plugin install productivity@knowledge-work-plugins
```

## What It Does

This plugin gives Claude a persistent understanding of your work:

- **Task management** — A markdown task list (`TASKS.md`) that Claude reads, writes, and executes against. Add tasks naturally, and Claude tracks status, triages stale items, and syncs with external tools.
- **Workplace memory** — A two-tier memory system that teaches Claude your shorthand, people, projects, and terminology. Say "ask todd to do the PSR for oracle" and Claude knows exactly who, what, and which deal.
- **Visual dashboard** — A local HTML file that gives you a board view of your tasks and a live view of what Claude knows about your workplace. Edit from the board or the file — they stay in sync.

## Commands

| Command | What it does |
|---------|--------------|
| `/start` | Initialize tasks + memory, open the dashboard |
| `/update` | Triage stale items, check memory for gaps, sync from external tools if applicable |
| `/update --comprehensive` | Deep scan email, calendar, chat — flag missed todos and suggest new memories |

## Skills

| Skill | Description |
|-------|-------------|
| `memory-management` | Two-tier memory system — CLAUDE.md for working memory, memory/ directory for deep storage |
| `task-management` | Markdown-based task tracking using a shared TASKS.md file |

## Example Workflows

### Getting Started

```
You: /start

Claude: [Creates TASKS.md, CLAUDE.md, memory/ directory, and dashboard.html]
        [Opens the dashboard in your browser]
        [Asks about your role, team, and current priorities to seed memory]
```

### Adding Tasks Naturally

```
You: I need to review the budget proposal for Sarah by Friday,
     draft the Q2 roadmap after syncing with Greg, and follow up
     on the API spec from the Platform team

Claude: [Adds all three tasks to TASKS.md with context]
        [Dashboard updates automatically]
```

### Morning Sync

```
You: /update --comprehensive

Claude: [Scans email, calendar, and chat for new action items]
        [Flags: "Budget proposal review is due tomorrow — still open"]
        [Suggests: "New person mentioned in 3 threads: Jamie Park,
         Design Lead — add to memory?"]
        [Updates stale tasks and fills memory gaps]
```

### Workplace Shorthand

Once memory is populated, Claude decodes your shorthand instantly:

```
You: ask todd to do the PSR for oracle

Claude: "Ask Todd Martinez (Finance lead) to prepare the Pipeline
         Status Report for the Oracle Systems deal ($2.3M, closing Q2)"
```

No clarifying questions. No round trips.

## Data Sources

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your communication and project management tools for the best experience. Without them, manage tasks and memory manually.

**Included MCP connections:**
- Chat (Slack) for team context and message scanning
- Email and calendar (Microsoft 365) for action item discovery
- Knowledge base (Notion) for reference documents
- Project tracker (Asana, Linear, Atlassian, monday.com, ClickUp) for task syncing
- Office suite (Microsoft 365) for documents

**Additional options:**
- See [CONNECTORS.md](CONNECTORS.md) for alternative tools in each category

## Skill guide

| Skill | When to use it |
|---|---|
| [decision-interview](skills/decision-interview/SKILL.md) | Interview the user to resolve a specific choice when asked to "grill me" or "ask me one question at a time." Use for a live dialogue ending in a decision summary. |
| [handoff](skills/handoff/SKILL.md) | Prepare a concise continuation brief when a user wants to resume work in another session or transfer a project to a colleague. |
| [memory-management](skills/memory-management/SKILL.md) | Two-tier memory system that makes Claude a true workplace collaborator. |
| [planning](skills/planning/SKILL.md) | Draft a practical plan for a multi-step personal assignment with constraints, dependencies, and evidence of completion. |
| [prompt-enhancer](skills/prompt-enhancer/SKILL.md) | Turn a rough or vague request into a clear, structured prompt before work starts. |
| [start](skills/start/SKILL.md) | Initialize the productivity system and open the dashboard. |
| [task-management](skills/task-management/SKILL.md) | Simple task management using a shared TASKS.md file. |
| [teach](skills/teach/SKILL.md) | Teach a concept or practical skill through a short lesson, guided practice, and feedback. |
| [to-questionnaire](skills/to-questionnaire/SKILL.md) | Draft an asynchronous questionnaire or meeting worksheet for someone else whose information is needed to make a decision. |
| [update](skills/update/SKILL.md) | Sync tasks and refresh memory from your current activity. |

See [source credits](THIRD-PARTY-NOTICES.md).
