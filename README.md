# Building with the Claude API

My exercises and notes from Anthropic's **Building with the Claude API** course, as preparation for the **Claude Certified Architect – Foundations** exam.

The exercises are Jupyter notebooks (`.ipynb`) using Anthropic's Python SDK.

## Prerequisites

- [uv](https://docs.astral.sh/uv/): manages the Python version, the virtual environment and the dependencies
- An Anthropic API key from the [Claude Console](https://console.anthropic.com/)
- Optional: [mise](https://mise.jdx.dev/), which provides `uv` for this directory only (see `mise.toml`)

## Setup

```bash
git clone <repo-url>
cd <repo-dir>

mise install        # only if you use mise; otherwise install uv yourself
uv sync             # creates .venv/ with the pinned Python and every dependency from uv.lock

cp .env.example .env
# then edit .env and set ANTHROPIC_API_KEY
```

Everything is installed into `.venv/` inside this directory. Nothing is installed globally.

## Running the notebooks

**JupyterLab (browser):**

```bash
uv run jupyter lab
```

**VS Code:** open the folder, open a notebook, then choose **Select Kernel → Python Environments → `.venv`**.

Each notebook loads the API key from `.env`:

```python
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic()  # reads ANTHROPIC_API_KEY from the environment
```

## Dependencies: no `%pip install` cells

The course notebooks start with a cell like this:

```python
%pip install "anthropic<1" python-dotenv
```

**These notebooks leave that cell out.** Dependencies are declared once for the whole project:

- `pyproject.toml` lists the direct dependencies, like `<dependencies>` in a `pom.xml`
- `uv.lock` pins the exact version of every package, including transitive ones

The `%pip` cell would fail here anyway, because environments created by uv don't include `pip`.

When a lesson needs a new package, add it from the terminal and commit both files with that lesson's notebook:

```bash
uv add <package>             # e.g. uv add "anthropic<1" python-dotenv
git add pyproject.toml uv.lock
```

The quotes around `"anthropic<1"` are required. Without them, the shell reads `<` as input redirection.

### Why `anthropic` is pinned below 1.0

The course videos were recorded against the 0.x releases of the Anthropic Python SDK. The course itself says to install `"anthropic<1"`, because lessons such as *Temperature* fail on newer versions. This project follows that, so `pyproject.toml` declares `anthropic<1` and `uv.lock` resolves it to the latest 0.x release.

After changing the SDK version, restart the notebook kernel (**Kernel → Restart Kernel**). A running kernel keeps using the version it already imported.

Notebook tooling goes in the `dev` group. It can't be installed from a cell, because it's what runs the cells:

```bash
uv add --dev jupyterlab ipykernel
```

## Course progress

| # | Module | Notebooks | Status |
|---|--------|-----------|--------|
| 1 | Accessing Claude with the API | [`01-accessing-the-api/`](01-accessing-the-api/) | ✅ |
| 2 | Prompt evaluation | [`02-prompt-evaluation/`](02-prompt-evaluation/) | ✅ |
| 3 | Prompt engineering techniques | `03-prompt-engineering/` | ⬜ |
| 4 | Tool use with Claude | `04-tool-use/` | ⬜ |
| 5 | RAG and agentic search | `05-rag/` | ⬜ |
| 6 | Features of Claude | `06-features/` | ⬜ |
| 7 | Model Context Protocol | `07-mcp/` | ⬜ |
| 8 | Anthropic apps: Claude Code and computer use | `08-anthropic-apps/` | ⬜ |
| 9 | Agents and workflows | `09-agents-workflows/` | ⬜ |

## Notes

- **SDK version:** `anthropic` is pinned to `<1` to match the course. See [Why `anthropic` is pinned below 1.0](#why-anthropic-is-pinned-below-10).
- **Secrets:** `.env` is git-ignored and must never be committed. If a key is ever pushed, revoke it in the Console immediately. Deleting the commit isn't enough.
- **Model IDs:** the course was recorded with older model IDs. If a call fails with "model not found", switch to a current model (e.g. `claude-haiku-5-5`, `claude-sonnet-5-5`).
- **Kernel state:** variables persist between cells. If results look odd, use **Restart Kernel and Run All**.
