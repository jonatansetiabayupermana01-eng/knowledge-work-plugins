# Design Plugin

A design productivity plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. Helps with design critique, system management, UX writing, accessibility, research synthesis, and developer handoff. Works with any design team — standalone with your input, supercharged when you connect Figma and other tools.

## Installation

```bash
claude plugin marketplace add .
claude plugin install design@work-plugins
```

## Companion plugins

Two third-party design plugins are listed in the same marketplace under the design category. Installing `design@work-plugins` installs both automatically as dependencies (Claude Code 2.1.319 or later for updates). They come from their own repositories at a pinned commit and are not part of this plugin.

| Plugin | What it adds | License |
|---|---|---|
| [impeccable](https://github.com/pbakaus/impeccable) | Frontend design commands such as polish, audit and critique, with anti-pattern detection | Apache-2.0 |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) | One design direction drawn from the brief for websites, landing pages and dashboards, checked in a local browser | MIT |

To install either one on its own:

```bash
claude plugin install impeccable@work-plugins
claude plugin install taste-skill@work-plugins
```

## Commands

Explicit workflows you invoke with a slash command:

| Command | Description |
|---|---|
| `/design-critique` | Get structured design feedback — usability, visual hierarchy, accessibility, and consistency |
| `/design-system` | Audit, document, or extend your design system — components, tokens, patterns |
| `/design-handoff` | Generate developer handoff specs — measurements, tokens, states, interactions, and edge cases |
| `/ux-copy` | Write or review UX copy — microcopy, error messages, empty states, onboarding flows |
| `/accessibility-review` | Run an accessibility audit — WCAG compliance, color contrast, screen reader, and keyboard navigation |
| `/research-synthesis` | Synthesize user research — interviews, surveys, usability tests into actionable insights |

All commands work **standalone** (describe your design or paste screenshots) and get **supercharged** with MCP connectors.

## Skills

Domain knowledge Claude uses automatically when relevant:

| Skill | Description |
|---|---|
| `design-critique` | Evaluate designs for usability, visual hierarchy, consistency, and adherence to design principles |
| `design-system-management` | Manage design tokens, component libraries, and pattern documentation |
| `ux-writing` | Write effective microcopy — clear, concise, consistent, and brand-aligned |
| `accessibility-review` | Audit designs and code for WCAG 2.1 AA compliance |
| `user-research` | Plan, conduct, and synthesize user research — interviews, surveys, usability testing |
| `design-handoff` | Create comprehensive developer handoff documentation from designs |

## Example Workflows

### Getting Design Feedback

```
/design-critique
```

Share a Figma link, screenshot, or describe your design. Get structured feedback on usability, visual hierarchy, consistency, and accessibility.

### Auditing Your Design System

```
/design-system audit
```

I'll review your component library for consistency, completeness, and naming conventions. Get a report with specific improvement recommendations.

### Writing UX Copy

```
/ux-copy error messages for payment flow
```

Get context-appropriate copy with tone guidance, alternatives, and localization notes.

### Developer Handoff

```
/design-handoff
```

Share a Figma link and get a complete spec: measurements, design tokens, component states, interaction notes, and edge cases.

### Accessibility Check

```
/accessibility-review
```

Share a design or URL. Get a WCAG 2.1 AA compliance report with specific issues, severity, and remediation steps.

### Synthesizing Research

```
/research-synthesis
```

Upload interview transcripts, survey results, or usability test notes. Get themes, insights, and prioritized recommendations.

## Standalone + Supercharged

Every command and skill works without any integrations:

| What You Can Do | Standalone | Supercharged With |
|-----------------|------------|-------------------|
| Design critique | Describe or screenshot | Figma MCP (pull designs directly) |
| Design system | Describe your system | Figma MCP (audit component library) |
| Handoff specs | Describe or screenshot | Figma MCP (exact measurements, tokens) |
| UX copy | Describe the context | Knowledge base (brand voice guidelines) |
| Accessibility | Describe or screenshot | Figma MCP, analytics for real usage data |
| Research synthesis | Paste transcripts | User feedback tools (pull raw data) |

## MCP Integrations

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

Connect your tools for a richer experience:

| Category | Examples | What It Enables |
|---|---|---|
| **Design tool** | Figma | Pull designs, inspect components, access design tokens |
| **User feedback** | Intercom, Productboard | Raw feedback, feature requests, NPS data |
| **Project tracker** | Linear, Asana, Jira | Link designs to tickets, track implementation |
| **Knowledge base** | Notion | Brand guidelines, design principles, research repository |
| **Product analytics** | Amplitude, Mixpanel | Usage data for research synthesis and design decisions |

See [CONNECTORS.md](CONNECTORS.md) for the full list of supported integrations.

## Skill guide

| Skill | When to use it |
|---|---|
| [accessibility-review](skills/accessibility-review/SKILL.md) | Run an accessibility review for WCAG 2.1 or 2.2 AA on a design or page, or inspect native mobile interactions. |
| [design-critique](skills/design-critique/SKILL.md) | Get structured design feedback on usability, hierarchy, and consistency. |
| [design-handoff](skills/design-handoff/SKILL.md) | Generate developer handoff specs from a design. |
| [design-system](skills/design-system/SKILL.md) | Audit, document, or extend your design system. |
| [extract-design-md](skills/extract-design-md/SKILL.md) | Extract a DESIGN.md design system from frontend source code or a live website URL. |
| [frontend-design-direction](skills/frontend-design-direction/SKILL.md) | Choose a visual direction for a web page, application, or dashboard before implementation or redesign. |
| [motion-foundations](skills/motion-foundations/SKILL.md) | Motion tokens, spring presets, performance rules, device adaptation, accessibility enforcement, and SSR safety for React / Next.js using motion/react. |
| [motion-patterns](skills/motion-patterns/SKILL.md) | Production-ready animation patterns for React / Next.js — button, modal, toast, stagger, page transitions, exit animations, scroll, and layout — built on motion-foundations tokens and springs. |
| [motion-advanced](skills/motion-advanced/SKILL.md) | Advanced motion patterns for React / Next.js — drag & drop, gestures, text animations, SVG path drawing, custom hooks, imperative sequences (useAnimate), loaders, and the full API decision tree. |
| [research-synthesis](skills/research-synthesis/SKILL.md) | Synthesize user research into themes, insights, and recommendations. |
| [user-research](skills/user-research/SKILL.md) | Plan, conduct, and synthesize user research. |
| [ux-copy](skills/ux-copy/SKILL.md) | Write or review UX copy — microcopy, error messages, empty states, CTAs. |

See [source credits](THIRD-PARTY-NOTICES.md).
