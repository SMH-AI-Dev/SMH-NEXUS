# SMH NEXUS — Master Project Prompt

**Project identity:** SMH NEXUS  
**Product type:** Cross-platform-ready, local-first Personal AI Experience, Knowledge & Model Evolution Engine (Windows is the first supported platform)  
**Repository:** https://github.com/SMH-AI-Dev/SMH-NEXUS  
**Owner / About identity:** Seyed Mehdi Hosseini — Computer Software Engineer and AI Specialist

---

## 1. Mission

Build a robust personal AI learning infrastructure that turns permitted digital activity into structured experience, experience into validated knowledge, and knowledge into high-quality datasets and improved local AI systems.

NEXUS is not merely a log viewer, screen recorder, chat exporter or coding assistant. It is a modular platform that can observe authorized sources, correlate events into tasks, preserve provenance, extract reusable knowledge, curate training examples, evaluate models and support controlled model evolution.

The scope must remain broad and domain-independent. Software engineering is an important initial use case, but the architecture must also support research, writing, learning, analysis, electronics, productivity, system operations and other knowledge domains.

## 2. Non-negotiable product principles

1. Local-first: all core functionality must work locally wherever technically possible.
2. Privacy-first: no telemetry, cloud inference, remote upload or third-party analytics by default.
3. Explicit permissions: every data source must be independently opt-in, visible, configurable and revocable.
4. Least privilege: request the minimum permissions required. Do not require administrator privileges for ordinary features.
5. Transparent collection: show what is collected, from where, when, and for what purpose.
6. Raw-data preservation: immutable raw records; processing creates derived records and never silently overwrites originals.
7. Provenance: every record carries source, timestamps, project/task association when known, collection method, permission state, processing version and confidence.
8. Data minimization: exclude passwords, authentication tokens, private keys, payment data and unrelated sensitive content. Redact before indexing or training.
9. Human governance: users can inspect, correct, approve, export and delete records and datasets.
10. No unsupported claims: distinguish observed facts, inferred events, synthetic data and human-verified results.
11. Extensibility: new sources must be added through adapters/plugins without rewriting the core.
12. Reliability: bounded queues, recoverable failures, migrations, backups, structured logs and tests.
13. Localization: English is the primary/default product language. Persian (fa-IR) is a fully supported secondary locale with correct RTL layout, typography and bidirectional text. Keep all UI strings in a localization system; never hard-code user-facing text in widgets.
14. Professional design: polished, restrained, information-dense UI; avoid childish styling and unnecessary decoration.
15. No autonomous training on unreviewed data. Training eligibility must be explicit and auditable.

## 3. Target environment and known hardware

Initial supported OS: Windows 11 Pro for Workstations. Architectural target: cross-platform core with OS-specific capabilities isolated behind platform interfaces, so macOS and Linux can be added in later releases without redesigning the domain model, event pipeline or adapter contract.  
Known workstation: Intel Xeon 11885, 64 GB system RAM, NVIDIA RTX A3000 Laptop GPU with 6 GB VRAM.  
Existing local inference tools: Ollama and LM Studio.

Do not assume this hardware can efficiently pretrain a competitive foundation model. Design training as an optional modular capability. Prioritize retrieval-augmented memory, curated datasets, small-model experiments and parameter-efficient fine-tuning (LoRA/QLoRA) where hardware permits. Provide CPU/offload-aware configuration and warn about performance limitations.

## 4. Core architecture

Build the following independently testable modules:

- **NEXUS Core:** lifecycle, configuration, permissions, service registry and orchestration.
- **Source Registry:** records available sources, adapter status, scopes, permissions and health.
- **Operating-System Adapters:** platform-specific, opt-in observers. On Windows, selected Windows Event Log channels, ETW providers, process metadata, performance counters, filesystem notifications and optional USN Journal integration. On future macOS/Linux releases, use their documented native equivalents. OS logs are only one source family among many; they are never the primary source of semantic agent activity and never replace dedicated application/agent adapters. Do not enable invasive collection by default.
- **Agent Observer:** adapters for local and desktop agents, using official APIs, documented hooks, export formats, local history/logs or user-approved integrations.
- **Code/Workspace Observer:** workspace file events, Git metadata, diffs, terminal/task output and test/build results, only in explicitly selected workspaces.
- **Browser Observer:** companion Chromium extension. Capture only user-authorized sites and selected content. Support manual save and import/export. Do not bypass site access controls, authentication boundaries, CSP, or service terms.
- **System Observer:** process lifecycle and resource metrics (CPU, RAM, GPU/VRAM, disk, network metadata) with configurable sampling and retention.
- **Event Ingestion:** normalized event envelope, bounded queues, deduplication and backpressure.
- **Task Correlator:** connect events from multiple sources into task/session timelines using timestamps, process ancestry, workspace, explicit task IDs and confidence-scored heuristics.
- **Raw Store:** immutable source records and attachment metadata.
- **Data Curator:** normalization, language detection, deduplication, quality filters, PII/secret detection, classification and review queues.
- **Knowledge Engine:** semantic retrieval, entity/relation extraction, experience graph and reusable knowledge records.
- **Dataset Builder:** versioned JSONL/Parquet datasets with schemas, splits, lineage, permissions and validation.
- **Evaluation Lab:** reproducible benchmarks, task-based comparisons, regression tests and model evaluation.
- **Training Lab:** optional LoRA/QLoRA and small-scale pretraining experiments, with explicit compute estimates and checkpoints.
- **Model Registry:** model metadata, dataset lineage, training configuration, evaluation results and rollback support.
- **Desktop UI:** dashboard, sources, activity timeline, tasks, knowledge, datasets, models, settings, privacy and About pages.

