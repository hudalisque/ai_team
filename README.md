# AI Team — Human-Governed Multi-Agent Control Plane

AI Team is a small Python experiment for coordinating GPT and Claude under explicit human control.

It is not trying to make autonomous agents run away and modify your system. The point is the opposite: keep multiple AI models useful while preserving clear human authority, auditability, and approval gates.

## Why this exists

Most multi-agent demos focus on automation. This project focuses on *governance*:

- GPT is useful for strategy, structure, and critique.
- Claude is useful for implementation review and code generation.
- The human remains the final decision maker.
- Risky actions should be proposed, not silently executed.
- Logs should make it possible to understand what happened later.

In short:

```text
Human intent
  → GPT: strategy / architecture / cross-check
  → Claude: implementation / code review / concrete plan
  → Human: approve, reject, redirect, or pause
```

## Current status

This is an MVP / research prototype. The code is intentionally simple so the interaction pattern can be inspected and changed quickly.

Current capabilities:

- Route a message to GPT only with `@GPT`
- Route a message to Claude only with `@Claude`
- Run a default collaboration flow: GPT design → Claude review → human decision
- Analyze a source-code folder with two-agent review
- Save raw session logs and human-readable cognitive transcripts
- Keep API keys out of source control via `.env`

## Design principles

- **Default = no automatic execution**
- **Human-in-the-loop before irreversible actions**
- **Transparent transcripts over hidden state**
- **Small working prototype over over-engineered framework**
- **Model disagreement is useful signal, not a bug**

## Repository layout

```text
ai_team.py                                      # main interactive script
requirements.txt                               # Python dependencies
.env.example                                   # local environment template
requirements.md                                # MVP requirements and scope
philosophy.md                                  # project philosophy
research_plan.md                               # research direction
research_methodology.md                        # evaluation methodology
AI_TEAM Operational Control Plane — ...md       # control-plane discussion summary
AI_TEAM Research Planning Directive.md         # planning directive
ai_team_transcript_logging_directive_v_1.md    # logging/transcript design
docs/architecture/operation_guard_model.md     # governance model notes
```

Runtime-generated files are ignored:

```text
logs/
analysis_report_*.md
.env
```

## Quick start

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd <repo>/ai_team
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS / Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API keys

```bash
cp .env.example .env
```

Then edit `.env`:

```env
OPENAI_API_KEY=<OPENAI_API_KEY>
ANTHROPIC_API_KEY=<ANTHROPIC_API_KEY>
CLAUDE_BACKEND=manual
```

`CLAUDE_BACKEND=manual` means the script can prepare prompts for Claude Code / Claude subscription workflows instead of forcing Anthropic API usage. Use `api` only if you intentionally want direct Anthropic API calls.

### 5. Run

```bash
python ai_team.py
```

## Basic usage

Send a message to GPT only:

```text
@GPT Review this architecture from a long-term product strategy perspective.
```

Send a message to Claude only:

```text
@Claude Review this implementation plan for edge cases and code complexity.
```

Use the default team flow:

```text
Design a minimal tool that lets two AI agents review the same project, but requires human approval before writing files.
```

The script will ask the human what to do next instead of automatically continuing.

## What makes this different

This project treats multi-agent AI as an *operational control problem*, not just a chat orchestration problem.

The important questions are:

- Who is allowed to decide?
- What must be logged?
- When should an agent stop and ask?
- How do we prevent silent escalation from “suggest” to “execute”?
- How do we compare two model judgments without pretending either is authoritative?

## Roadmap

Potential next steps:

- Cleaner CLI commands for `chat`, `analyze`, and `generate`
- Test suite for routing and logging behavior
- Safer report generation with structured metadata
- Optional web UI for human approval gates
- Pluggable model backends
- Example transcripts / demo walkthrough
- Clearer evaluation metrics for multi-agent disagreement

## Safety notes

Do not commit `.env` or local logs. This repository includes `.gitignore` rules for secrets and generated transcripts, but you should still review changes before pushing.

Recommended before publishing:

```bash
git status
```

Check that `.env` is not tracked:

```bash
git ls-files .env ai_team/.env
```

## License

MIT. See `LICENSE`.
