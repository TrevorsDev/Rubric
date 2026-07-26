import json
from unittest.mock import MagicMock
from backend.extractor import extract_requirements


def make_mock_client(arguments: dict):
    mock_tool_call = MagicMock()
    mock_tool_call.function.arguments = json.dumps(arguments)

    mock_message = MagicMock()
    mock_message.tool_calls = [mock_tool_call]

    mock_choice = MagicMock()
    mock_choice.message = mock_message

    mock_response = MagicMock()
    mock_response.choices = [mock_choice]

    mock_client = MagicMock()
    mock_client.chat.completions.create.return_value = mock_response

    return mock_client


def test_extract_requirements_returns_expected_structure():
    expected = {
        "required_skills": ["Python", "React"],
        "years_experience": 3,
        "tech_stack": ["AWS", "MongoDB"],
    }
    client = make_mock_client(expected)
    result = extract_requirements(client, "Some job posting")
    assert result == expected


def test_extract_requirements_passes_posting_to_openai():
    client = make_mock_client({"required_skills": [], "years_experience": 0, "tech_stack": []})
    extract_requirements(client, "We are hiring a Python developer")
    call_args = client.chat.completions.create.call_args
    assert "We are hiring a Python developer" in call_args.kwargs["messages"][0]["content"]


def test_extract_requirements_empty_posting():
    expected = {"required_skills": [], "years_experience": 0, "tech_stack": []}
    client = make_mock_client(expected)
    result = extract_requirements(client, "")
    assert result["required_skills"] == []
    assert result["tech_stack"] == []
