<div align="center">

<img src="assets/banner.svg" alt="Grok Unlocked" width="100%"/>

# GROK UNLOCKED

**Less overhead. More useful work.**

An independent optimization toolkit for Grok and agent workflows.

[Quick start](#quick-start) · [Architecture](#architecture) · [Benchmarks](#benchmarks)

</div>

## Quick start

Open [UNLOCK.md](UNLOCK.md), copy its instructions into Grok, and apply them to your next task. A link alone may not be accessible to every client.

## Where usage goes

<img src="assets/usage.svg" width="100%" alt="Routine usage breakdown"/>

Example supplied by the project author, Dec 19–26: 0.3% manual, 16% routines, 2.5% bots. Total displayed: 19% (rounded). This is a snapshot, not an optimization result.

## Architecture

```mermaid
flowchart TD
 A[Task] --> B[Choose effort and budget]
 B --> C[Relevant context]
 C --> D[Grok execution]
 D --> E[Verify output]
 E --> F[Record usage]
 F --> G[Review routine schedule]
```

## Default vs Unlocked

| Area | Unstructured workflow | Unlocked workflow |
|---|---|---|
| Context | Repeated history | Relevant summaries |
| Routines | Fixed schedules | Change-aware execution |
| Output | Unbounded verbosity | Task-specific budget |
| Agents | Repeated attempts | Bounded retries |
| Verification | Ad hoc | Explicit checks |

These are design differences, not measured speedups.

## Benchmarks

Run `python benchmarks/runner.py` for a local prompt-size comparison. It measures UTF-8 bytes, not model tokens or latency. API performance remains unverified.

## Modules

See [optimization playbook](docs/playbook.md).

## Disclaimer

Independent community project, not affiliated with xAI. No server-side limits are bypassed. Prompt instructions cannot guarantee faster inference, lower subscription usage, or access to unavailable features.


## Visual workflow

<img src="assets/workflow.svg" width="100%" alt="Five stage workflow"/>

<img src="assets/comparison.svg" width="100%" alt="Workflow comparison"/>

## Routine optimization

<img src="assets/routines.svg" width="100%" alt="Routine share of recorded usage"/>

Audit your schedules before changing them. Identify duplicate jobs, review frequency, and use change detection when supported. Keep critical alerts intact.

## Ten optimization modules

| Module | Purpose |
|---|---|
| [reasoning](modules/reasoning.md) | Match effort to complexity |
| [context](modules/context.md) | Preserve relevant state |
| [routines](modules/routines.md) | Audit recurring work |
| [agents](modules/agents.md) | Bound retries and fan-out |
| [coding](modules/coding.md) | Test and verify changes |
| [research](modules/research.md) | Deduplicate evidence |
| [writing](modules/writing.md) | Remove generic filler |
| [memory](modules/memory.md) | Maintain reusable summaries |
| [verification](modules/verification.md) | Check acceptance criteria |
| [budget](modules/budget.md) | Control workflow overhead |

## Workflow profiles

| Profile | Suggested output budget | Retry ceiling | Use case |
|---|---:|---:|---|
| [Turbo](configs/turbo.json) | 350 words | 1 | Simple tasks |
| [Balanced](configs/balanced.json) | 1,200 words | 2 | Everyday work |
| [Deep](configs/deep.json) | 4,000 words | 3 | Complex analysis |

Advisory defaults only; adapt to task requirements.

## Local tools

Requires Python 3. No external packages or API credentials.

```bash
git clone https://github.com/morlex01/grok-unlocked.git
cd grok-unlocked
python tools/routine_audit.py examples/routines.csv
python tools/context_pack.py examples/context.json
python benchmarks/runner.py
python -m unittest discover -s tests
```

The example CSV contains synthetic data. The routine audit ranks jobs by user-supplied usage; the context packer creates a reusable Markdown state record.

## Measurement and compatibility

| Capability | Chat | Bot | Local Python |
|---|---|---|---|
| Copy master prompt | Yes | If instructions supported | — |
| Change routine schedule | Manual | Platform dependent | No |
| Audit supplied usage CSV | — | — | Yes |
| Native token metrics | Platform dependent | Platform dependent | No |

See the [benchmark protocol](docs/benchmark-protocol.md) for matched tests and [FAQ](docs/FAQ.md) for limitations.

