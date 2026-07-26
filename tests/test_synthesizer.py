import json
from unittest.mock import MagicMock
from backend.synthesizer import synthesize_fit


def make_mock_client(fit_report: dict):
    mock_tool_call = MagicMock()
    mock_tool_call.function.arguments = json.dumps(fit_report)

    mock_message = MagicMock()
    mock_message.tool_calls = [mock_tool_call]

    mock_choice = MagicMock()
    mock_choice.message = mock_message

    mock_response = MagicMock()
    mock_response.choices = [mock_choice]

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = mock_response

    return mock_client


def test_synthesize_fit_returns_expected_structure():
    expected = {
        "fit_level": "partial",
        "fit_summary": "The candidate is a partial fit.",
        "strengths": ["Python experience"],
        "gaps": ["No Go experience"],
        "talking_points": ["Highlight Python skills"],
    }
    client = make_mock_client(expected)
    requirements = {"required_skills": ["Go"], "tech_stack": ["AWS"], "years_experience": 3}
    chunks = [{"title": "Technical Skills", "content": "Python, React"}]
    result = synthesize_fit(client, requirements, chunks)
    assert result == expected


def test_synthesize_fit_fit_level_values():
    for level in ["strong", "partial", "poor"]:
        report = {
            "fit_level": level,
            "fit_summary": "Summary.",
            "strengths": [],
            "gaps": [],
            "talking_points": [],
        }
        client = make_mock_client(report)
        result = synthesize_fit(client, {"required_skills": [], "tech_stack": [], "years_experience": 0}, [])
        assert result["fit_level"] == level


def test_synthesize_fit_empty_chunks():
    expected = {
        "fit_level": "poor",
        "fit_summary": "No resume data matched.",
        "strengths": [],
        "gaps": ["No relevant experience found"],
        "talking_points": [],
    }
    client = make_mock_client(expected)
    requirements = {"required_skills": ["Go"], "tech_stack": [], "years_experience": 2}
    result = synthesize_fit(client, requirements, [])
    assert result["fit_level"] == "poor"
    assert result["strengths"] == []
