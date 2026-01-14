# 🤖 Gemini RAG PDF Chat

Un assistant intelligent capable de lire des fichiers PDF et de répondre à des questions précises sur leur contenu en utilisant l'Intelligence Artificielle.

Ce projet met en œuvre une architecture **RAG (Retrieval-Augmented Generation)** pour contourner la limite de contexte des LLM et réduire les hallucinations.

## 🚀 Fonctionnalités

* **Ingestion de PDF** : Découpage intelligent (Chunking) et indexation de documents longs.
* **Base de données Vectorielle** : Utilisation de ChromaDB (local) pour stocker les connaissances.
* **Recherche Sémantique** : Utilisation de `sentence-transformers` et MMR (Maximum Marginal Relevance) pour trouver les passages les plus pertinents.
* **IA Générative** : Réponses générées par **Google Gemini 2.5 Flash**.
* **Citation des sources** : L'IA indique (via les logs) les pages utilisées pour répondre.

## 🛠️ Stack Technique

* **Langage** : Python 3.12+
* **Orchestration** : LangChain
* **LLM** : Google Gemini (via API)
* **Embeddings** : HuggingFace (`all-MiniLM-L6-v2`)
* **Vector Store** : ChromaDB
* **Gestionnaire de paquets** : uv 

## 📂 Structure du Projet

```text
├── data/              # Placez vos fichiers PDF ici
├── chroma_db/         # Base de données vectorielle (générée automatiquement)
├── chat.py            # Logique du Chatbot et du RAG
├── config.py          # Configuration centrale
├── ingest.py          # Script d'indexation des PDF
├── main.py            # Point d'entrée principal (Menu)
└── .env               # Clés API (Non inclus dans le repo)

⚙️ Installation
Cloner le projet

Bash

git clone [https://github.com/TON_NOM_UTILISATEUR/Gemini-RAG-PDF-Chat.git](https://github.com/TON_NOM_UTILISATEUR/Gemini-RAG-PDF-Chat.git)
cd Gemini-RAG-PDF-Chat
Configurer l'environnement Creez un fichier .env à la racine et ajoutez votre clé API Google :

Extrait de code

GOOGLE_API_KEY=votre_cle_api_ici
Installer les dépendances

Bash

pip install -r requirements.txt
# OU si vous utilisez uv
uv sync
▶️ Utilisation
Lancez simplement le script principal :

Bash

python main.py
Choisissez l'option 1 pour charger un PDF (mettez-le dans le dossier data/ avant).

Choisissez l'option 2 pour poser vos questions à l'IA.
