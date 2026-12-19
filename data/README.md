# Data Analyst Plugin

A data analyst plugin primarily designed for [Cowork](https://claude.com/product/cowork), Anthropic's agentic desktop application — though it also works in Claude Code. SQL queries, data exploration, visualization, dashboards, and insight generation. Works with any data warehouse, any SQL dialect, and any analytics stack.

This fork adds [machine-learning](skills/machine-learning/SKILL.md) for development and [validate-model](skills/validate-model/SKILL.md) for independent review. Use this fork’s Data directory for those commands.

## Installation

```
claude plugin marketplace add .
claude plugin install data@knowledge-work-plugins
```

## What It Does

This plugin transforms Claude into a data analyst collaborator. It helps you explore datasets, write optimized SQL, build visualizations, create interactive dashboards, and validate analyses before sharing with stakeholders.

### With a Data Warehouse Connection

Connect your data warehouse MCP server (e.g., Snowflake, Databricks, BigQuery, or any SQL-compatible database) for the best experience. Claude will:

- Query your data warehouse directly
- Explore schemas and table metadata
- Run analyses end-to-end without copy-pasting
- Iterate on queries based on results

### Without a Data Warehouse Connection

Without a data warehouse connection, paste SQL results or upload CSV/Excel files for analysis and visualization. Claude can also write SQL queries for you to run manually, and then analyze the results you provide.

## Commands

| Command | Description |
|---------|-------------|
| `/analyze` | Answer data questions -- from quick lookups to full analyses |
| `/explore-data` | Profile and explore a dataset to understand its shape, quality, and patterns |
| `/write-query` | Write optimized SQL for your dialect with best practices |
| `/create-viz` | Create publication-quality visualizations with Python |
| `/build-dashboard` | Build interactive HTML dashboards with filters and charts |
| `/validate-data` | Review analysis methodology, accuracy and bias |
| `/machine-learning` | Train, tune and compare models on development data |
| `/validate-model` | Check leakage, overfitting, evaluation splits and model metrics without refitting |
| `/data-context-extractor` | Document warehouse concepts, definitions and metrics |

## Skills

| Skill | Description |
|-------|-------------|
| `sql-queries` | SQL best practices across dialects, common patterns, and performance optimization |
| `data-visualization` | Chart selection, Python viz code patterns, and design principles |
| `statistical-analysis` | Descriptive stats, trend analysis, outlier detection, and hypothesis testing |

### Local model workflow

1. Reserve a final test set. Use the [comparison runner](skills/machine-learning/references/runner.md) on development rows with an appropriate split.
2. Give the original development CSV and private evidence JSON to the [replay checker](skills/validate-model/references/replay.md). Never load an untrusted model file. A reproducible score still requires a review of leakage and deployment assumptions.

## Example Workflows

### Ad-Hoc Analysis

```
You: /analyze What was our monthly revenue trend for the past 12 months, broken down by product line?

Claude: [Writes SQL query] → [Executes against data warehouse] → [Generates trend chart]
       → [Identifies key patterns: "Product line A grew 23% YoY while B was flat"]
       → [Validates results with sanity checks]
```

### Data Exploration

```
You: /explore-data users table

Claude: [Profiles table: 2.3M rows, 47 columns]
       → [Reports: created_at has 0.2% nulls, email has 99.8% cardinality]
       → [Flags: status column has unexpected value "UNKNOWN" in 340 rows]
       → [Suggests: "High-value dimensions to explore: plan_type, signup_source, country"]
```

### Query Writing

```
You: /write-query I need a cohort retention analysis -- users grouped by signup month,
     showing what % are still active 1, 3, 6, and 12 months later. We use Snowflake.

Claude: [Writes optimized Snowflake SQL with CTEs]
       → [Adds comments explaining each step]
       → [Includes performance notes about partition pruning]
```

### Dashboard Building

```
You: /build-dashboard Create a sales dashboard with monthly revenue, top products,
     and regional breakdown. Here's the data: [pastes CSV]

Claude: [Generates self-contained HTML file]
       → [Includes interactive Chart.js visualizations]
       → [Adds dropdown filters for region and time period]
       → [Opens in browser for review]
```

### Pre-Share Validation

```
You: /validate-data [shares analysis document]

Claude: [Reviews methodology] → [Checks for survivorship bias in churn analysis]
       → [Verifies aggregation logic] → [Flags: "Denominator excludes trial users
          which could overstate conversion rate by ~5pp"]
       → [Confidence: "Ready to share with noted caveat"]
```

## Connecting Your Data Stack

> If you see unfamiliar placeholders or need to check which tools are connected, see [CONNECTORS.md](CONNECTORS.md).

This plugin works best when connected to your data infrastructure. Add MCP servers for:

- **Data Warehouse**: Snowflake, Databricks, BigQuery, Definite, or any SQL-compatible database
- **Analytics/BI**: Amplitude, Looker, Tableau, or similar
- **Notebooks**: Jupyter, Hex, or similar
- **Spreadsheets**: Google Sheets, Excel
- **Data Orchestration**: Airflow, dbt, Dagster, Prefect
- **Data Ingestion**: Fivetran, Airbyte, Stitch

Configure MCP servers in your `.mcp.json` or Claude Code settings to enable direct data access.

## Local setup

Snowflake, Databricks and Definite require a configured endpoint. See [Connectors](CONNECTORS.md). The data context packager requires Python 3.10+ and PyYAML and produces a ZIP archive.

## Skill guide

| Skill | When to use it |
|---|---|
| [analyze](skills/analyze/SKILL.md) | Answer metric lookups, investigate trends, compare groups or write stakeholder reports. |
| [build-dashboard](skills/build-dashboard/SKILL.md) | Build an interactive HTML dashboard with charts, filters, and tables. |
| [create-viz](skills/create-viz/SKILL.md) | Create, revise or code publication-quality Python charts from query results, CSV or DataFrames. |
| [data-context-extractor](skills/data-context-extractor/SKILL.md) | Generate or improve a company-specific data analysis skill by extracting tribal knowledge from analysts. |
| [data-visualization](skills/data-visualization/SKILL.md) | Select, critique or explain charts. |
| [explore-data](skills/explore-data/SKILL.md) | Profile and explore a dataset to understand its shape, quality, and patterns. |
| [machine-learning](skills/machine-learning/SKILL.md) | Train, tune or compare machine learning models for classification, regression, forecasting or clustering. |
| [pytorch-patterns](skills/pytorch-patterns/SKILL.md) | Implement or debug PyTorch modules, tensor shapes, datasets, training loops, evaluation mode and checkpoints. |
| [recsys-pipeline-architect](skills/recsys-pipeline-architect/SKILL.md) | Design or implement a top-K recommendation pipeline, feed or reranker around an existing scorer. |
| [sql-queries](skills/sql-queries/SKILL.md) | Write correct, performant SQL across all major data warehouse dialects (Snowflake, BigQuery, Databricks, PostgreSQL, etc.). |
| [statistical-analysis](skills/statistical-analysis/SKILL.md) | Apply statistical methods including descriptive stats, trend analysis, outlier detection, and hypothesis testing. |
| [validate-data](skills/validate-data/SKILL.md) | Check an analysis and reconcile differences between two reports using evidence for each adjustment. |
| [validate-model](skills/validate-model/SKILL.md) | Audit existing models, experiments, notebooks and predictions. |
| [write-query](skills/write-query/SKILL.md) | Write optimized SQL for your dialect with best practices. |
| [structured-text-extraction](skills/structured-text-extraction/SKILL.md) | Extract records from repeated text layouts, preserve their sources and flag ambiguous fields. |

See [source credits](THIRD-PARTY-NOTICES.md).
