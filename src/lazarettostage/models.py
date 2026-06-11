"""Domain models for staged engineered-organism release planning."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class TraitProfile:
    name: str
    mobility: float
    persistence: float
    horizontal_transfer: float
    ecological_novelty: float
    reversibility: float

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "mobility": self.mobility,
            "persistence": self.persistence,
            "horizontal_transfer": self.horizontal_transfer,
            "ecological_novelty": self.ecological_novelty,
            "reversibility": self.reversibility,
        }


@dataclass(frozen=True)
class MonitoringMethod:
    name: str
    sensitivity: float
    lag_days: int

    def to_dict(self) -> dict[str, Any]:
        return {
            "name": self.name,
            "sensitivity": self.sensitivity,
            "lag_days": self.lag_days,
        }


@dataclass(frozen=True)
class OrganismProfile:
    organism_id: str
    release_site: str
    intended_scale_hectares: float
    containment_controls: tuple[str, ...]
    traits: tuple[TraitProfile, ...]
    monitoring_methods: tuple[MonitoringMethod, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "organism_id": self.organism_id,
            "release_site": self.release_site,
            "intended_scale_hectares": self.intended_scale_hectares,
            "containment_controls": list(self.containment_controls),
            "traits": [trait.to_dict() for trait in self.traits],
            "monitoring_methods": [method.to_dict() for method in self.monitoring_methods],
        }


@dataclass(frozen=True)
class HabitatCoupling:
    name: str
    coupling: float
    protected: bool = False

    def to_dict(self) -> dict[str, Any]:
        return {"name": self.name, "coupling": self.coupling, "protected": self.protected}


@dataclass(frozen=True)
class DispersalVector:
    name: str
    strength: float

    def to_dict(self) -> dict[str, Any]:
        return {"name": self.name, "strength": self.strength}


@dataclass(frozen=True)
class EcosystemCoupling:
    site_id: str
    baseline_biodiversity_sensitivity: float
    seasonal_amplifier: float
    containment_confidence: float
    stakeholder_review_interval_days: int
    adjacent_habitats: tuple[HabitatCoupling, ...]
    dispersal_vectors: tuple[DispersalVector, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "site_id": self.site_id,
            "baseline_biodiversity_sensitivity": self.baseline_biodiversity_sensitivity,
            "seasonal_amplifier": self.seasonal_amplifier,
            "containment_confidence": self.containment_confidence,
            "stakeholder_review_interval_days": self.stakeholder_review_interval_days,
            "adjacent_habitats": [habitat.to_dict() for habitat in self.adjacent_habitats],
            "dispersal_vectors": [vector.to_dict() for vector in self.dispersal_vectors],
        }


@dataclass(frozen=True)
class RiskProfile:
    trait_pressure: float
    ecosystem_pressure: float
    containment_gap: float
    reversibility: float
    release_risk: float
    risk_band: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "trait_pressure": round(self.trait_pressure, 4),
            "ecosystem_pressure": round(self.ecosystem_pressure, 4),
            "containment_gap": round(self.containment_gap, 4),
            "reversibility": round(self.reversibility, 4),
            "release_risk": round(self.release_risk, 4),
            "risk_band": self.risk_band,
        }


@dataclass(frozen=True)
class StagePlan:
    tier: str
    duration_days: int
    sampling_cadence_days: int
    monitoring_intensity: str
    gate_conditions: tuple[str, ...]
    rollback_triggers: tuple[str, ...]
    escalation_conditions: tuple[str, ...]

    def to_dict(self) -> dict[str, Any]:
        return {
            "tier": self.tier,
            "duration_days": self.duration_days,
            "sampling_cadence_days": self.sampling_cadence_days,
            "monitoring_intensity": self.monitoring_intensity,
            "gate_conditions": list(self.gate_conditions),
            "rollback_triggers": list(self.rollback_triggers),
            "escalation_conditions": list(self.escalation_conditions),
        }


@dataclass(frozen=True)
class LazarettoReport:
    organism: OrganismProfile
    ecosystem: EcosystemCoupling
    risk: RiskProfile
    stages: tuple[StagePlan, ...]
    boundary: dict[str, Any]

    def summary_dict(self) -> dict[str, Any]:
        return {
            "organism_id": self.organism.organism_id,
            "site_id": self.ecosystem.site_id,
            "release_risk": round(self.risk.release_risk, 4),
            "risk_band": self.risk.risk_band,
            "stage_count": len(self.stages),
            "total_duration_days": sum(stage.duration_days for stage in self.stages),
            "first_tier": self.stages[0].tier if self.stages else None,
            "final_tier": self.stages[-1].tier if self.stages else None,
            "cross_model_certified": self.boundary["cross_model_certified"],
        }

    def to_dict(self) -> dict[str, Any]:
        return {
            "summary": self.summary_dict(),
            "organism": self.organism.to_dict(),
            "ecosystem": self.ecosystem.to_dict(),
            "risk_profile": self.risk.to_dict(),
            "stages": [stage.to_dict() for stage in self.stages],
            "boundary": self.boundary,
        }
