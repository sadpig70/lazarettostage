# LazarettoStage Report

## Summary

- Organism: `LS-NFIX-14`
- Site: `wetland-buffer-7`
- Risk band: `watched_lazaretto`
- Release risk: `0.4885`
- Stage count: `5`
- Total duration days: `540`
- Cross-model certified: `false`

## Boundary

- Source round: `SA-EVX-20260611-001`
- Source candidate: `LazarettoStage`
- Production promotion required: `true`

## Risk Profile

- trait_pressure: `0.3495`
- ecosystem_pressure: `0.7068`
- containment_gap: `0.37`
- reversibility: `0.47`
- release_risk: `0.4885`
- risk_band: `watched_lazaretto`

## Stage Plan

### bench_lazaretto

- Duration days: `28`
- Sampling cadence days: `1`
- Monitoring intensity: bench_lazaretto: cadence eDNA + biweekly visual/ecology review
- Gate conditions:
  - bench_lazaretto detection remains within tier boundary for two review windows
  - no protected-habitat signal above baseline variance
  - no unexpected persistence trend across consecutive samples
  - stakeholder review completed every 14 days
- Rollback triggers:
  - confirmed marker outside approved release boundary
  - persistence trend increases across two consecutive sampling windows
  - horizontal-transfer sentinel crosses alert threshold
- Escalation conditions:
  - advance from bench_lazaretto only after all gate conditions pass
  - independent reviewer signs the release-observation packet

### micro_plot

- Duration days: `48`
- Sampling cadence days: `2`
- Monitoring intensity: micro_plot: cadence eDNA + biweekly visual/ecology review
- Gate conditions:
  - micro_plot detection remains within tier boundary for two review windows
  - no protected-habitat signal above baseline variance
  - no unexpected persistence trend across consecutive samples
  - stakeholder review completed every 14 days
- Rollback triggers:
  - confirmed marker outside approved release boundary
  - persistence trend increases across two consecutive sampling windows
  - horizontal-transfer sentinel crosses alert threshold
- Escalation conditions:
  - advance from micro_plot only after all gate conditions pass
  - independent reviewer signs the release-observation packet

### buffered_plot

- Duration days: `80`
- Sampling cadence days: `3`
- Monitoring intensity: buffered_plot: cadence eDNA + biweekly visual/ecology review
- Gate conditions:
  - buffered_plot detection remains within tier boundary for two review windows
  - no protected-habitat signal above baseline variance
  - no unexpected persistence trend across consecutive samples
  - stakeholder review completed every 14 days
- Rollback triggers:
  - confirmed marker outside approved release boundary
  - persistence trend increases across two consecutive sampling windows
  - horizontal-transfer sentinel crosses alert threshold
- Escalation conditions:
  - advance from buffered_plot only after all gate conditions pass
  - independent reviewer signs the release-observation packet

### open_pilot

- Duration days: `144`
- Sampling cadence days: `5`
- Monitoring intensity: open_pilot: cadence eDNA + biweekly visual/ecology review
- Gate conditions:
  - open_pilot detection remains within tier boundary for two review windows
  - no protected-habitat signal above baseline variance
  - no unexpected persistence trend across consecutive samples
  - stakeholder review completed every 14 days
- Rollback triggers:
  - confirmed marker outside approved release boundary
  - persistence trend increases across two consecutive sampling windows
  - horizontal-transfer sentinel crosses alert threshold
  - protected habitat receives any confirmed organism-specific signal
- Escalation conditions:
  - advance from open_pilot only after all gate conditions pass
  - independent reviewer signs the release-observation packet

### monitored_release

- Duration days: `240`
- Sampling cadence days: `6`
- Monitoring intensity: monitored_release: cadence eDNA + biweekly visual/ecology review
- Gate conditions:
  - monitored_release detection remains within tier boundary for two review windows
  - no protected-habitat signal above baseline variance
  - no unexpected persistence trend across consecutive samples
  - stakeholder review completed every 14 days
- Rollback triggers:
  - confirmed marker outside approved release boundary
  - persistence trend increases across two consecutive sampling windows
  - horizontal-transfer sentinel crosses alert threshold
  - protected habitat receives any confirmed organism-specific signal
- Escalation conditions:
  - advance from monitored_release only after all gate conditions pass
  - independent reviewer signs the release-observation packet
