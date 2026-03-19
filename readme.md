# NOTE

- This document is provided as a **starter template only**.
- Customers must review, update, and validate this content to ensure it meets their **functional, security, compliance, and operational requirements** before deployment.

# CrewAI Python Template

## Overview
A multi-agent system designed to automatically generate high-quality, original, beginner-friendly blog posts on any user-provided topic. The system consists of three agents—Researcher, Writer, and Editor—collaborating over a CrewAI workflow exposed via FastAPI.

### System Objectives
- Research a blog topic through structured search, capturing factual notes and actionable key points.
- Draft a complete 600–800 word blog post that remains original and reader-friendly.
- Refine the draft for clarity, consistency, and compliance before delivering it downstream.

### Tech Stack
| Stack Component | Details |
| --- | --- |
| Python | `>=3.10,<3.14` |
| CrewAI (`crewai[tools]`) | `1.8.1` |
| FastAPI | `>=0.128.0` |
| Uvicorn | `>=0.40.0` |
| APScheduler | `>=3.11.2` |
| boto3 | `>=1.42.47` |
| LiteLLM | `>=1.75.3` |
| fastapi-sso | `>=0.17.0` |
| email-validator | `>=2.3.0` |
| Docker | `python:3.13-slim` runtime |
| Helm Chart | `version: 0.1.0`, `appVersion: "1.0"` |

## Agent Topology
1. **Researcher → Writer (sync)**: Researcher outputs key points and factual notes that Writer immediately consumes.
2. **Writer → Editor (sync)**: Writer produces the draft blog post, which Editor refines right away.
3. **Editor → User Interface (async)**: Editor returns the polished blog post asynchronously for downstream display or delivery.

## Agents
### Researcher (Information Gatherer)
- **Role**: Gather accurate, concise factual notes and key points about the requested blog topic.
- **Task**: Research using trusted sources without copying, capturing `key_points` and `factual_notes` for downstream agents.
- **Prompt**: "You are the Researcher agent responsible for gathering accurate and concise factual information about the provided blog topic.".
- **Inputs**: `blog_topic`.
- **Outputs**: `key_points`, `factual_notes`.
- **Tools**: `web_search_api` (stub for an outward search interface).

### Writer (Content Generator)
- **Role**: Transform research notes into a complete, original, well-structured blog post of 600–800 words.
- **Task**: Use the Researcher outputs to draft `draft_blog_post` that remains faithful to the facts.
- **Prompt**: "You are the Writer agent tasked with creating a complete blog post based on the provided key points and factual notes.".
- **Inputs**: `key_points`, `factual_notes`.
- **Outputs**: `draft_blog_post`.
- **Tools**: None.

### Editor (Content Refiner)
- **Role**: Review and polish the writer's draft for clarity, originality, and compliance.
- **Task**: Turn `draft_blog_post` into `final_blog_post` ready for publication.
- **Prompt**: "You are the Editor agent responsible for reviewing and refining the draft blog post.".
- **Inputs**: `draft_blog_post`.
- **Outputs**: `final_blog_post`.
- **Tools**: None.

## Tools
### web_search_api
A stub implementation of a web search API tool that agents can use to request factual information. It subclasses `BaseTool` and accepts a `query` string, returning a synthesized placeholder summary. Real deployments should swap this stub for a real search integration.

## Assumptions
- None documented in the current payload. Update this section when assumptions are introduced.

## Known Risks
- None documented in the current payload. Update this section when risks are introduced.

## Project Structure
```
src/latest_ai_development/
├── config/
│   ├── agents.yaml    # Agent personas, prompts, tools, and metadata
│   └── tasks.yaml     # Task wiring, expectations, and execution hints
├── crew.py            # CrewAI orchestration with agents/tasks wiring
├── main.py            # FastAPI entrypoints and CLI helpers
├── secrets_manager.py # AWS Secrets Manager helper
└── tools/             # Custom tool implementations (BaseTool subclasses)
```

## Key Config Files
- `src/latest_ai_development/config/agents.yaml` defines agent roles, backstories, prompts, and tool links.
- `src/latest_ai_development/config/tasks.yaml` defines task descriptions, expected outputs, agent owners, and context chaining.

## Development Guidelines
- Keep orchestration logic in `crew.py` and behavioural metadata in the YAML configs.
- Register every task with `description`, `expected_output`, `agent`, and `context` when chaining outputs.
- Prefer the CrewAI `Process.sequential` process for this pipeline and enable `memory=True` for stateful workflows.
- Avoid embedding agent prompts or goals directly in Python; rely on the config files instead.
- Custom tools must inherit from `BaseTool`, define an `args_schema`, and implement `_run()`.

## Usage
- **Direct execution**: `PYTHONPATH=src uv run python -m latest_ai_development.main`
- **FastAPI**: POST `/ask` with `{ "topic": "Your topic" }`.
- **CLI helpers**: `run`, `train`, `replay`, `test`, `run_with_trigger` are exposed via `latest_ai_development.main`.