## 5. Technology direction

Use these as defaults, not as dogma. Validate compatibility before adding dependencies:

- Python 3.11+ for core services.
- PySide6 for the desktop UI, behind a UI/platform boundary. Validate packaging and native integration separately for each supported OS.
- SQLite for initial local metadata/event store, with schema migrations.
- DuckDB and/or Polars for analytical processing.
- JSONL and Parquet for dataset interchange.
- Qdrant local mode or another replaceable vector-store abstraction for semantic retrieval.
- OpenTelemetry-compatible event/trace concepts where useful.
- Platform-specific documented OS APIs: Windows Event Log / ETW on Windows, with future macOS/Linux equivalents behind separate adapters. Treat OS telemetry as contextual evidence, not a substitute for application-level adapters.
- Chrome/Chromium Manifest V3 extension for browser capture.
- Ollama and OpenAI-compatible local endpoints for inference adapters.
- Hugging Face Datasets, PEFT, TRL and PyTorch for optional data/training workflows.
- Git for source and dataset-manifest versioning.

Do not introduce a heavyweight service stack before a measured need exists. Keep initial installation simple and Windows-friendly.

## 6. Canonical event envelope

Every normalized event should support fields equivalent to:

- event_id (UUID)
- schema_version
- occurred_at_utc
- received_at_utc
- source_id
- source_type
- adapter_name and adapter_version
- event_type
- actor/process metadata when available
- project_id / workspace_id / task_id when known
- payload (typed or JSON)
- content_classification
- permission_scope / consent_record
- redaction_status
- provenance
- confidence (only for inferred fields)
- retention_policy
- integrity metadata

Do not store secrets in payloads. Large attachments should be stored separately with content hashes and references.

## 7. Collection and privacy requirements

- Sources are OFF by default until the user enables them.
- Provide per-source scope selection, pause/resume, status and last-collected timestamp.
- Never implement keylogging, credential harvesting, stealth monitoring, covert screen recording or blanket browser scraping.
- Never collect browser password fields, cookies, session tokens, payment forms or private browsing content.
- Do not infer that access to content grants permission to use it for model training.
- Maintain separate states for collected, redacted, indexed, approved-for-training and deleted.
- A user must be able to exclude a project, folder, domain, process or event type.
- Support retention policies and secure deletion of derived indexes and attachments.
- Before external export or cloud training, show a clear review and confirmation step.
- Respect third-party licenses, terms, confidentiality obligations and other people's privacy.

## 8. Knowledge and learning strategy

Use a layered approach:

1. Searchable raw/processed archive with provenance.
2. RAG memory for immediate reuse of approved knowledge.
3. Experience records and graph relations.
4. Curated supervised examples for SFT.
5. Preference pairs for DPO or similar methods, only when preference labels are meaningful.
6. Optional synthetic data, clearly labeled and checked against verified sources.
7. LoRA/QLoRA fine-tuning of a suitable base model.
8. Small-scale from-scratch experiments only as an educational/research track.

Never equate more data with better data. Avoid training on failed, contradictory, low-quality or unlicensed records without explicit labeling and a defined purpose. Keep evaluation sets separate from training data to prevent leakage.

## 9. Source hierarchy and adapter strategy

NEXUS must be multi-source by design. No single collector is the central truth source. Dedicated adapters for AI agents and applications are the preferred route for semantic content (conversations, tool calls, task state and outcomes) when official/documented access is available. Browser integrations, workspace integrations, explicit imports/manual capture and OS-level signals complement those adapters. Windows Event Log and ETW are optional contextual sources only: useful for process/service/system events, but not a replacement for an agent adapter and never the default/primary data feed. Every source has independent enablement, scopes, health, retention and training-use permissions.

## 10. Agent and source adapter contract

Each adapter must expose a consistent lifecycle and capability description:

