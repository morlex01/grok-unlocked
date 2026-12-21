# Routine optimization

## Objective
Inventory schedules, dependencies and outputs. Use change detection when supported, avoid duplicate jobs, and preserve critical alerts. Review actual usage after a full cycle.

## Ready-to-copy instruction
> Inventory schedules, dependencies and outputs. Use change detection when supported, avoid duplicate jobs, and preserve critical alerts. Review actual usage after a full cycle. Report any unsupported capabilities and preserve the user's requirements.

## Example
A daily digest can skip unchanged inputs, but security alerts must still run.

## Verification
- Compare the same task with and without this instruction.
- Record quality, elapsed time and usage if available.
- Reject changes that reduce correctness or omit required information.
