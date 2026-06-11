# VERIFY - LazarettoStage

## Commands

```text
python -m pytest -q # 7 passed in 0.47s
python -m lazarettostage sample -o examples/organism_traits.json -c examples/ecosystem_coupling.json
python -m lazarettostage run -t examples/organism_traits.json -c examples/ecosystem_coupling.json --full -o examples/stage_report.json
python -m lazarettostage run -t examples/organism_traits.json -c examples/ecosystem_coupling.json --markdown -o examples/stage_report.md
PowerShell XML parse for assets/LazarettoStage_infographic.svg # svg ok
```

## Acceptance

- Risk profile bounded and deterministic.
- Protected habitat increases release risk.
- Higher risk extends total observation duration.
- CLI sample/run smoke passes.
- SVG XML parse passes.

## Verdict

Pass.
