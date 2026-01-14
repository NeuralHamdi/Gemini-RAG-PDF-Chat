import os
# --- TES IMPORTS EXACTS ---
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_classic.chains.retrieval import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
import config


def lancer_chat():
    os.environ["GOOGLE_API_KEY"] = config.GOOGLE_API_KEY

    print("🚀 Démarrage de l'assistant...")

    try:
        # 1. Embeddings (Même modèle que l'ingestion)
        embeddings = HuggingFaceEmbeddings(model_name=config.EMBEDDING_MODEL)

        # 2. VectorStore
        db = Chroma(persist_directory=config.CHROMA_PATH, embedding_function=embeddings)

        # 3. LLM (Ton modèle exact)
        llm = ChatGoogleGenerativeAI(
            model=config.MODEL_NAME,
            temperature=0
        )

        # 4. Prompt template (AMÉLIORÉ POUR LA PRÉCISION)
        # J'ai ajouté des instructions pour qu'il soit plus précis
        prompt = ChatPromptTemplate.from_template("""
        Tu es un assistant expert. Réponds à la question en utilisant STRICTEMENT le contexte fourni ci-dessous.
        Si la réponse n'est pas dans le contexte, dis "Je ne sais pas".

        Contexte: {context}

        Question: {input}

        Réponse:
        """)

        # 5. Chaîne RAG
        document_chain = create_stuff_documents_chain(llm, prompt)

        # J'ai augmenté k=7 pour donner un peu plus de contexte et améliorer la précision
        retriever = db.as_retriever(search_kwargs={"k": 7})

        qa_chain = create_retrieval_chain(retriever, document_chain)

        print("-" * 50)
        print("🤖 Assistant prêt (Tape 'quit' pour sortir)")
        print("-" * 50)

        while True:
            query = input("\nVotre question : ")
            if query.lower() in ["exit", "quit", "q"]:
                break

            response = qa_chain.invoke({"input": query})
            print(f"\nIA : {response['answer']}")

    except Exception as e:
        print(f"\n❌ Erreur : {e}")