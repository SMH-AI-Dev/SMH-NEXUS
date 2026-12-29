# SMH NEXUS

**Personal AI Experience, Knowledge & Model Evolution Engine**

> Turn digital work into structured experience, experience into reusable knowledge, and knowledge into better local AI systems.

SMH NEXUS is a local-first platform, with Windows as its first supported desktop target and a cross-platform-ready architecture designed to collect permitted activity signals from AI agents, developer tools, browsers, applications and the operating system; correlate them into meaningful tasks; curate high-quality datasets; build a long-term knowledge base; and support controlled local-model improvement.

## Project principles

- **Local-first and privacy-first:** no telemetry, cloud inference, or external upload by default.
- **Permission-based collection:** each source is opt-in, independently configurable, visible and revocable.
- **Raw data is immutable:** processed and curated outputs never silently overwrite source records.
- **Provenance everywhere:** every event and training example records its origin, timestamp, permissions and processing history.
- **Evidence before learning:** distinguish observed facts, inferred conclusions, synthetic examples and human-verified outcomes.
- **Broad knowledge scope:** software engineering is an important domain, not the only domain.
- **Adapters, not fragile scraping:** prefer official APIs, export formats, local logs, extension APIs and documented integration points.
- **Human control:** review, redact, export and delete controls are first-class features.

## Current development status

The repository starts with **Stage 1: foundation and local application shell**. The first implementation establishes the project structure, local SQLite event store, basic desktop dashboard and tests. OS observers, agent adapters, browser extension, curation, knowledge graph and training workflows are subsequent stages and must not be represented as already implemented.

See [the master project prompt](docs/PROJECT_MASTER_PROMPT.md) and [architecture](docs/ARCHITECTURE.md).

## Product direction

English is the primary interface language. Persian is supported with proper RTL layout. Windows is the initial target; the core architecture is designed to accommodate macOS and Linux adapters in later releases.

NEXUS uses multiple independent data-source adapters. Windows Event Log and ETW are optional contextual sources, never the primary source of agent conversations or a replacement for dedicated agent/application integrations.

## Quick start (Windows PowerShell)

Requires Python 3.11 or newer.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
python -m smh_nexus
```

Run tests:

```powershell
pytest
```

## Initial scope

1. Desktop application shell.
2. Local database and event model.
3. Explicit source registry and collection permissions (foundation).
4. Health/status dashboard.
5. Testable architecture for future observers and adapters.

## About

**Seyed Mehdi Hosseini**  
Computer Software Engineer and AI Specialist

- Email: [dev.smh.ai@gmail.com](mailto:dev.smh.ai@gmail.com)
- GitHub: [SMH-AI-Dev](https://github.com/SMH-AI-Dev/)
- Hugging Face: [SMH-DEV-AI](https://huggingface.co/SMH-DEV-AI/)
- LinkedIn: [SMH-DEV-AI](https://www.linkedin.com/in/SMH-DEV-AI/)

SMH NEXUS is an independent project. Third-party names and trademarks belong to their respective owners.
