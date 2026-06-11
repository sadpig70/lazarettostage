"""Staged release planning logic."""

from __future__ import annotations

from .models import EcosystemCoupling, LazarettoReport, OrganismProfile, RiskProfile, StagePlan
from .validate import clamp, mean


BOUNDARY = {
    "source_round": "SA-EVX-20260611-001",
    "source_artifact": ".sa-evx/rounds/SA-EVX-20260611-001/final_integrated_idea.md",
    "source_candidate": "LazarettoStage",
    "cross_model_certified": False,
    "production_promotion_required": True,
    "validation_level": "standalone_single_runtime_materialization",
}


def compute_risk_profile(organism: OrganismProfile, ecosystem: EcosystemCoupling) -> RiskProfile:
    trait_scores = [
        0.30 * trait.mobility
        + 0.25 * trait.persistence
        + 0.25 * trait.horizontal_transfer
        + 0.20 * trait.ecological_novelty
        for trait in organism.traits
    ]
    reversibility = mean(tuple(trait.reversibility for trait in organism.traits), default=0.5)
    trait_pressure = clamp(mean(tuple(trait_scores)) * (1.08 - 0.28 * reversibility))

    habitat_pressure = mean(tuple(habitat.coupling for habitat in ecosystem.adjacent_habitats))
    protected_boost = 0.12 if any(habitat.protected and habitat.coupling >= 0.45 for habitat in ecosystem.adjacent_habitats) else 0.0
    vector_pressure = max((vector.strength for vector in ecosystem.dispersal_vectors), default=0.0)
    ecosystem_pressure = clamp(
        0.42 * habitat_pressure
        + 0.25 * vector_pressure
        + 0.22 * ecosystem.baseline_biodiversity_sensitivity
        + 0.11 * ecosystem.seasonal_amplifier
        + protected_boost
    )

    containment_gap = clamp(1.0 - ecosystem.containment_confidence)
    release_risk = clamp(0.46 * trait_pressure + 0.38 * ecosystem_pressure + 0.16 * containment_gap)
    if release_risk >= 0.75:
        band = "critical_lazaretto"
    elif release_risk >= 0.55:
        band = "constrained_lazaretto"
    elif release_risk >= 0.35:
        band = "watched_lazaretto"
    else:
        band = "permissive_lazaretto"
    return RiskProfile(
        trait_pressure=trait_pressure,
        ecosystem_pressure=ecosystem_pressure,
        containment_gap=containment_gap,
        reversibility=reversibility,
        release_risk=release_risk,
        risk_band=band,
    )


def _cadence_days(base: int, risk: float, sensitivity: float) -> int:
    return max(1, round(base / (1.0 + risk * 1.5 + sensitivity * 0.5)))


def _intensity(stage: str, risk: float) -> str:
    if risk >= 0.75:
        return f"{stage}: daily eDNA + sentinel phenotyping + third-party review"
    if risk >= 0.55:
        return f"{stage}: eDNA every cadence + weekly sentinel review"
    if risk >= 0.35:
        return f"{stage}: cadence eDNA + biweekly visual/ecology review"
    return f"{stage}: cadence eDNA + monthly ecology review"


def _gate_conditions(stage: str, ecosystem: EcosystemCoupling) -> tuple[str, ...]:
    return (
        f"{stage} detection remains within tier boundary for two review windows",
        "no protected-habitat signal above baseline variance",
        "no unexpected persistence trend across consecutive samples",
        f"stakeholder review completed every {ecosystem.stakeholder_review_interval_days} days",
    )


def _rollback_triggers(stage: str, risk: float) -> tuple[str, ...]:
    triggers = [
        "confirmed marker outside approved release boundary",
        "persistence trend increases across two consecutive sampling windows",
        "horizontal-transfer sentinel crosses alert threshold",
    ]
    if risk >= 0.55:
        triggers.append("monitoring lag exceeds the stage sampling cadence")
    if stage in {"open_pilot", "monitored_release"}:
        triggers.append("protected habitat receives any confirmed organism-specific signal")
    return tuple(triggers)


def _escalation_conditions(stage: str, risk: float) -> tuple[str, ...]:
    conditions = [
        f"advance from {stage} only after all gate conditions pass",
        "independent reviewer signs the release-observation packet",
    ]
    if risk >= 0.55:
        conditions.append("next stage starts at half-scale until first clean cadence cycle")
    return tuple(conditions)


def build_schedule(organism: OrganismProfile, ecosystem: EcosystemCoupling) -> tuple[StagePlan, ...]:
    risk = compute_risk_profile(organism, ecosystem)
    best_sensitivity = max(method.sensitivity for method in organism.monitoring_methods)
    scale_factor = clamp(organism.intended_scale_hectares / 20.0, maximum=0.35)
    protected_factor = 0.12 if any(habitat.protected for habitat in ecosystem.adjacent_habitats) else 0.0
    multiplier = 0.85 + risk.release_risk * 1.65 + scale_factor + protected_factor

    stage_defs = (
        ("bench_lazaretto", 14, 3),
        ("micro_plot", 24, 5),
        ("buffered_plot", 40, 7),
        ("open_pilot", 72, 10),
        ("monitored_release", 120, 14),
    )
    stages = []
    for name, base_days, base_cadence in stage_defs:
        duration = max(base_days, round(base_days * multiplier))
        cadence = _cadence_days(base_cadence, risk.release_risk, best_sensitivity)
        stages.append(
            StagePlan(
                tier=name,
                duration_days=duration,
                sampling_cadence_days=cadence,
                monitoring_intensity=_intensity(name, risk.release_risk),
                gate_conditions=_gate_conditions(name, ecosystem),
                rollback_triggers=_rollback_triggers(name, risk.release_risk),
                escalation_conditions=_escalation_conditions(name, risk.release_risk),
            )
        )
    return tuple(stages)


def build_report(organism: OrganismProfile, ecosystem: EcosystemCoupling) -> LazarettoReport:
    return LazarettoReport(
        organism=organism,
        ecosystem=ecosystem,
        risk=compute_risk_profile(organism, ecosystem),
        stages=build_schedule(organism, ecosystem),
        boundary=dict(BOUNDARY),
    )
