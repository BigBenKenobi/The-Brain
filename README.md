# The Brain

<p align="center">
  <img src="docs/assets/brain-banner.svg" alt="The Brain — Persistent project intelligence" width="100%">
</p>
<p align="center">
  <img src="docs/assets/brain-badges.svg" alt="Python 3.11+ · Local first · Opt-in sharing · CLI and desktop">
</p>
<p align="center">
  <a href="#quick-start">Quick start</a> · <a href="#capabilities">Capabilities</a> · <a href="#documentation">Documentation</a> · <a href="#development-status">Status</a>
</p>

## Never lose your place

Brain captures, preserves and retrieves meaningful project context so you can switch between projects without reconstructing decisions, progress or reasoning.

**The north star: effortless project continuity, not another system to maintain.**

```mermaid
flowchart LR
    A[Capture] --> B[Preserve] --> C[Retrieve] --> D[Resume]
    D -.-> A
```

## Capabilities

| | |
| :--- | :--- |
| **Project continuity**<br>Resume with cited decisions, context and recorded next steps. | **Knowledge preservation**<br>Retain structured records, source excerpts and provenance. |
| **Context retrieval**<br>Search project evidence and retrieve bounded briefings. | **Private by design**<br>Local storage; explicit approval for cross-project sharing. |
| **Automatic refresh**<br>Opt-in, bounded capture with source health reporting. | **Knowledge evolution**<br>Reviewed corrections, immutable history and consolidation. |
| **Retirement readiness**<br>Assess reviewed knowledge survival and known gaps. | **CLI + desktop**<br>Manage knowledge via CLI or browse it in the read-only native interface. |

## Quick start

Requires Python 3.11+ on Linux/POSIX. No core runtime dependencies or model credentials.

```bash
git clone https://github.com/BigBenKenobi/The-Brain.git
cd The-Brain

python3 -m brain --brain /tmp/my-brain init
python3 -m brain --brain /tmp/my-brain ingest /path/to/project
python3 -m brain --brain /tmp/my-brain list
python3 -m brain --brain /tmp/my-brain briefing PROJECT_ID
```

Replace `PROJECT_ID` with the returned project ID. Keep the Brain store outside the ingested project; use a persistent private path instead of `/tmp/my-brain` for real work. The private store is excluded from Git.

**Desktop:** with PySide6 installed, run `./scripts/launch_desktop.sh`. See the [desktop guide](docs/desktop.md).

**Development:** run `python3 -m unittest discover -s tests -v` or `python3 tests/demo.py`. See [contributing](CONTRIBUTING.md).

## Documentation

| Explore | Reference |
| :--- | :--- |
| Product direction | [Vision](docs/vision.md) · [Development plan](docs/development-plan.md) |
| Technical design | [Architecture](docs/architecture.md) · [Security & formats](docs/security-and-formats.md) |
| Capture & retrieval | [Source settings](docs/source-settings.md) · [Automatic refresh](docs/automatic-refresh.md) |
| Knowledge management | [Maintained state](docs/maintained-state.md) · [Retirement standard](docs/knowledge-retirement-standard.md) |
| Storage & models | [Storage compaction](docs/storage-compaction.md) · [Offline model boundary](docs/local-model-evaluation.md) |
| Implementation & evaluation | [Development status](docs/development-status.md) · [Continuity pilot](evaluations/README.md) |
| Full operational reference | **[Technical reference](TECHNICAL-REFERENCE.md)** — complete original README, CLI commands, migration, collection history and validation |

## Development status

A working local CLI and read-only desktop interface. Capture and briefings use deterministic, cited excerpts, not independently verified insights or maintained semantic project state. Automatic capture starts disabled; offline model tooling does not invoke a model. Human resumption-time acceptance remains pending.

Retirement checks never delete sources; knowledge archives are **not recoverable source backups**.

---

<p align="center"><em>Your projects may change. Your knowledge shouldn't disappear.</em></p>
