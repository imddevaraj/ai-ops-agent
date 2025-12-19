# Capstone AI Ops Agent

An AI-powered AIOps investigation agent for automated incident response and troubleshooting.

## Features

- **Intelligent Planning**: Uses LLM to decompose incidents into investigation steps
- **Tool Integration**: Integrates with log search, aggregation, and config lookup tools
- **Automated Execution**: Executes investigation plans and aggregates findings

## Setup

### Prerequisites

- Python 3.10 or higher
- OpenAI API key

### Installation

1. Install `uv` (if not already installed):
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

2. Create and activate a virtual environment:
```bash
uv venv
source .venv/bin/activate  # On Unix/macOS
# or
.venv\Scripts\activate  # On Windows
```

3. Install dependencies:
```bash
uv pip install -e .
uv pip install poethepoet
```

4. Set up environment variables:
```bash
export OPENAI_API_KEY="your-api-key-here"
export OPENAI_MODEL="gpt-4"  # Optional, defaults to gpt-4
```

## Usage

Run the investigation agent:
```bash
poe run
```

## Project Structure

```
capstone-ai-ops-agent/
├── src/
│   ├── client/          # LLM client wrapper
│   ├── registry/        # Tool registry
│   ├── planner/         # Investigation planner
│   ├── executor/        # Investigation executor
│   ├── workflow/        # AIOps engine
│   ├── tools/           # Investigation tools
│   ├── models/          # Data models
│   └── main.py          # Entry point
├── datasets/            # Sample incidents
├── pyproject.toml       # Project configuration
└── README.md           # This file
```

## Available Tools

- `insightops_log_search`: Search logs in Rapid7 InsightOps
- `insightops_log_aggregate`: Aggregate log patterns (errors, warnings)
- `service_config_lookup`: Lookup service configuration

## Development

### Available Poe Tasks

- `poe run`: Run the application
- `poe test`: Run tests
- `poe format`: Format code with black
- `poe lint`: Lint code with ruff
- `poe setup`: Display setup instructions
