from datetime import UTC, datetime, timedelta
from audit.recommendation_engine import assess, cache_is_valid, canonical_video_id, classify_question, search_queries, timestamp_url


def test_irrelevant_and_superficial_metadata_rejected():
    q = {"question_text": "Explain Dijkstra algorithm step by step", "marks": 8}
    assert not assess(q, {"title": "Dijkstra algorithm", "description_excerpt": ""}).publishable
    assert not assess(q, {"availability": "unavailable"}).publishable
    assert assess(q, {"transcript": "This video discusses cooking recipes and food preparation."}).quality == "REJECTED"


def test_wrong_algorithm_detection_and_type_queries():
    q = {"question_text": "Explain Dijkstra algorithm", "marks": 8}
    a = assess(q, {"transcript": "Dijkstra algorithm is a method. First sort the data. Then compute results. Example: use a graph."})
    assert a.quality == "REJECTED"
    numeric = {"question_text": "Calculate the beam stress", "question_type": "numerical", "marks": 8}
    assert classify_question(numeric) == "numerical"
    assert any("worked example" in q for q in search_queries(numeric, "CET301", "Module 2"))


def test_diagram_timestamp_id_and_cache():
    q = {"question_text": "Draw architecture diagram", "has_figure": True}
    assert classify_question(q) == "diagram"
    assert canonical_video_id("https://youtu.be/abcdefghijk?t=20") == "abcdefghijk"
    assert timestamp_url("abcdefghijk", 90).endswith("&t=90s")
    assert cache_is_valid({"last_checked": datetime.now(UTC).isoformat()})
    assert not cache_is_valid({"last_checked": (datetime.now(UTC)-timedelta(days=31)).isoformat()})


def test_verified_candidate_ranking():
    q = {"question_text": "Explain transmission line attenuation and derive attenuation constant", "topic": "transmission line attenuation", "marks": 10}
    weak = assess(q, {"transcript": "Attenuation is loss in a transmission line."})
    rich = assess(q, {"transcript": "Transmission line attenuation is signal loss in a transmission line. First derive the attenuation constant from resistance and conductance. Then substitute line parameters. For example calculate the result for a given cable. Therefore explain the physical meaning and final units. KTU exam answer requires formula, derivation, assumptions, units, and an illustrative example with calculations."})
    assert rich.score > weak.score
    assert rich.publishable


def test_search_query_strips_marks_header_leak():
    q = {"question_text": "Marks List any six uses of computer networks.", "question_type": "theory", "marks": 3}
    queries = search_queries(q, "CST303", "Computer Networks")
    assert all(not query.lower().startswith("marks") for query in queries)
    assert queries[0].startswith("uses of computer networks")
