"""
app.py — Interface Streamlit de l'AI Coding Assistant
Lance avec : streamlit run app.py
"""

import streamlit as st
from assistant import (
    generate_code,
    explain_code,
    debug_code,
    optimize_code,
    convert_code,
    generate_documentation,
    generate_tests,
)

# ─────────────────────────────────────────────
# CONFIG DE LA PAGE
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AI Coding Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Coding Assistant")
st.markdown("*Propulsé par Claude (Anthropic) · Génère, explique, débogue et convertit du code*")
st.divider()

# ─────────────────────────────────────────────
# SIDEBAR — Choix de la fonctionnalité
# ─────────────────────────────────────────────
with st.sidebar:
    st.header("⚙️ Fonctionnalités")
    
    feature = st.radio(
        "Choisir une action :",
        [
            "💻 Générer du code",
            "🔍 Expliquer du code",
            "🐛 Détecter les bugs",
            "⚡ Optimiser du code",
            "🔄 Convertir du code",
            "📝 Générer la documentation",
            "✅ Générer des tests",
        ]
    )
    st.divider()
    st.info("💡 Conseil : sois précis dans ta description pour obtenir de meilleurs résultats.")

# ─────────────────────────────────────────────
# FONCTIONNALITÉ 1 : Générer du code
# ─────────────────────────────────────────────
if feature == "💻 Générer du code":
    st.subheader("💻 Générer du code")
    col1, col2 = st.columns([1, 2])
    with col1:
        language = st.selectbox(
            "Langage",
            ["Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "Go", "Rust", "SQL", "Bash"]
        )
    with col2:
        description = st.text_area("Décris ce que tu veux générer", height=100,
                                   placeholder="Ex: Une fonction qui trie une liste par ordre alphabétique")
    if st.button("🚀 Générer", type="primary"):
        if description.strip():
            with st.spinner("Génération en cours..."):
                result = generate_code(language, description)
            st.success("Code généré !")
            st.code(result, language=language.lower())
        else:
            st.warning("Saisis une description d'abord.")

# ─────────────────────────────────────────────
# FONCTIONNALITÉ 2 : Expliquer du code
# ─────────────────────────────────────────────
elif feature == "🔍 Expliquer du code":
    st.subheader("🔍 Expliquer du code")
    code = st.text_area("Colle ton code ici", height=200, placeholder="for i in range(5): print(i)")
    if st.button("🔍 Expliquer", type="primary"):
        if code.strip():
            with st.spinner("Analyse en cours..."):
                result = explain_code(code)
            st.info(result)
        else:
            st.warning("Colle du code d'abord.")

# ─────────────────────────────────────────────
# FONCTIONNALITÉ 3 : Détecter les bugs
# ─────────────────────────────────────────────
elif feature == "🐛 Détecter les bugs":
    st.subheader("🐛 Détecter les bugs")
    code = st.text_area("Colle ton code à déboguer", height=200,
                         placeholder="numbers = [1,2,3]\nprint(numbers[5])")
    if st.button("🐛 Analyser", type="primary"):
        if code.strip():
            with st.spinner("Débogage en cours..."):
                result = debug_code(code)
            st.markdown(result)
        else:
            st.warning("Colle du code d'abord.")

# ─────────────────────────────────────────────
# FONCTIONNALITÉ 4 : Optimiser du code
# ─────────────────────────────────────────────
elif feature == "⚡ Optimiser du code":
    st.subheader("⚡ Optimiser du code")
    code = st.text_area("Colle ton code à optimiser", height=200)
    if st.button("⚡ Optimiser", type="primary"):
        if code.strip():
            with st.spinner("Optimisation en cours..."):
                result = optimize_code(code)
            st.markdown(result)
        else:
            st.warning("Colle du code d'abord.")

# ─────────────────────────────────────────────
# FONCTIONNALITÉ 5 : Convertir du code
# ─────────────────────────────────────────────
elif feature == "🔄 Convertir du code":
    st.subheader("🔄 Convertir du code")
    LANGS = ["Python", "JavaScript", "TypeScript", "Java", "C++", "C#", "Go", "Rust", "SQL", "Bash"]
    col1, col2 = st.columns(2)
    with col1:
        source_lang = st.selectbox("Langage source", LANGS, index=0)
    with col2:
        target_lang = st.selectbox("Langage cible", LANGS, index=1)
    code = st.text_area("Colle le code à convertir", height=200)
    if st.button("🔄 Convertir", type="primary"):
        if code.strip():
            with st.spinner("Conversion en cours..."):
                result = convert_code(code, source_lang, target_lang)
            st.success("Conversion terminée !")
            st.code(result, language=target_lang.lower())
        else:
            st.warning("Colle du code d'abord.")

# ─────────────────────────────────────────────
# FONCTIONNALITÉ 6 : Générer documentation
# ─────────────────────────────────────────────
elif feature == "📝 Générer la documentation":
    st.subheader("📝 Générer la documentation")
    code = st.text_area("Colle le code à documenter", height=200)
    if st.button("📝 Documenter", type="primary"):
        if code.strip():
            with st.spinner("Génération de la documentation..."):
                result = generate_documentation(code)
            st.code(result)
        else:
            st.warning("Colle du code d'abord.")

# ─────────────────────────────────────────────
# FONCTIONNALITÉ 7 : Générer des tests
# ─────────────────────────────────────────────
elif feature == "✅ Générer des tests":
    st.subheader("✅ Générer des tests unitaires")
    code = st.text_area("Colle le code à tester", height=200)
    if st.button("✅ Générer les tests", type="primary"):
        if code.strip():
            with st.spinner("Génération des tests..."):
                result = generate_tests(code)
            st.success("Tests générés !")
            st.code(result, language="python")
        else:
            st.warning("Colle du code d'abord.")

# ─────────────────────────────────────────────
# FOOTER
# ─────────────────────────────────────────────
st.divider()
st.caption("🤖 AI Coding Assistant · Propulsé par Claude (Anthropic) · Projet académique EMIA")
