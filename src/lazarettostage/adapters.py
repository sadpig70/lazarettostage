"""JSON adapters and sample data."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from .models import (
    DispersalVector,
    EcosystemCoupling,
    HabitatCoupling,
    MonitoringMethod,
    OrganismProfile,
    TraitProfile,
)
from .validate import require_int, require_list, require_mapping, require_number, require_text


def read_json(path: str | Path) -> dict[str, Any]:
    with Path(path).open("r", encoding="utf-8") as handle:
        return require_mapping(json.load(handle), str(path))


def write_json(path: str | Path, data: Any) -> None:
    target = Path(path)
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("w", encoding="utf-8", newline="\n") as handle:
        json.dump(data, handle, indent=2, sort_keys=True)
        handle.write("\n")


def parse_organism(data: dict[str, Any]) -> OrganismProfile:
    require_mapping(data, "organism_traits")
    traits = []
    for item in require_list(data, "traits"):
        trait_data = require_mapping(item, "trait")
        traits.append(
            TraitProfile(
                name=require_text(trait_data, "name"),
                mobility=require_number(trait_data, "mobility", maximum=1.0),
                persistence=require_number(trait_data, "persistence", maximum=1.0),
                horizontal_transfer=require_number(trait_data, "horizontal_transfer", maximum=1.0),
                ecological_novelty=require_number(trait_data, "ecological_novelty", maximum=1.0),
                reversibility=require_number(trait_data, "reversibility", maximum=1.0),
            )
        )
    if not traits:
        raise ValueError("traits must contain at least one trait")

    methods = []
    for item in require_list(data, "monitoring_methods"):
        method_data = require_mapping(item, "monitoring_method")
        methods.append(
            MonitoringMethod(
                name=require_text(method_data, "name"),
                sensitivity=require_number(method_data, "sensitivity", maximum=1.0),
                lag_days=require_int(method_data, "lag_days", minimum=0),
            )
        )
    if not methods:
        raise ValueError("monitoring_methods must contain at least one method")

    controls_raw = require_list(data, "containment_controls")
    controls = tuple(str(control).strip() for control in controls_raw if str(control).strip())
    if not controls:
        raise ValueError("containment_controls must contain at least one non-empty item")

    return OrganismProfile(
        organism_id=require_text(data, "organism_id"),
        release_site=require_text(data, "release_site"),
        intended_scale_hectares=require_number(data, "intended_scale_hectares", minimum=0.01),
        containment_controls=controls,
        traits=tuple(traits),
        monitoring_methods=tuple(methods),
    )


def parse_ecosystem(data: dict[str, Any]) -> EcosystemCoupling:
    require_mapping(data, "ecosystem_coupling")
    habitats = []
    for item in require_list(data, "adjacent_habitats"):
        habitat_data = require_mapping(item, "habitat")
        habitats.append(
            HabitatCoupling(
                name=require_text(habitat_data, "name"),
                coupling=require_number(habitat_data, "coupling", maximum=1.0),
                protected=bool(habitat_data.get("protected", False)),
            )
        )
    if not habitats:
        raise ValueError("adjacent_habitats must contain at least one habitat")

    vectors = []
    for item in require_list(data, "dispersal_vectors"):
        vector_data = require_mapping(item, "dispersal_vector")
        vectors.append(
            DispersalVector(
                name=require_text(vector_data, "name"),
                strength=require_number(vector_data, "strength", maximum=1.0),
            )
        )
    if not vectors:
        raise ValueError("dispersal_vectors must contain at least one vector")

    return EcosystemCoupling(
        site_id=require_text(data, "site_id"),
        baseline_biodiversity_sensitivity=require_number(data, "baseline_biodiversity_sensitivity", maximum=1.0),
        seasonal_amplifier=require_number(data, "seasonal_amplifier", maximum=1.0),
        containment_confidence=require_number(data, "containment_confidence", maximum=1.0),
        stakeholder_review_interval_days=require_int(data, "stakeholder_review_interval_days", minimum=1),
        adjacent_habitats=tuple(habitats),
        dispersal_vectors=tuple(vectors),
    )


def load_case(traits_path: str | Path, coupling_path: str | Path) -> tuple[OrganismProfile, EcosystemCoupling]:
    return parse_organism(read_json(traits_path)), parse_ecosystem(read_json(coupling_path))


def sample_case() -> tuple[dict[str, Any], dict[str, Any]]:
    organism = {
        "organism_id": "LS-NFIX-14",
        "release_site": "riparian test plot north",
        "intended_scale_hectares": 4.5,
        "containment_controls": ["auxotrophy", "temperature_limited_promoter", "seed_lot_serialization"],
        "traits": [
            {
                "name": "nitrogen fixation boost",
                "mobility": 0.32,
                "persistence": 0.62,
                "horizontal_transfer": 0.18,
                "ecological_novelty": 0.58,
                "reversibility": 0.42,
            },
            {
                "name": "drought stress tolerance",
                "mobility": 0.24,
                "persistence": 0.54,
                "horizontal_transfer": 0.12,
                "ecological_novelty": 0.44,
                "reversibility": 0.52,
            },
        ],
        "monitoring_methods": [
            {"name": "edna qPCR", "sensitivity": 0.86, "lag_days": 2},
            {"name": "sentinel plot phenotyping", "sensitivity": 0.72, "lag_days": 5},
            {"name": "soil microbiome panel", "sensitivity": 0.78, "lag_days": 7},
        ],
    }
    ecosystem = {
        "site_id": "wetland-buffer-7",
        "baseline_biodiversity_sensitivity": 0.68,
        "seasonal_amplifier": 0.24,
        "containment_confidence": 0.63,
        "stakeholder_review_interval_days": 14,
        "adjacent_habitats": [
            {"name": "drainage stream", "coupling": 0.76, "protected": True},
            {"name": "pollinator hedge", "coupling": 0.52, "protected": False},
            {"name": "neighbor seed plot", "coupling": 0.44, "protected": False},
        ],
        "dispersal_vectors": [
            {"name": "seasonal runoff", "strength": 0.68},
            {"name": "pollinator drift", "strength": 0.43},
            {"name": "equipment carryover", "strength": 0.31},
        ],
    }
    return organism, ecosystem
