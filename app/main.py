from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Polytech Guide Interactif API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 1. Le modèle de donnée attendu venant du front-end
class NodeRequest(BaseModel):
    node_id: str

NAVIGATION_TREE = {
    # ==========================================
    # MENU PRINCIPAL
    # ==========================================
    "accueil": {
        "message": "Bonjour ! Je suis votre guide d'orientation virtuel. Quel domaine d'excellence souhaitez-vous explorer aujourd'hui ?",
        "choix": [
            {"texte": " Formation EIT (Écologie Industrielle et Territoriale)", "cible": "eit_menu"},
            {"texte": " Formation IDU (Ingénierie des Données / Data)", "cible": "idu_menu"},
            {"texte": " Formation SNI (Systèmes Numériques Industriels)", "cible": "sni_menu"},
            {"texte": " Formation BEE (Bâtiment et Efficacité Énergétique)", "cible": "bee_menu"},
            {"texte": "Formation Mécanique", "cible": "meca_menu"}
        ]
    },

    # ==========================================
    # SECTION EIT (Existant)
    # ==========================================
    "eit_menu": {
        "message": "Bienvenue dans la filière EIT. Sur quel aspect de cette formation tournée vers l'avenir souhaitez-vous vous renseigner ?",
        "choix": [
            {"texte": "Débouchés et Métiers", "cible": "eit_metiers"},
            {"texte": "Compétences Techniques et Outils", "cible": "eit_competences"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },
    "eit_metiers": {
        "message": "Voici les informations sur les métiers EIT. Que voulez-vous savoir ?",
        "choix": [
            {"texte": "Quels sont les principaux métiers accessibles ?", "cible": "eit_q1"},
            {"texte": "Quel est le salaire d'un ingénieur EIT débutant ?", "cible": "eit_q2"},
            {"texte": " Retour aux thèmes EIT", "cible": "eit_menu"}
        ]
    },
    "eit_q1": {
        "message": "Les 6 métiers cibles sont : Chef de Projet EIT, Ingénieur Environnement/HSE, Ingénieur Traitement de l'Eau, Chargé de Mission Planification Énergétique, Ingénieur Réseaux de Chaleur, et Responsable Déchets.",
        "choix": [
            {"texte": "Poser une autre question sur les métiers", "cible": "eit_metiers"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },
    "eit_q2": {
        "message": "Le salaire moyen d'un ingénieur environnement est de 40 250€ par an (Glassdoor 2025).",
        "choix": [
            {"texte": "Poser une autre question sur les métiers", "cible": "eit_metiers"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },

    # ==========================================
    # SECTION IDU (DATA)
    # ==========================================
    "idu_menu": {
        "message": "Bienvenue dans la filière IDU (Ingénierie des Données). L'or noir du 21e siècle ! Que souhaitez-vous découvrir ?",
        "choix": [
            {"texte": "Métiers et Débouchés Data", "cible": "idu_metiers"},
            {"texte": "Compétences et Architecture Système", "cible": "idu_competences"},
            {"texte": "Projets Pratiques et Bonnes Pratiques", "cible": "idu_projets"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },
    "idu_metiers": {
        "message": "La filière IDU forme des experts très prisés sur le marché. Les métiers phares sont :\n- **Data Engineer** : Architecte des pipelines et des processus ETL.\n- **Data Scientist** : Expert en création de modèles de Machine Learning.\n- **Data Analyst** : Spécialiste de la visualisation de données et du reporting d'aide à la décision.",
        "choix": [
            {"texte": "Voir les compétences requises", "cible": "idu_competences"},
            {"texte": "Retour au menu IDU", "cible": "idu_menu"}
        ]
    },
    "idu_competences": {
        "message": "Un ingénieur IDU maîtrise une stack technique complète. \n**Outils & Langages :** Python, SQL, Spark, Kafka, Docker, bases de données SQL et NoSQL, et le Machine Learning.\n**Architecture :** Il gère tout le cycle de la donnée (Collecte → Stockage dans des Data Lakes → Traitement via pipelines → Analyse).",
        "choix": [
            {"texte": "Voir les projets associés", "cible": "idu_projets"},
            {"texte": " Retour au menu IDU", "cible": "idu_menu"}
        ]
    },
    "idu_projets": {
        "message": "En IDU, les étudiants travaillent sur des projets concrets comme la création de pipelines ETL, l'analyse ML ou le développement de dashboards Data interactifs. \n\n**Bonnes pratiques exigées :** Code propre, documentation rigoureuse, maîtrise de Git, création de tests, et intégration des normes de cybersécurité.",
        "choix": [
            {"texte": " Retour au menu IDU", "cible": "idu_menu"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },

    # ==========================================
    # SECTION SNI
    # ==========================================
    "sni_menu": {
        "message": "Bienvenue dans la filière SNI (Systèmes Numériques Industriels). L'innovation au cœur de l'embarqué ! Que souhaitez-vous savoir ?",
        "choix": [
            {"texte": "Objectifs et Blocs de Compétences", "cible": "sni_objectifs"},
            {"texte": "Outils, Microcontrôleurs et Protocoles", "cible": "sni_outils"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },
    "sni_objectifs": {
        "message": "L'objectif d'excellence de la formation SNI est de former des ingénieurs capables de concevoir de A à Z des systèmes d'acquisition, de traiter des signaux complexes et de développer des systèmes embarqués de pointe.\n\n**Blocs de compétences :** Acquisition de données, traitement du signal, automatisation, et systèmes embarqués.",
        "choix": [
            {"texte": "Quels sont les outils utilisés ?", "cible": "sni_outils"},
            {"texte": " Retour au menu SNI", "cible": "sni_menu"}
        ]
    },
    "sni_outils": {
        "message": "Les ingénieurs SNI s'appuient sur un matériel industriel de pointe : microcontrôleurs STM32, plateformes ESP32 et Raspberry Pi. \nIls maîtrisent parfaitement les protocoles de communication essentiels tels que I2C, SPI, UART et le bus CAN.\n\n**Projets phares :** Systèmes IoT connectés et pipelines embarqués.",
        "choix": [
            {"texte": " Retour au menu SNI", "cible": "sni_menu"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },

    # ==========================================
    # SECTION BEE
    # ==========================================
    "bee_menu": {
        "message": "Bienvenue dans la filière BEE (Bâtiment et Efficacité Énergétique). Les ingénieurs qui construisent le monde de demain ! Que voulez-vous savoir ?",
        "choix": [
            {"texte": "Objectifs de la formation", "cible": "bee_objectifs"},
            {"texte": "Compétences et Logiciels maîtrisés", "cible": "bee_competences"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },
    "bee_objectifs": {
        "message": "La filière BEE répond aux grands défis climatiques en formant des ingénieurs experts en bâtiment durable et en optimisation énergétique.\n\n**Projets phares :** Réalisation de simulations énergétiques avancées et conception de structures éco-responsables.",
        "choix": [
            {"texte": "Quelles sont les compétences techniques ?", "cible": "bee_competences"},
            {"texte": " Retour au menu BEE", "cible": "bee_menu"}
        ]
    },
    "bee_competences": {
        "message": "Les compétences clés incluent la Simulation thermique, la modélisation BIM, l'Analyse du Cycle de Vie (ACV), la conception structurelle et la gestion de projets de grande envergure.\n\n**Logiciels professionnels utilisés :** Revit, Navisworks, EnergyPlus, et Robot Structural Analysis.",
        "choix": [
            {"texte": " Retour au menu BEE", "cible": "bee_menu"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },

    # ==========================================
    # SECTION MECANIQUE
    # ==========================================
    "meca_menu": {
        "message": "Bienvenue dans la filière Mécanique. L'ingénierie physique de haute précision ! Que souhaitez-vous découvrir ?",
        "choix": [
            {"texte": "Métiers et Secteurs d'activité", "cible": "meca_metiers"},
            {"texte": "Compétences et Logiciels (CAO/FAO)", "cible": "meca_competences"},
            {"texte": "Focus sur l'Aéronautique et la Robotique", "cible": "meca_focus"},
            {"texte": "Projets pratiques et Bonnes Pratiques", "cible": "meca_projets"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    },
    "meca_metiers": {
        "message": "Un ingénieur mécanique est très polyvalent. Il peut s'orienter vers :\n- Ingénieur R&D ou Bureau d'études\n- Ingénieur méthodes ou production\n- Ingénieur structures, qualité moteur, métrologie ou encore Roboticien.\n\n**Secteurs recruteurs :** Aéronautique, spatial, automobile, construction navale, défense, énergie, et industrie 4.0.",
        "choix": [
            {"texte": "Voir les compétences techniques", "cible": "meca_competences"},
            {"texte": " Retour au menu Mécanique", "cible": "meca_menu"}
        ]
    },
    "meca_competences": {
        "message": "L'expertise technique s'articule autour de la CAO, du calcul par éléments finis (EF), de la Résistance des Matériaux (RDM), de la mécanique des fluides et de la thermodynamique.\n\n**Logiciels de référence maîtrisés :**\n- CAO/CAM : SolidWorks, CATIA V5/V6, AutoCAD, Inventor.\n- Simulation : ANSYS, Abaqus, NASTRAN.\n- FAO et PLM : Mastercam, TopSolid, Windchill, ENOVIA.",
        "choix": [
            {"texte": "Voir le Focus Aéro & Robotique", "cible": "meca_focus"},
            {"texte": " Retour au menu Mécanique", "cible": "meca_menu"}
        ]
    },
    "meca_focus": {
        "message": " **L'Aéronautique :** L'ingénieur mécanique peut devenir intégrateur satellite ou ingénieur maintenance/essais chez de grands noms comme Airbus, Safran, Thales ou Dassault.\n\n **La Robotique & Méthodes :** Le roboticien conçoit et intègre des systèmes via mécatronique et programmation (ROS, C++, Python). L'ingénieur méthodes, quant à lui, optimise les procédés de fabrication, réduit les coûts et fait le pont entre le bureau d'études et l'usine.",
        "choix": [
            {"texte": "Quels sont les projets pratiques ?", "cible": "meca_projets"},
            {"texte": "Retour au menu Mécanique", "cible": "meca_menu"}
        ]
    },
    "meca_projets": {
        "message": "Durant la formation, les projets sont de niveau industriel : \n- Conception d'une pièce sous SolidWorks et validation sous ANSYS.\n- Création d'un bras robotique articulé (Arduino/ROS).\n- Optimisation Lean d'une chaîne de fabrication.\n\n**Bonnes Pratiques Incontournables :** Respecter les normes ISO et les tolérances, valider *toujours* par simulation avant prototypage, documenter via DFM, et appliquer l'AMDEC.",
        "choix": [
            {"texte": " Retour au menu Mécanique", "cible": "meca_menu"},
            {"texte": " Retour au menu principal", "cible": "accueil"}
        ]
    }
}

@app.get("/")
def root():
    return {"message": "API Guide Interactif en marche"}

# 3. La nouvelle route appelée par vos boutons HTML
@app.post("/get_chat_step")
def get_chat_step(payload: NodeRequest):
    # On va chercher le noeud correspondant (ex: "eit_menu")
    # Si le noeud n'existe pas, on renvoie l'accueil par défaut
    step_data = NAVIGATION_TREE.get(payload.node_id, NAVIGATION_TREE["accueil"])
    return step_data