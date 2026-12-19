---
name: prompt-enhancer
description: Turns a rough or vague request into a clear, structured prompt before work starts. Fills in the missing goal, audience, context, constraints, output format and success criteria, pulls in project context files when they exist, and can look up at most three references. Use when the user says "improve this prompt", "make this prompt better", "rapikan prompt ini", or hands over a one-line idea that needs to be made specific before another skill or model acts on it. Works for any domain (writing, data analysis, code, UI, research), not tied to one tool.
---

# Prompt Enhancer

Turn a rough idea into a prompt that another model or skill can act on without guessing.

## When to use

- The user gives a short, vague ask and wants it sharpened first.
- A prompt gave poor results and the user wants it fixed.
- Another skill needs a precise brief before it runs.

Do not use it when the user's request is already specific enough to act on. Then just act.

## Step 1: Find what is missing

Check the input against this list. Note each gap.

| Element | Question | If missing |
|---|---|---|
| Goal | What result should exist at the end? | Infer from the input; ask if two readings are equally likely |
| Audience | Who reads or uses the result? | Infer from context; default to the user |
| Context | What does the model need to know (data, codebase, course, prior decisions)? | Pull from project files (Step 2) |
| Constraints | Length, language, tools, style, things to avoid | Add only what the user or project files state |
| Output format | File type, structure, sections, table, code | Pick the format that fits the goal |
| Success criteria | How to tell the result is good | Write 2 to 4 checkable criteria |
| Examples | Sample input or output | Add one short example only if it removes real ambiguity |

If the goal itself is unclear, stop and ask one question. Do not invent a goal.

## Step 2: Read project context

Look for these files in the working directory, in order, and read only those that exist:

1. `CLAUDE.md` or `AGENTS.md` for conventions and rules
2. `README.md` for what the project is
3. `DESIGN.md` for visual rules, when the prompt is about UI
4. Any file the user names

Copy only the parts that bear on this prompt. Never paste a whole file.

## Step 3: Optional reference lookup (capped)

Look up references only when the prompt depends on facts or conventions the model may not know (a library's current API, a citation style, a domain standard).

- Maximum 3 references per prompt.
- Prefer official docs and primary sources.
- Record each as one line: source, what it adds.
- Skip this step when project files already answer it. It costs tokens.

## Step 4: Rewrite

Apply these moves:

- Replace vague words with concrete terms. "Make a chart" becomes "a line chart of monthly sales, x-axis month, y-axis revenue in IDR".
- State the goal in the first line.
- Group the rest under short headings: Context, Task, Constraints, Output, Done when.
- Number the steps when order matters.
- Keep the user's own wording for anything they were specific about.
- Add nothing the user did not ask for or the project does not require.

## Step 5: Output

Default: return the enhanced prompt as text in this shape.

```
[One line: the goal]

Context:
- ...

Task:
1. ...

Constraints:
- ...

Output:
- ...

Done when:
- ...

References (if any, max 3):
- ...
```

Then list, in one or two lines, what you added and why, so the user can remove anything wrong.

If the user asks, write it to a file instead (default name `prompt.md`).

## Example

Input:
> analisis data penjualan

Output:
```
Goal: Find which product categories drive revenue and how that changed over the last 12 months.

Context:
- Data: sales.csv (columns: date, category, qty, price)

Task:
1. Clean the data and report missing or duplicate rows.
2. Compute monthly revenue per category.
3. Rank categories by total revenue and by growth.

Constraints:
- Python with pandas; matplotlib for charts.
- Write explanations in Bahasa Indonesia.

Output:
- One notebook with 3 charts and a short summary.

Done when:
- Every number in the summary matches the tables.
- Each chart has a title, axis labels and units.
```

Added: time range (12 months) and chart library, inferred from the project. Remove if wrong.
