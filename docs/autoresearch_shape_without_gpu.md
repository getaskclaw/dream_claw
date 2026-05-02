# Autoresearch shape without GPU

`karpathy/autoresearch` is useful to Dream Claw because of the loop, not because of the GPU.

Autoresearch has a strong shape:

```text
idea
→ experiment
→ metric
→ keep or discard
→ log
→ repeat
```

Dream Claw should use the same shape for creative work:

```text
creator brief
→ draft launch pack
→ score
→ critique weak point
→ repair
→ rescore
→ proof ledger
```

## What to copy

Copy these ideas:

- one clear loop
- one file that tells the agent how to work: `program.md`
- fixed scoring rules
- small edit surface
- before/after records
- a result log that proves progress
- repeatable local command

## What not to copy

Do not copy these parts:

- GPU training dependency
- long overnight runs
- ML-only metric
- CUDA setup
- heavy data prep

Dream Claw should stay fast and local.

## Dream Claw version

Autoresearch metric:

```text
val_bpb, lower is better
```

Dream Claw metrics:

```text
hook, clarity, proof, look, pace, readme
```

Autoresearch editable file:

```text
train.py
```

Dream Claw editable artifacts:

```text
launch message
proof pack
post thread
demo copy
README
browser control room state
```

Autoresearch output:

```text
results.tsv
```

Dream Claw output:

```text
proof_ledger.jsonl
proof_pack.md
workflow_record.md
human_tasks/*.md
```

## Why this is better for us

A GPU training demo is impressive, but slow and mostly invisible.

Dream Claw can be:

- fast
- visual
- local
- easy to record
- easy for judges to understand

The demo should make the loop visible in under one minute.

## The line

> Dream Claw improves creative work in a loop, then proves what changed.

That is the part worth building.
