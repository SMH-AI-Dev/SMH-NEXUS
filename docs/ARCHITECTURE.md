# SMH NEXUS — Initial Architecture

## Design objective

A modular, local-first pipeline that preserves source evidence and converts authorized activity into validated, reusable knowledge.

```text
[OS Adapters] [AI Agents] [Apps] [Workspace] [Browser] [Imports]
     \       |         |          |          /
      +-------+---------+----------+---------+
                         |
                 [Source Adapters]
                         |
                [Permission Gate]
                         |
               [Normalized Event Bus]
                         |
                 [Task Correlator]
                         |
          +--------------+---------------+
          |                              |
      [Raw Store]                  [Event Index]
          |                              |
      [Redaction] -----------------------+
          |
      [Curation / Human Review]
          |
     +----+--------------------+
     |                         |
 [Knowledge Engine]       [Dataset Builder]
     |                         |
 [RAG / Experience Graph] [Evaluation Lab]
                               |
                         [Training Lab]
                               |
                         [Model Registry]
```

## Architectural boundaries

- **Collectors observe; they do not decide training eligibility.**
- **Permission Gate** validates source scope before an event is accepted.
- **Raw Store** preserves the original authorized record, subject to retention and deletion policy.
- **Redaction** creates a derived safe representation; it does not silently rewrite raw evidence.
- **Curation** assigns quality and review states.
- **Knowledge Engine** may index approved, redacted content for retrieval.
- **Dataset Builder** exports only records whose permissions and review state allow the selected purpose.
- **Training Lab** consumes versioned datasets and never reads arbitrary raw storage directly.

## Product platform and localization direction

Windows is the first supported desktop platform, not a permanent architectural limitation. Keep domain logic, storage, event contracts, adapters and UI services independent of Windows-only APIs. Isolate native collectors and packaging behind platform-specific modules. English is the primary/default UI language; Persian is a supported locale with full RTL layout and bidirectional text. All user-facing strings must be localizable rather than hard-coded.

## Initial Stage 1 implementation

The first release is intentionally small:

- PySide6 desktop shell.
- SQLite metadata and event persistence.
- Versioned database schema.
- Canonical event envelope.
- Local-only configuration.
- About page.
- Unit tests.

No observer is active in Stage 1. No browser extension, agent scraping, model training, cloud service or background collection is included yet.

## Data lifecycle

`observed -> stored -> redacted -> curated -> approved -> indexed/exported`

Records can also be excluded, quarantined or deleted. These are separate states, not interchangeable labels.

## Multi-source and cross-platform observer strategy

NEXUS is multi-source by design: no collector is the primary source of truth. Dedicated agent/application adapters are the preferred source for semantic data such as conversations, tool calls and task outcomes. Browser, workspace, import and manual-capture integrations complement them. OS adapters provide contextual evidence only. On Windows, selected Event Log channels, ETW, process APIs, filesystem watchers and (later) USN Journal may be used with explicit opt-in. These signals do not inherently reveal an agent's private conversation and must never replace dedicated agent adapters. Keep OS-specific implementations behind platform interfaces so macOS and Linux adapters can be added later without changing the event model or core pipeline.

## Correlation

Correlate events using explicit task/session identifiers where available. Otherwise use time windows, process ancestry, workspace identity and event relationships with a confidence score. Never present heuristic correlation as certainty.

## Storage strategy

Start with SQLite. Keep an abstraction boundary so large event volumes can later move analytical workloads to DuckDB/Parquet and semantic retrieval to a vector store without rewriting collectors.
