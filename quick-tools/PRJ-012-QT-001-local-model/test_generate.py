from generate import generate


def test_local_model_returns_tokens_and_text():
    got = generate("status da contestacao")
    assert got["prompt_tokens"] > 0
    assert got["text"].startswith("status da contestacao")
    assert "aleatorio" in got["quality"]
