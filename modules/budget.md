# Budget control

## Objective
Set explicit limits on tool calls, retries and output length where supported. Stop on blockers and request approval before expanding scope.

## Ready-to-copy instruction
> Set explicit limits on tool calls, retries and output length where supported. Stop on blockers and request approval before expanding scope. Report any unsupported capabilities and preserve the user's requirements.

## Example
Use a three-attempt retry ceiling for noncritical tasks.

## Verification
- Compare the same task with and without this instruction.
- Record quality, elapsed time and usage if available.
- Reject changes that reduce correctness or omit required information.
