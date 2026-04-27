from app.rag.retriever import Retriever
from app.rag.generator import AnswerGenerator


class QueryService:
    def __init__(self):
        self.retriever = Retriever()
        self.generator = AnswerGenerator()

    def ask(self, question: str, formation: str = None, annee: str = None, top_k: int = 5) -> dict:
        if not formation or not annee:
            return {
                "question": question,
                "answer": "Avant toute chose, pourriez-vous m'indiquer votre formation ainsi que votre année d'étude ?",
                "sources": [],
                "context": ""
            }

        search_query = question
        if formation:
            search_query = f"{question} {formation}"

        results = self.retriever.retrieve(search_query, formation=formation, annee=annee, top_k=top_k)
        response = self.generator.generate_answer(search_query, results, user_formation=formation)
        
        # Restore the original question in the response
        response["question"] = question
        return response