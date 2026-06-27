"""
tests/test_assistant.py — Tests unitaires pour l'AI Coding Assistant
Lance avec : pytest tests/ -v
"""

import pytest
from unittest.mock import patch, MagicMock

# On mock l'appel API pour ne pas consommer de tokens pendant les tests
MOCK_RESPONSE = "def is_prime(n): return n > 1 and all(n % i for i in range(2, int(n**0.5)+1))"


def mock_call_claude(prompt, system=""):
    """Faux appel Claude qui retourne une réponse fixe."""
    return MOCK_RESPONSE


# ─────────────────────────────────────────────
# TESTS DE GENERATE CODE
# ─────────────────────────────────────────────

@patch("assistant.call_claude", side_effect=mock_call_claude)
def test_generate_code_returns_string(mock_claude):
    from assistant import generate_code
    result = generate_code("Python", "Une fonction qui vérifie si un nombre est premier")
    assert isinstance(result, str)
    assert len(result) > 0


@patch("assistant.call_claude", side_effect=mock_call_claude)
def test_generate_code_not_empty(mock_claude):
    from assistant import generate_code
    result = generate_code("JavaScript", "Une fonction de tri")
    assert result.strip() != ""


# ─────────────────────────────────────────────
# TESTS DE EXPLAIN CODE
# ─────────────────────────────────────────────

@patch("assistant.call_claude", side_effect=mock_call_claude)
def test_explain_code_returns_string(mock_claude):
    from assistant import explain_code
    result = explain_code("for i in range(5): print(i)")
    assert isinstance(result, str)


# ─────────────────────────────────────────────
# TESTS DE DEBUG CODE
# ─────────────────────────────────────────────

@patch("assistant.call_claude", side_effect=mock_call_claude)
def test_debug_code_returns_string(mock_claude):
    from assistant import debug_code
    result = debug_code("numbers = [1,2,3]\nprint(numbers[5])")
    assert isinstance(result, str)


# ─────────────────────────────────────────────
# TESTS DE CONVERT CODE
# ─────────────────────────────────────────────

@patch("assistant.call_claude", side_effect=mock_call_claude)
def test_convert_code_returns_string(mock_claude):
    from assistant import convert_code
    result = convert_code("print('hello')", "Python", "JavaScript")
    assert isinstance(result, str)


# ─────────────────────────────────────────────
# TESTS DES PROMPTS
# ─────────────────────────────────────────────

def test_prompt_generate_contains_language():
    from prompts.templates import prompt_generate
    prompt = prompt_generate("Python", "trier une liste")
    assert "Python" in prompt
    assert "trier une liste" in prompt


def test_prompt_debug_contains_code():
    from prompts.templates import prompt_debug
    code = "print(undefined_var)"
    prompt = prompt_debug(code)
    assert code in prompt


def test_prompt_convert_contains_languages():
    from prompts.templates import prompt_convert
    prompt = prompt_convert("print('hello')", "Python", "JavaScript")
    assert "Python" in prompt
    assert "JavaScript" in prompt


def test_prompt_test_contains_code():
    from prompts.templates import prompt_test
    code = "def add(a, b): return a + b"
    prompt = prompt_test(code)
    assert code in prompt
