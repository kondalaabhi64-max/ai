# AgentGenesis

Prompt-to-agent factory: generate a validated workflow specification, then execute it through a bounded tool registry and an optional language model.

## Phase 1

This is a local CLI foundation, not a deployed platform. The offline demo builds a deterministic source-inventory workflow. Live mode requires an OpenAI-compatible API endpoint, model and API key. Source inventory does not verify factual claims or retrieve web pages. No generated code is executed, and arbitrary tool calls are rejected.

Python 3.10+; no third-party dependencies.

```bash
python agentgenesis.py build "Create an AI agent that researches a topic and generates a detailed report with verified sources" --offline --out research.json
python agentgenesis.py run research.json --input "Topic: solar energy" --offline
python -m unittest discover -s tests -v
```

Live configuration (PowerShell):
```powershell
$env:AGENTGENESIS_API_URL = "https://api.openai.com/v1/chat/completions"
$env:AGENTGENESIS_API_KEY = "<your API key>"
$env:AGENTGENESIS_MODEL = "<a model available to your account>"
python agentgenesis.py build "Create a study assistant" --out study.json
python agentgenesis.py run study.json --input "Explain photosynthesis"
```

Never commit API keys. Live mode sends prompts and supplied inputs to the configured provider and may incur charges. Use only trusted provider endpoints. The offline research demo accepts a JSON input with `topic` and `sources` (each with `title`, `url`, `excerpt`). URLs and excerpts are user-supplied, not independently verified.

Next: real search adapters, evidence verification, automated evaluation and repair, architecture optimization, sandboxed code export, and a web dashboard.
