from lazarettostage.adapters import parse_ecosystem, parse_organism, sample_case
from lazarettostage.planner import build_report, compute_risk_profile


def _sample_models():
    organism_data, ecosystem_data = sample_case()
    return parse_organism(organism_data), parse_ecosystem(ecosystem_data)


def test_risk_profile_has_bounds_and_band():
    organism, ecosystem = _sample_models()
    risk = compute_risk_profile(organism, ecosystem)

    assert 0.0 <= risk.release_risk <= 1.0
    assert risk.risk_band in {
        "critical_lazaretto",
        "constrained_lazaretto",
        "watched_lazaretto",
        "permissive_lazaretto",
    }


def test_protected_habitat_increases_risk():
    organism_data, ecosystem_data = sample_case()
    protected = parse_ecosystem(ecosystem_data)

    unprotected_data = dict(ecosystem_data)
    unprotected_data["adjacent_habitats"] = [
        dict(item, protected=False) for item in ecosystem_data["adjacent_habitats"]
    ]
    unprotected = parse_ecosystem(unprotected_data)
    organism = parse_organism(organism_data)

    assert compute_risk_profile(organism, protected).release_risk > compute_risk_profile(organism, unprotected).release_risk


def test_schedule_is_ordered_and_has_rollback_triggers():
    organism, ecosystem = _sample_models()
    report = build_report(organism, ecosystem)

    assert [stage.tier for stage in report.stages] == [
        "bench_lazaretto",
        "micro_plot",
        "buffered_plot",
        "open_pilot",
        "monitored_release",
    ]
    assert all(stage.duration_days > 0 for stage in report.stages)
    assert any("protected habitat" in trigger for stage in report.stages for trigger in stage.rollback_triggers)


def test_higher_risk_case_gets_longer_total_duration():
    organism_data, ecosystem_data = sample_case()
    low = dict(ecosystem_data)
    low.update(
        {
            "baseline_biodiversity_sensitivity": 0.2,
            "seasonal_amplifier": 0.05,
            "containment_confidence": 0.95,
            "adjacent_habitats": [{"name": "dry buffer", "coupling": 0.1, "protected": False}],
            "dispersal_vectors": [{"name": "manual transfer", "strength": 0.05}],
        }
    )
    organism = parse_organism(organism_data)
    low_report = build_report(organism, parse_ecosystem(low))
    high_report = build_report(organism, parse_ecosystem(ecosystem_data))

    assert high_report.summary_dict()["total_duration_days"] > low_report.summary_dict()["total_duration_days"]


def test_report_boundary_marks_sa_not_certified():
    organism, ecosystem = _sample_models()
    report = build_report(organism, ecosystem)

    assert report.boundary["source_round"] == "SA-EVX-20260611-001"
    assert report.boundary["cross_model_certified"] is False
    assert report.summary_dict()["cross_model_certified"] is False
