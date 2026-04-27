# chat_interactif.py

# 1. On définit notre arbre de navigation basé sur le PDF
NAVIGATION_TREE = {
    "accueil": {
        "message": "Bonjour ! Je suis votre guide d'orientation. Quel domaine souhaitez-vous explorer ?",
        "choix": [
            {"texte": "Formation EIT (Écologie Industrielle et Territoriale)", "cible": "eit_menu"},
            {"texte": "Formations Data, SNI et BEE", "cible": "data_menu"},
            {"texte": "Formation Mécanique", "cible": "meca_menu"}
        ]
    },
    
    # --- SECTION EIT ---
    "eit_menu": {
        "message": "Sur quel aspect de la formation EIT souhaitez-vous vous renseigner ?",
        "choix": [
            {"texte": "Débouchés et Métiers", "cible": "eit_metiers"},
            {"texte": "Compétences Techniques et Outils", "cible": "eit_competences"},
            {"texte": "Retour au menu principal", "cible": "accueil"}
        ]
    },
    "eit_metiers": {
        "message": "Voici les questions sur les métiers EIT. Que voulez-vous savoir ?",
        "choix": [
            {"texte": "Quels sont les principaux métiers accessibles ?", "cible": "eit_q1"},
            {"texte": "Quel est le salaire d'un ingénieur EIT débutant ?", "cible": "eit_q2"},
            {"texte": "Retour aux thèmes EIT", "cible": "eit_menu"}
        ]
    },
    "eit_q1": {
        "message": "R: Les 6 métiers cibles sont: Chef de Projet EIT, Ingénieur Environnement/HSE, Ingénieur Traitement de l'Eau, Chargé de Mission Planification Énergétique, Ingénieur Réseaux de Chaleur, et Responsable Déchets.",
        "choix": [
            {"texte": "Poser une autre question sur les métiers", "cible": "eit_metiers"},
            {"texte": "Retour au menu principal", "cible": "accueil"}
        ]
    },
    "eit_q2": {
        "message": "R: Le salaire moyen d'un ingénieur environnement est de 40 250€ par an (Glassdoor 2025).",
        "choix": [
            {"texte": "Poser une autre question sur les métiers", "cible": "eit_metiers"},
            {"texte": "Retour au menu principal", "cible": "accueil"}
        ]
    },
    
    # --- SECTION DATA / SNI / BEE (À compléter) ---
    "data_menu": {
        "message": "Quelles informations recherchez-vous pour les filières Data, SNI et BEE ?",
        "choix": [
            {"texte": "Objectif de la formation SNI", "cible": "sni_q1"},
            {"texte": "Retour au menu principal", "cible": "accueil"}
        ]
    },
    "sni_q1": {
        "message": "R: L'objectif est de former des ingénieurs capables de concevoir des systèmes d'acquisition, traiter des signaux et développer des systèmes embarqués.",
        "choix": [
            {"texte": "Retour au menu principal", "cible": "accueil"}
        ]
    },

    # --- SECTION MÉCANIQUE (À compléter) ---
    "meca_menu": {
        "message": "Section Mécanique en cours de construction...",
        "choix": [
            {"texte": "Retour au menu principal", "cible": "accueil"}
        ]
    }
}

print("========================================")
print(" Bienvenue dans le Guide RAG Polytech ")
print("========================================")

# L'état actuel de la conversation commence à "accueil"
current_node_id = "accueil"

while True:
    print("\n----------------------------------------")
    # On récupère les données de l'étape actuelle
    current_node = NAVIGATION_TREE.get(current_node_id)
    
    # On affiche le message du Chatbot
    print(f"Chatbot : {current_node['message']}\n")
    
    # On affiche les choix possibles
    choix_possibles = current_node['choix']
    for i, choix in enumerate(choix_possibles):
        print(f"  {i + 1}. {choix['texte']}")
        
    print(f"  0. Quitter le programme")
    
    # On demande à l'utilisateur de taper un numéro
    reponse = input("\nVotre choix (tapez un numéro) : ")
    
    if reponse == '0':
        break
        
    try:
        index_choix = int(reponse) - 1
        if 0 <= index_choix < len(choix_possibles):
            # On met à jour l'état actuel avec la cible du choix cliqué
            current_node_id = choix_possibles[index_choix]['cible']
        else:
            print("Choix invalide, veuillez réessayer.")
    except ValueError:
        print("Veuillez entrer un numéro valide.")

print("Au revoir !")