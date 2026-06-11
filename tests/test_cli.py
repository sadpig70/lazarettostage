import json

from lazarettostage.cli import main


def test_cli_sample_and_run_json(tmp_path):
    organism = tmp_path / "organism_traits.json"
    coupling = tmp_path / "ecosystem_coupling.json"
    report = tmp_path / "report.json"

    assert main(["sample", "-o", str(organism), "-c", str(coupling)]) == 0
    assert organism.exists()
    assert coupling.exists()

    assert main(["run", "-t", str(organism), "-c", str(coupling), "--full", "-o", str(report)]) == 0
    data = json.loads(report.read_text(encoding="utf-8"))

    assert data["summary"]["organism_id"] == "LS-NFIX-14"
    assert data["summary"]["stage_count"] == 5
    assert data["boundary"]["cross_model_certified"] is False


def test_cli_markdown_is_deterministic(tmp_path):
    organism = tmp_path / "organism_traits.json"
    coupling = tmp_path / "ecosystem_coupling.json"
    one = tmp_path / "one.md"
    two = tmp_path / "two.md"

    main(["sample", "-o", str(organism), "-c", str(coupling)])
    main(["run", "-t", str(organism), "-c", str(coupling), "--markdown", "-o", str(one)])
    main(["run", "-t", str(organism), "-c", str(coupling), "--markdown", "-o", str(two)])

    assert one.read_text(encoding="utf-8") == two.read_text(encoding="utf-8")
    assert "Cross-model certified: `false`" in one.read_text(encoding="utf-8")
