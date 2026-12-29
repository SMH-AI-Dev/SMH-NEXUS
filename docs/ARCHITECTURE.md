# SMH NEXUS — Initial Architecture

## Design objective

A modular, local-first pipeline that preserves source evidence and converts authorized activity into validated, reusable knowledge.

```text
[Windows] [Agents] [Workspace] [Browser] [Manual Imports]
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

## Windows observer strategy

Use documented interfaces and opt-in scopes. Windows Event Log and ETW provide system/application event streams; process APIs provide process metadata; filesystem watchers and (later) USN Journal can help identify workspace changes. These signals do not inherently reveal an agent's private conversation. Agent-specific adapters are required to capture semantic activity.

## Correlation

Correlate events using explicit task/session identifiers where available. Otherwise use time windows, process ancestry, workspace identity and event relationships with a confidence score. Never present heuristic correlation as certainty.

## Storage strategy

Start with SQLite. Keep an abstraction boundary so large event volumes can later move analytical workloads to DuckDB/Parquet and semantic retrieval to a vector store without rewriting collectors.
