"""
assistant.py — Logique centrale de l'AI Coding Assistant
Utilise l'API Anthropic (Claude) pour toutes les fonctionnalités.
"""

import os
from dotenv import load_dotenv
import anthropic

# Charger les variables d'environnement
load_dotenv()

# Initialiser le client Anthropic
client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
MODEL = "claude-sonnet-4-6"
#MODEL = "claude-haiku-4-5-20251001" 
#moins chers -> 1$
# Import des prompts
from prompts.templates import (
    prompt_generate,
    prompt_explain,
    prompt_debug,
    prompt_optimize,
    prompt_convert,
    prompt_document,
    prompt_test,
)


def call_claude(user_prompt: str, system: str = "Tu es un assistant expert en programmation.") -> str:
    """
    Appel générique à l'API Claude.
    
    Parameters:
        user_prompt (str): Le message utilisateur.
        system (str): Le contexte système.
    
    Returns:
        str: La réponse textuelle de Claude.
    """
    response = client.messages.create(
        model=MODEL,
        max_tokens=2048,
        system=system,
        messages=[{"role": "user", "content": user_prompt}]
    )
    return response.content[0].text


# ─────────────────────────────────────────────
# FONCTIONNALITÉS PRINCIPALES
# ─────────────────────────────────────────────

def generate_code(language: str, description: str) -> str:
    """Génère du code dans le langage demandé à partir d'une description."""
    return call_claude(prompt_generate(language, description))


def explain_code(code: str) -> str:
    """Explique un bloc de code en langage simple."""
    return call_claude(prompt_explain(code))


def debug_code(code: str) -> str:
    """Détecte et explique les bugs dans le code."""
    return call_claude(prompt_debug(code))


def optimize_code(code: str) -> str:
    """Propose une version optimisée du code."""
    return call_claude(prompt_optimize(code))


def convert_code(code: str, source_lang: str, target_lang: str) -> str:
    """Convertit du code d'un langage vers un autre."""
    return call_claude(prompt_convert(code, source_lang, target_lang))


def generate_documentation(code: str) -> str:
    """Génère la documentation complète d'un code."""
    return call_claude(prompt_document(code))


def generate_tests(code: str) -> str:
    """Génère des tests unitaires pour le code fourni."""
    return call_claude(prompt_test(code))


# ─────────────────────────────────────────────
# TEST RAPIDE (exécution directe)
# ─────────────────────────────────────────────
if __name__ == "__main__":
    print("=== TEST : Génération de code ===")
    result = generate_code("Python", "Une fonction qui vérifie si un nombre est premier")
    print(result)

    print("\n=== TEST : Explication de code ===")
    code_sample = "for i in range(5): print(i)"
    print(explain_code(code_sample))
