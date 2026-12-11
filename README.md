# AgentGenesis v0.3
Prompt-to-agent engineering studio: build a bounded graph, execute it, evaluate explicit fixtures, compare candidates and export JSON.

## Run
Python 3.10+; standard library only.
    python server.py
Open http://127.0.0.1:8000. Offline supports eight templates: research drafts, content audits, CSV statistics, checklists, extractive summaries, keyword extraction, word counts and contact pattern masking, not general AI generation. The original CLI remains available (python agentgenesis.py --help).

    python -m unittest discover -s tests -v
    python benchmark.py

## Live mode
Set environment variables in your terminal or hosting provider; .env.example is not automatically loaded. AGENTGENESIS_API_URL (trusted HTTPS OpenAI-compatible chat-completions endpoint supporting max_tokens), AGENTGENESIS_API_KEY, AGENTGENESIS_MODEL, AGENTGENESIS_ACCESS_TOKEN (strong random secret). Enter the access token in the dashboard; provider key stays server-side. Calls may incur charges. Live provider compatibility requires testing. Scholarly lookup uses the fixed Crossref works endpoint; metadata is not claim verification. Both modes are token-gated.

## Architecture
Discover allowed tools, generate graph, validate topological ordering and output reachability, execute role-labelled nodes in dependency order, evaluate substring assertions, generate up to three designs with prior feedback, and select by fixture pass count then model calls, reported tokens and elapsed time. Model calls limited to 12 per API request. No guarantee of global optimality. Graph roles are model/tool steps, not independent processes. JSON export requires this runtime.

## Deploy
Docker: docker build -t agentgenesis . then docker run --rm -p 127.0.0.1:8000:8000 agentgenesis. Do not expose the local server publicly. Vercel: Other framework, public assets and api/agent.py. No secrets for offline mode. Set provider spending limits and secure credentials for live use. Function timeouts may interrupt complex workflows. Before production add accounts, per-user quotas, persistence, monitoring and independent security review.

## Research
benchmark.py is a smoke benchmark, not novelty evidence. Record wall time, fixture passes and provider-reported tokens/calls (not actual dollar costs). For publication compare with a fixed single-model baseline on held-out diverse tasks using identical models, budgets and blinded scoring, including citation entailment. Repeat runs and report uncertainty. Do not repair on held-out tests.

## Limitations
No arbitrary code generation/execution, full-text evidence verification, external MCP discovery, scheduling, Supabase or production multi-tenant persistence. No stored prompts in application code. Live model and Crossref require separate integration tests. Experimental MVP, not production service.

## Studio interface
Responsive studio with interactive dependency graph, node inspector, JSON editor and import, local saved-agent library, execution trace, local run metadata history, evaluation and candidate comparison, and light/dark theme. Local saved prompts/specs are stored in browser localStorage; access tokens remain in memory. Contact masking is heuristic and does not guarantee anonymization. No cloud database or multi-user accounts.
