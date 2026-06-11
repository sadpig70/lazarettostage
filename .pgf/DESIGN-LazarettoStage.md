# DESIGN - LazarettoStage

## Gantree

```text
LazarettoStage (done)
    P0_SourceAndDerivativeCheck (done)
        source: SA-EVX-20260611-001 final_integrated_idea.md
        candidate: LazarettoStage
        boundary: cross_model_certified=false
    P1_ModelInputs (done)
        OrganismProfile
        EcosystemCoupling
        MonitoringMethod
    P2_RiskProfile (done)
        trait_pressure
        ecosystem_pressure
        containment_gap
        reversibility
    P3_StageSchedule (done)
        bench_lazaretto
        micro_plot
        buffered_plot
        open_pilot
        monitored_release
    P4_CLIAndReports (done)
        sample
        run JSON
        run Markdown
    P5_Verification (needs-verify)
```

## PPR

```text
def BuildLazarettoStage(organism_traits, ecosystem_coupling):
    organism = parse_organism(organism_traits)
    ecosystem = parse_ecosystem(ecosystem_coupling)
    risk = compute_risk_profile(organism, ecosystem)
    stages = build_schedule(organism, ecosystem)
    report = LazarettoReport(organism, ecosystem, risk, stages, SA_boundary)
    return report
```

## Acceptance Criteria

- Reads organism and ecosystem JSON.
- Emits deterministic JSON and Markdown.
- Risk score stays bounded 0..1.
- Protected habitat coupling increases risk.
- Every stage has gate conditions, rollback triggers, and escalation conditions.
- README and PROJECT_REPORT mark `cross_model_certified=false`.
- No runtime dependencies beyond stdlib.

## Non-Goals

- No biological authorization.
- No legal or ecological advice.
- No direct lab or field control.
- No production-certified CIX/EVX/AOX claim.

## Derivative Check

LazarettoStage is distinct from:

- `FieldRoot`: farm telemetry routing vs engineered-organism release staging.
- `CoverGate`: insurance/gate framing vs non-market observation cadence.
- `RefusalOption` and `VetoEscrow`: priced rights/escrow vs staged quarantine schedule.
- `AgencyResidue` and `Epigenetic Escrow`: patient agency / escrow vocabulary vs ecological release observation.

Verdict: pass, with explicit SA boundary.
