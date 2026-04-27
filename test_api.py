import json
from app.main import get_chat_step, NodeRequest

try:
    print("--- TEST 1 : Demande du menu d'accueil ---")
    req1 = NodeRequest(node_id="accueil")
    res1 = get_chat_step(req1)
    print(json.dumps(res1, indent=2, ensure_ascii=False))

    print("\n--- TEST 2 : Demande d'une question spécifique (Métiers EIT) ---")
    req2 = NodeRequest(node_id="eit_q1")
    res2 = get_chat_step(req2)
    print(json.dumps(res2, indent=2, ensure_ascii=False))
    
    print("\n--- TEST 3 : Demande d'un noeud qui n'existe pas ---")
    # Le système est censé nous renvoyer l'accueil de secours
    req3 = NodeRequest(node_id="noeud_inexistant")
    res3 = get_chat_step(req3)
    print(json.dumps(res3, indent=2, ensure_ascii=False))

except Exception as e:
    print(f"Erreur lors du test: {e}")