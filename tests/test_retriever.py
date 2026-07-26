from unittest.mock import MagicMock
from backend.retriever import retrieve_chunks


def test_retrieve_chunks_queries_with_correct_filter():
    mock_collection = MagicMock()
    mock_collection.find.return_value = []
    skills = ["Python", "React"]
    retrieve_chunks(mock_collection, skills)
    mock_collection.find.assert_called_once_with(
        {"skills": {"$in": skills}}, {"_id": 0}
    )


def test_retrieve_chunks_returns_list():
    mock_collection = MagicMock()
    mock_collection.find.return_value = [{"title": "chunk1"}, {"title": "chunk2"}]
    result = retrieve_chunks(mock_collection, ["Python"])
    assert isinstance(result, list)
    assert len(result) == 2


def test_retrieve_chunks_empty_skills_returns_empty():
    mock_collection = MagicMock()
    mock_collection.find.return_value = []
    result = retrieve_chunks(mock_collection, [])
    assert result == []


def test_retrieve_chunks_no_matches_returns_empty():
    mock_collection = MagicMock()
    mock_collection.find.return_value = []
    result = retrieve_chunks(mock_collection, ["Go", "Rust"])
    assert result == []
