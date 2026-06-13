from eeg_ica_assistant.report import analyze_components
from eeg_ica_assistant.simulate import make_demo_components


def test_demo_flags_artifact_candidates():
    data = make_demo_components(n_components=16, seed=11)
    result = analyze_components(data)
    flagged = [row for row in result.rows if row.recommendation == "review/reject"]
    assert len(flagged) >= 3
    assert result.rows[0].score >= result.rows[-1].score

