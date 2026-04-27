from typing import List, Dict, Any


class AnswerGenerator:
    def build_context(self, results: List[Dict[str, Any]]) -> str:
        parts = []

        for i, result in enumerate(results, start=1):
            metadata = result.get("metadata", {})
            source = metadata.get("file_name", "inconnu")
            formation = metadata.get("formation", "inconnue")
            page = metadata.get("page", "?")
            text = result.get("text", "").strip()

            block = (
                f"[Source {i}]\n"
                f"Formation : {formation}\n"
                f"Fichier : {source}\n"
                f"Page : {page}\n"
                f"Contenu :\n{text}\n"
            )
            parts.append(block)

        return "\n\n".join(parts)

    def generate_answer(self, query: str, results: List[Dict[str, Any]], user_formation: str = None) -> Dict[str, Any]:
        if not results:
            return {
                "question": query,
                "answer": "Désolé, je n'ai trouvé aucune information correspondante.",
                "sources": [],
                "context": ""
            }

        all_qa_pairs = []
        sources = []

        # We try to extract concise Q&A if the text contains Q: and R: or Q : and R :
        for i, result in enumerate(results, start=1):
            metadata = result.get("metadata", {})
            text = result.get("text", "").strip()
            file_name = metadata.get("file_name", "inconnu")
            formation = metadata.get("formation", "inconnue")
            page = metadata.get("page", "?")

            import re
            qa_pattern = re.compile(r'(?:Q\s*:)(.*?)(?:R\s*:|A\s*:)(.*?)(?=(?:Q\s*:)|$)', re.IGNORECASE | re.DOTALL)
            pairs = qa_pattern.findall(text)
            
            for q, r in pairs:
                all_qa_pairs.append({
                    "q": q,
                    "r": r,
                    "file_name": file_name,
                    "formation": formation,
                    "page": page
                })

        if not all_qa_pairs:
            # Fallback si aucun format Q/R n'est trouvé
            best_text = results[0].get("text", "")[:400] + "..."
            final_answer = f"Voici ce que j'ai trouvé :\n\n📌 {best_text}\n*(Source: {results[0].get('metadata', {}).get('file_name', 'inconnu')})*"
        else:
            query_words = set(query.lower().split())
            best_score = -1
            best_match = None
            
            for item in all_qa_pairs:
                combined_text = (item["q"] + " " + item["r"]).lower()
                score = sum(1 for w in query_words if w in combined_text)
                
                if user_formation:
                    user_formation_lower = user_formation.lower()
                    if user_formation_lower in combined_text:
                        score += 5
                    if user_formation_lower == "idu" and "data" in combined_text:
                        score += 5
                    if user_formation_lower == "eit" and "écologie" in combined_text:
                        score += 3
                
                if score > best_score:
                    best_score = score
                    best_match = item
            
            if best_match and best_score > 0:
                final_answer = f"Voici la réponse la plus précise :\n\n📌 **Question du document :** {best_match['q'].strip()}\n\n**Réponse extraite :** {best_match['r'].strip()}\n*(Source: {best_match['file_name']})*"
                sources.append({
                    "formation": best_match["formation"],
                    "file_name": best_match["file_name"],
                    "page": best_match["page"],
                })
            else:
                final_answer = "Désolé, je n'ai pas trouvé de réponse précise à cette question pour votre formation."
        context = self.build_context(results)

        return {
            "question": query,
            "answer": final_answer,
            "sources": sources,
            "context": context,
        }