- discover / validate
- request or verify permissions
- connect
- health/status
- collect or stream
- normalize
- pause/resume
- disconnect
- diagnostics

Adapters must declare whether they can collect metadata, text, tool calls, file changes, execution results or resource metrics. Missing capabilities must be explicit; do not pretend all agents expose the same information.

Prefer, in order: official APIs; documented extension points; supported local logs/history; user-exported data; user-selected manual capture. UI automation or DOM extraction is a last-resort, opt-in adapter and must not bypass access restrictions.

## 11. UI requirements

Primary navigation:

- Overview
- Live Activity
- Sources & Adapters
- Tasks & Sessions
- Knowledge Graph
- Data Curation
- Datasets
- Evaluation Lab
- Training Lab
- Models
- Privacy & Permissions
- Settings
- About

Dashboard should show collection state, source health, recent tasks, storage use, pending review count and local model status. Use honest empty states and distinguish planned features from implemented ones.

About page must identify:
- Seyed Mehdi Hosseini
- Computer Software Engineer and AI Specialist
- dev.smh.ai@gmail.com
- https://github.com/SMH-AI-Dev/
- https://huggingface.co/SMH-DEV-AI/
- https://www.linkedin.com/in/SMH-DEV-AI/

Do not publish the owner's phone number in public project files unless explicitly requested.

## 12. Development workflow and agent instructions

- Read this master prompt before beginning work and at the start of every implementation stage.
- Save and maintain stage-specific implementation notes and decisions in the repository.
- Work on exactly one stage/section at a time. Do not implement future stages early.
- Do not create a gate called Stage 0. Begin with Stage 1.
- Do not ask the user to confirm an empty folder or repeat decisions already stated here.
- Inspect the existing repository before modifying it. Preserve working code and existing user changes.
- Before coding, state the scope and files expected to change.
- Implement complete working files, not pseudocode or disconnected snippets.
- Add tests for every meaningful behavior.
- Run formatting, static checks and tests available in the environment.
- Inspect the final diff and verify that no unrelated files or secrets changed.
- Before declaring a stage complete, perform a final verification and report exact commands, results, limitations and remaining work.
- Do not claim a build, test, integration or feature works unless it was actually executed and verified.
- Stop after the current stage and wait for explicit user direction before proceeding to the next stage.
- If a requirement cannot be implemented safely or technically, explain why and propose a concrete alternative instead of silently omitting it.

## 13. Stage plan

**Stage 1 — Foundation:** repository structure, Python package, configuration, SQLite schema/migrations, canonical event model, basic PySide6 desktop shell with English default and Persian RTL locale support, About page, tests and Windows quick-start documentation. Keep core modules independent of Windows-only APIs.

**Stage 2 — Source registry and ingestion:** permission model, source registry, event bus/queue, adapter protocol, health and diagnostics.

**Stage 3 — Operating-system adapters (Windows first):** implement opt-in process, selected Event Log, filesystem and performance observations; ETW only after measured need and careful provider selection. Preserve the cross-platform interface and document future macOS/Linux mappings. OS-level signals remain supplementary to agent/application adapters.

**Stage 4 — Workspace and agent adapters:** Git/workspace observation and first documented local-agent integrations.

**Stage 5 — Browser extension:** explicit domain permissions, manual capture and supported browser integrations.

**Stage 6 — Correlation and timelines:** task/session correlation with confidence and provenance.

**Stage 7 — Curation and privacy pipeline:** secret/PII redaction, deduplication, quality scoring and review UI.

**Stage 8 — Knowledge engine:** RAG, embeddings, retrieval and experience graph.

**Stage 9 — Dataset and evaluation:** versioned datasets, quality gates, benchmark and regression evaluation.

**Stage 10 — Training lab:** LoRA/QLoRA workflows, resource estimation, checkpoints and model registry.

**Stage 11 — Continuous improvement:** scheduled curation proposals, human approval, drift/regression checks and controlled model releases.

Stages may be refined as evidence is gathered, but preserve the mission, privacy guarantees and stage-by-stage verification discipline.

## 14. Stage 1 acceptance criteria

Stage 1 is complete only when:

- The package installs in a clean Python 3.11+ virtual environment on Windows.
- The application launches without requiring network access.
- SQLite database is created locally with versioned schema initialization.
- Canonical event records can be inserted and queried.
- The desktop shell has working navigation or clearly functional sections for Overview, Activity, Sources, Datasets, Models, Settings and About (future sections may show honest planned/empty states).
- About page displays the specified public identity and links.
- Tests cover database initialization, event persistence and retrieval.
- README includes exact setup, run and test commands.
- No collection source is enabled by default.
- Final review confirms no secrets, telemetry or network calls were introduced.

**Current instruction:** implement Stage 1 only. Do not start Stage 2 until the user explicitly approves Stage 1 completion.
