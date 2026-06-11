"""Report rendering."""

from __future__ import annotations

from .models import LazarettoReport


def render_markdown(report: LazarettoReport) -> str:
    summary = report.summary_dict()
    lines = [
        "# LazarettoStage Report",
        "",
        "## Summary",
        "",
        f"- Organism: `{summary['organism_id']}`",
        f"- Site: `{summary['site_id']}`",
        f"- Risk band: `{summary['risk_band']}`",
        f"- Release risk: `{summary['release_risk']}`",
        f"- Stage count: `{summary['stage_count']}`",
        f"- Total duration days: `{summary['total_duration_days']}`",
        f"- Cross-model certified: `{str(summary['cross_model_certified']).lower()}`",
        "",
        "## Boundary",
        "",
        f"- Source round: `{report.boundary['source_round']}`",
        f"- Source candidate: `{report.boundary['source_candidate']}`",
        f"- Production promotion required: `{str(report.boundary['production_promotion_required']).lower()}`",
        "",
        "## Risk Profile",
        "",
    ]
    for key, value in report.risk.to_dict().items():
        lines.append(f"- {key}: `{value}`")
    lines.extend(["", "## Stage Plan", ""])
    for stage in report.stages:
        lines.extend(
            [
                f"### {stage.tier}",
                "",
                f"- Duration days: `{stage.duration_days}`",
                f"- Sampling cadence days: `{stage.sampling_cadence_days}`",
                f"- Monitoring intensity: {stage.monitoring_intensity}",
                "- Gate conditions:",
            ]
        )
        lines.extend(f"  - {condition}" for condition in stage.gate_conditions)
        lines.append("- Rollback triggers:")
        lines.extend(f"  - {trigger}" for trigger in stage.rollback_triggers)
        lines.append("- Escalation conditions:")
        lines.extend(f"  - {condition}" for condition in stage.escalation_conditions)
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"
