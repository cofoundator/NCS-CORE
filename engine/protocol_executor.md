NCS Protocol Executor — Logical Model

Purpose:
Define how the system processes messages and updates decision state.

Processing Steps:

Receive structured message

Validate message structure

Identify target decision

Check current decision stage

Apply allowed transition rules

Update decision version if revised

Evaluate blocking conditions

Evaluate consensus conditions

Record message in history

Output system state

Possible Outputs:

DECISION_PROGRESSING

REVISION_REQUIRED

BLOCKED

CONSENSUS_REACHED

Invariant Rules:

Invalid messages are rejected

Blocking objections prevent FINAL

Every accepted message is recorded

State transitions must follow lifecycle rules

Status: Execution Model v1