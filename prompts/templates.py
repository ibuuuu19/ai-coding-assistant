"""
Prompt templates pour l'AI Coding Assistant.
Chaque fonction retourne un prompt optimisé pour une tâche précise.
"""

def prompt_generate(language: str, description: str) -> str:
    return f"""Tu es un expert développeur. Génère du code {language} propre, bien commenté et prêt à l'emploi.

Demande : {description}

Règles :
- Code uniquement, sans explication supplémentaire hors du code
- Ajoute des commentaires clairs dans le code
- Respecte les bonnes pratiques du langage {language}
- Retourne UNIQUEMENT le code, sans balises markdown
"""

def prompt_explain(code: str) -> str:
    return f"""Tu es un tuteur en programmation. Explique ce code de manière claire et pédagogique.

Code :
{code}

Instructions :
- Explique ce que fait le code globalement (1-2 phrases)
- Détaille chaque partie importante
- Utilise un langage simple, accessible à un débutant
- Mentionne les concepts clés utilisés
"""

def prompt_debug(code: str) -> str:
    return f"""Tu es un expert en débogage. Analyse ce code et détecte tous les bugs.

Code à analyser :
{code}

Format de réponse attendu :
1. ✅ ou ❌ Verdict global
2. 🐛 Liste des bugs trouvés (avec la ligne concernée si possible)
3. 💡 Explication de chaque bug
4. ✅ Code corrigé

Sois précis et pédagogique.
"""

def prompt_optimize(code: str) -> str:
    return f"""Tu es un expert en optimisation de code. Analyse et améliore ce code.

Code original :
{code}

Instructions :
- Identifie les problèmes de performance, lisibilité ou structure
- Propose une version optimisée avec les améliorations appliquées
- Explique chaque amélioration apportée
- Respecte la logique originale du code
"""

def prompt_convert(code: str, source_lang: str, target_lang: str) -> str:
    return f"""Tu es un expert multi-langages. Convertis ce code de {source_lang} vers {target_lang}.

Code source ({source_lang}) :
{code}

Instructions :
- Préserve exactement la logique du code original
- Adapte la syntaxe et les idiomes propres à {target_lang}
- Utilise les conventions et bonnes pratiques de {target_lang}
- Retourne UNIQUEMENT le code converti, sans explication
"""

def prompt_document(code: str) -> str:
    return f"""Tu es un expert en documentation technique. Génère une documentation complète pour ce code.

Code :
{code}

Format attendu :
- Description générale du module/fonction
- Paramètres (nom, type, description)
- Valeur de retour
- Exceptions possibles
- Exemple d'utilisation
- Notes importantes si nécessaire

Utilise le format docstring approprié au langage détecté.
"""

def prompt_test(code: str) -> str:
    return f"""Tu es un expert en tests unitaires. Génère des tests complets pour ce code.

Code à tester :
{code}

Instructions :
- Détecte le langage et utilise le framework de test approprié (pytest, Jest, JUnit, etc.)
- Couvre les cas normaux (happy path)
- Couvre les cas limites (edge cases)
- Couvre les cas d'erreur
- Nomme les tests de façon descriptive
- Retourne UNIQUEMENT le code de test
"""
