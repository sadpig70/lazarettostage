# LazarettoStage

![LazarettoStage infographic](assets/LazarettoStage_infographic.svg)

LazarettoStage builds staged quarantine and release-observation schedules for engineered organisms.

It turns an organism trait profile and ecosystem coupling profile into:

1. a release risk band,
2. tiered quarantine durations,
3. sampling cadence,
4. rollback triggers,
5. escalation conditions,
6. JSON or Markdown reports.

Boundary: this project materializes a standalone SA-EVX candidate. It is not production-certified CIX/EVX/AOX output.

```text
source_round=SA-EVX-20260611-001
cross_model_certified=false
production_promotion_required=true
```

## Install

```bash
python -m pip install -e .
```

## Quick Start

```bash
python -m lazarettostage sample -o examples/organism_traits.json -c examples/ecosystem_coupling.json
python -m lazarettostage run -t examples/organism_traits.json -c examples/ecosystem_coupling.json --full -o examples/stage_report.json
python -m lazarettostage run -t examples/organism_traits.json -c examples/ecosystem_coupling.json --markdown -o examples/stage_report.md
```

## Why It Exists

Engineered organisms can move faster than ecological observation. LazarettoStage borrows the lazaretto idea from maritime quarantine: release only advances through timed observation tiers, with rollback triggers tied to persistence, dispersal, and protected-habitat signals.

## Development

```bash
python -m pytest -q
```

Runtime dependencies: none beyond the Python standard library.
