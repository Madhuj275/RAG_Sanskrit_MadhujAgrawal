import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from document_loader import SanskritDocumentLoader
from preprocess import preprocess_documents
from embeddings import load_embeddings
from vector_store import create_vector_store
from generator import load_llm


class SanskritRAGSystem:
    def __init__(self):
        self.vectorstore = None
        self.llm = None
        self.is_loaded = False
        
    def load_documents(self, data_path="../data/sanskrit_docs"):
        """Load and process Sanskrit documents"""
        print("Loading Sanskrit documents...")
        loader = SanskritDocumentLoader()
        documents = loader.load(data_path)
        
        print("Preprocessing documents...")
        chunks = preprocess_documents(documents)
        
        print(f"Total chunks created: {len(chunks)}")
        
        print("Creating embeddings and vector store...")
        embeddings = load_embeddings()
        vectorstore = create_vector_store(chunks, embeddings)
        
        print("Loading language model...")
        llm = load_llm()

        self.vectorstore = vectorstore
        self.llm = llm
        self.is_loaded = True
        
        return len(documents), len(chunks)
    
    def ask_question(self, question, k=3, max_context_length=1000):
        """Ask a question and get an answer based on Sanskrit documents"""
        if not self.is_loaded:
            return "Error: Documents not loaded. Please load documents first."
        
        if self.llm is None:
            return "Error: Language model not loaded."
        
        try:
            docs = self.vectorstore.similarity_search(question, k=k)
            
            context_parts = []
            total_length = 0
            
            for i, doc in enumerate(docs, 1):
                content = doc.page_content.strip()
                if total_length + len(content) <= max_context_length:
                    context_parts.append(content)
                    total_length += len(content)
                else:
                    remaining = max_context_length - total_length
                    if remaining > 50:
                        context_parts.append(content[:remaining] + "...")
                    break
            
            context = "\n\n".join(context_parts)
            
            prompt = f"""आप एक अनुभवी संस्कृत विद्वान हैं। नीचे दिए गए संदर्भ अंशों के आधार पर प्रश्न का उत्तर केवल इन्हीं अंशों पर आधारित होकर संस्कृत में दें।

संदर्भ अंश:
{context}

प्रश्न: {question}

उत्तर (केवल संस्कृत में):"""
            
            response = self.llm.invoke(prompt)
            
            if isinstance(response, str):
                answer = response.strip()
            else:
                answer = str(response).strip()
            
            return {
                "answer": answer,
                "context": context,
                "sources_used": len(docs)
            }

        except Exception as e:
            return {
                "answer": f"त्रुटि: उत्तर जनरेट करने में समस्या आई - {str(e)}",
                "context": "",
                "sources_used": 0
            }
    
    def get_system_status(self):
        """Get current system status"""
        return {
            "loaded": self.is_loaded,
            "vectorstore": "Available" if self.vectorstore else "Not available",
            "llm": "Available" if self.llm else "Not available"
        }


rag_system = SanskritRAGSystem()


def main():
    print("Sanskrit RAG System")
    print("==================")
    
    try:
        doc_count, chunk_count = rag_system.load_documents()
        print(f"System ready! Loaded {doc_count} documents with {chunk_count} chunks.")
    except Exception as e:
        print(f"Error loading documents: {e}")
        return
    
    while True:
        question = input("\nEnter your Sanskrit question (or 'quit' to exit): ").strip()
        
        if question.lower() in ['quit', 'exit', 'q']:
            break
        
        if not question:
            print("Please enter a valid question.")
            continue
        
        result = rag_system.ask_question(question)
        
        if isinstance(result, dict):
            print("\nAnswer:")
            print(result.get("answer", ""))
        else:
            print(f"\n{result}")


if __name__ == "__main__":
    main()
