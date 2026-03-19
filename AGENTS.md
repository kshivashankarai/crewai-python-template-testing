# Agents Documentation

## Overview
This project orchestrates a CrewAI-powered pipeline that turns a user-provided topic into an original, beginner-friendly blog post through three specialized agents.

## Architecture
- **Agents**: Researcher → Writer → Editor.
- **Process**: Sequential CrewAI workflow with `memory=True` enabled for stateful reasoning.
- **LLM Provider Control**: Driven by the `PROVIDER` environment variable (OPENAI / AZURE / OLLAMA). Each agent may override its model via `RESEARCHER_MODEL_NAME`, `WRITER_MODEL_NAME`, or `EDITOR_MODEL_NAME`.
- **Tooling**: The Researcher is bolstered by a `web_search_api` stub tool that stands in for a real search integration.

## Agents
### Researcher Agent
- **Role**: Information Gatherer
- **Goal**: Collect accurate, concise factual notes and key points about the requested blog topic using reliable sources without copying verbatim.
- **Prompt**: You are the Researcher agent responsible for gathering accurate and concise factual information about the provided blog topic.
- **Inputs**: `blog_topic` from the API request.
- **Outputs**: `key_points` and `factual_notes` delivered to the Writer.
- **Tooling**: `web_search_api` for stubbed fact hunting.

### Writer Agent
- **Role**: Content Generator
- **Goal**: Use the key points and factual notes to draft a complete 600–800 word blog post that is original, structured, and easy to digest.
- **Prompt**: You are the Writer agent tasked with creating a complete blog post based on the provided key points and factual notes.
- **Inputs**: `key_points`, `factual_notes` from the Researcher.
- **Outputs**: `draft_blog_post` for the Editor to polish.
- **Tooling**: None required; the agent crafts text from context.

### Editor Agent
- **Role**: Content Refiner
- **Goal**: Review the writer's draft for clarity, originality, and compliance, then deliver the final polished version.
- **Prompt**: You are the Editor agent responsible for reviewing and refining the draft blog post.
- **Inputs**: `draft_blog_post`.
- **Outputs**: `final_blog_post` delivered asynchronously to the user interface.
- **Tooling**: None required.

## Workflow
1. **Researcher** performs a synchronous investigation, emitting `key_points` and `factual_notes`.
2. **Writer** synchronously consumes those outputs to draft `draft_blog_post`.
3. **Editor** receives the draft, refines it, and passes `final_blog_post` asynchronously to the interface for display or delivery.

## Configuration Files
### agents.yaml
Located at `src/latest_ai_development/config/agents.yaml`. It defines bespoke roles, goals, prompts, inputs/outputs, tooling, and model overrides per agent.

### tasks.yaml
Located at `src/latest_ai_development/config/tasks.yaml`. It defines each task's description, expected output, agent owner, and context relationships that chain the workflow.

## Tools
### web_search_api
Located at `src/latest_ai_development/tools/web_search_api.py`. This BaseTool subclass accepts a search query and returns a synthesized placeholder summary. Swap it out for a real search integration when ready to fetch live facts.

## Integration Notes
- FastAPI `/ask` endpoint still feeds the crew with `topic` and current year inputs.
- Deployments must keep the Docker and Helm templates untouched in this repo.
- Secrets and provider selection follow the conventions detailed in `crew.py`.

## Environment Variables
- `PROVIDER`: LLM provider selection (default: `OLLAMA`).
- `RESEARCHER_MODEL_NAME`, `WRITER_MODEL_NAME`, `EDITOR_MODEL_NAME`: Optional per-agent model overrides.
- `OPENAI_API_KEY` / `OPENAI_API_KEY_SECRET`: Required when `PROVIDER=OPENAI`.
- `AZURE_OPENAI_URL`, `AZURE_OPENAI_API_VERSION`, `API_KEY_SECRET`: Required when using Azure.

## Notes
- The crew uses deterministic generation parameters (temperature=0, top_p=0.3, max_tokens=1024) so results stay consistent across runs.
- Asynchronous delivery from the Editor to the UI keeps the user experience responsive even while the final draft is polished.
