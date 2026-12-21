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
