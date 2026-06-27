# 🤖 AI Coding Assistant

Assistant de programmation propulsé par **Claude (Anthropic)** — génère, explique, débogue, optimise et convertit du code.

---

## 📂 Structure du projet

```
ai-coding-assistant/
├── app.py              # Interface Streamlit
├── api.py              # Serveur FastAPI (REST API)
├── assistant.py        # Logique centrale (appels Claude)
├── prompts/
│   └── templates.py    # Tous les prompts engineering
├── tests/
│   └── test_assistant.py  # Tests unitaires (pytest)
├── requirements.txt
├── .env.example
└── README.md
```

---

## 🚀 Installation

```bash
# 1. Cloner ou créer le dossier
cd ai-coding-assistant

# 2. Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Linux/Mac
# venv\Scripts\activate   # Windows

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Configurer la clé API
cp .env.example .env
# Édite .env et mets ta clé ANTHROPIC_API_KEY
```

---

## ▶️ Lancer l'application

### Interface Streamlit
```bash
streamlit run app.py
```

### API FastAPI
```bash
uvicorn api:app --reload
# Swagger disponible sur http://localhost:8000/docs
```

---

## ⚙️ Fonctionnalités

| Fonctionnalité | Description |
|---|---|
| 💻 Générer du code | Génère du code depuis une description |
| 🔍 Expliquer du code | Explique le fonctionnement d'un code |
| 🐛 Détecter les bugs | Analyse et corrige les bugs |
| ⚡ Optimiser du code | Améliore performance et lisibilité |
| 🔄 Convertir du code | Traduit entre langages de programmation |
| 📝 Documentation | Génère docstrings et documentation |
| ✅ Tests unitaires | Génère des tests pytest/Jest/etc. |

---

## 🧪 Lancer les tests

```bash
pytest tests/ -v
```

---

## 🔌 Endpoints API

| Méthode | Endpoint | Description |
|---|---|---|
| POST | `/generate` | Génère du code |
| POST | `/explain` | Explique du code |
| POST | `/debug` | Détecte les bugs |
| POST | `/optimize` | Optimise le code |
| POST | `/convert` | Convertit le code |
| POST | `/document` | Génère la doc |
| POST | `/test` | Génère les tests |

---

## 💼 Résumé pour CV

**AI Coding Assistant** — Python, Claude API (Anthropic), FastAPI, Streamlit  
Développé un assistant de programmation IA avec génération de code, débogage, conversion entre langages, documentation automatique et génération de tests unitaires via prompt engineering et intégration API.

---

*Projet académique — EMIA Université, Dakar*
