# PROJECT REPORT - LazarettoStage

## Origin

- Source artifact: `.sa-evx/rounds/SA-EVX-20260611-001/final_integrated_idea.md`
- Source candidate: `LazarettoStage - Engineered-Organism Quarantine Staging Planner`
- Source insight: `INS-L6-002`
- Validation boundary: standalone single-runtime materialization
- `cross_model_certified`: false
- `production_promotion_required`: true

This is not production-certified CIX/EVX/AOX output. It is a concrete project built from an SA-EVX integrated candidate.

## Product Primitive

`graduated-quarantine-staging`: staged release-observation for engineered organisms, keyed to trait pressure, ecosystem coupling, containment confidence, and monitoring capability.

## Differentiation

- Not `FieldRoot`: FieldRoot routes multi-vendor farm sensor telemetry; LazarettoStage schedules engineered-organism release observation.
- Not `CoverGate`: CoverGate is insurance/gate oriented; LazarettoStage emits non-market quarantine tiers.
- Not `RefusalOption` or `VetoEscrow`: no priced rights, no escrow, no option market.
- Not `AgencyResidue` or `Epigenetic Escrow`: this MVP avoids patient-agency and escrow framing; it is a release staging planner.

## Architecture

```text
organism_traits.json
    -> parse_organism
ecosystem_coupling.json
    -> parse_ecosystem
compute_risk_profile
    -> trait_pressure + ecosystem_pressure + containment_gap
build_schedule
    -> bench_lazaretto -> micro_plot -> buffered_plot -> open_pilot -> monitored_release
render
    -> JSON / Markdown
```

## PGF Mapping

| Lens / source idea | Module | Role |
|---|---|---|
| SA-EVX standalone candidate | `planner.py` | staged quarantine schedule |
| `INS-L6-002` ecological safety loop gap | `models.py` | traits, habitats, vectors, monitoring |
| Derivative guard | `PROJECT_REPORT.md`, README boundary | SA boundary and non-market framing |
| Materialization playbook | `.pgf/*`, tests, CLI, SVG | package and verification evidence |

## R1-R3 Risk Mitigation

- R1: False sense of biosafety certainty. Mitigation: output is a planning aid, not a release authorization.
- R2: Hidden derivative drift toward market/gate vocabulary. Mitigation: no price, escrow, option, market, or gate objects in the core model.
- R3: Monitoring lag ignored. Mitigation: lag and sensitivity affect cadence and rollback triggers.

## Non-Goals

- No biological release approval.
- No laboratory protocol generation.
- No legal, medical, agricultural, or ecological advice.
- No direct equipment control.
- No production AOX/CIX/EVX certification claim.

## Verification

Local verification should run:

```bash
python -m pytest -q
python -m lazarettostage sample -o examples/organism_traits.json -c examples/ecosystem_coupling.json
python -m lazarettostage run -t examples/organism_traits.json -c examples/ecosystem_coupling.json --full -o examples/stage_report.json
python -m lazarettostage run -t examples/organism_traits.json -c examples/ecosystem_coupling.json --markdown -o examples/stage_report.md
```

## Next Steps

- Add calibrated ecological models if real domain experts provide validated parameters.
- Add side-by-side comparison of alternative monitoring portfolios.
- Add promotion package back to production CIX/EVX/AOX if cross-model certification is required.
