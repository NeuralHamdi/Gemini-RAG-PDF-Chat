import os
import shutil
# --- TES IMPORTS EXACTS ---
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
import config  # On importe le fichier config créé plus haut


def creer_base_de_donnees(nom_fichier_pdf):
    # Setup de la clé
    os.environ["GOOGLE_API_KEY"] = config.GOOGLE_API_KEY

    print(f"1. Lecture du PDF '{nom_fichier_pdf}' en cours...")

    if not os.path.exists(nom_fichier_pdf):
        print(f"ERREUR : Le fichier '{nom_fichier_pdf}' est introuvable !")
        return

    loader = PyPDFLoader(nom_fichier_pdf)
    pages = loader.load()
    print(f"   -> J'ai trouvé {len(pages)} pages dans le document.")

    # --- PARTIE 3 : DÉCOUPAGE ---
    print("2. Découpage du texte en morceaux...")
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    splits = text_splitter.split_documents(pages)
    print(f"   -> J'ai créé {len(splits)} morceaux de texte.")

    # --- PARTIE 4 : CRÉATION DE LA MÉMOIRE ---
    print("3. Vectorisation (Mode Local)...")

    # Nettoyage optionnel pour éviter les doublons si on relance
    if os.path.exists(config.CHROMA_PATH):
        shutil.rmtree(config.CHROMA_PATH)

    embedding_model = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)

    vectorstore = Chroma.from_documents(
        documents=splits,
        embedding=embedding_model,
        persist_directory=config.CHROMA_PATH
    )

    print("---------------------------------------------------------")
    print("✅ SUCCÈS ! La base de données est créée localement.")
    print("---------------------------------------------------------")