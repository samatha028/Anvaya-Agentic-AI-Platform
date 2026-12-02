
from backend.rag.document_processor import document_processor
from backend.rag.text_chunker import text_chunker
from backend.rag.embedding_generator import embedding_generator
from backend.rag.vector_store import vector_store
from backend.rag.retrieval_service import retrieval_service
from backend.rag.llm_service import llm_service


class RAGService:

    def add_document(self, file_path: str):

        text = document_processor.extract_text(file_path)

        chunks = text_chunker.split_text(text)

        if not chunks:
            return {
                "message": "No text found in document",
                "chunks_added": 0
            }

        embeddings = embedding_generator.generate_embeddings(
            chunks
        )

        vector_store.add_documents(
            chunks,
            embeddings
        )

        return {
            "message": "Document added successfully",
            "chunks_added": len(chunks)
        }

    def ask_question(self, question: str):

        relevant_chunks = retrieval_service.retrieve(
            question,
            top_k=3
        )

        if not relevant_chunks:
            return {
                "question": question,
                "answer": "No relevant document information found."
            }

        context = "\n".join(relevant_chunks)

        answer = llm_service.generate_answer(
            question,
            context
        )

        return {
            "question": question,
            "context": context,
            "answer": answer
        }


rag_service = RAGService()
