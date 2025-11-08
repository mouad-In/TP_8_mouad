from pymongo import MongoClient
from datetime import datetime

client = MongoClient("mongodb://localhost:27017/")
db = client["ecommerceDB"]
produits_col = db["Produits"]
commandes_col = db["commandes"]
clients_col = db["clients"]



def creer_commande():
    client_nom = input("Nom du client : ")
    produit_nom = input("Nom du produit : ")
    quantite = int(input("Quantité : "))

    client_doc = clients_col.find_one({"nom": client_nom})
    produit_doc = produits_col.find_one({"nom": produit_nom})

    if not client_doc or not produit_doc:
        print(" Client ou produit introuvable.")
        return

    commande = {
        "client_id": client_doc["_id"],
        "produit_id": produit_doc["_id"],
        "date_commande": datetime.now(),
        "quantite": quantite,
        "statut": "en cours"
    }
    commandes_col.insert_one(commande)
    print(" Commande ajoutée avec succès.")


def afficher_tous_les_produits():
    print("\n Liste des produits :")
    for p in produits_col.find():
        print(p)


def rechercher_commandes_client():
    nom = input("Nom du client : ")
    client_doc = clients_col.find_one({"nom": nom})
    if not client_doc:
        print(" Client introuvable.")
        return
    for cmd in commandes_col.find({"client_id": client_doc["_id"]}):
        print(cmd)


def commandes_livrees():
    print("\n Commandes livrées :")
    for cmd in commandes_col.find({"statut": "livrée"}):
        print(cmd)


def maj_produit():
    nom = input("Nom du produit à modifier : ")
    nouveau_prix = float(input("Nouveau prix : "))
    result = produits_col.update_one({"nom": nom}, {"$set": {"prix": nouveau_prix}})
    if result.modified_count > 0:
        print(" Produit mis à jour.")
    else:
        print(" Produit introuvable.")


def ajouter_champ_disponible():
    result = produits_col.update_many({}, {"$set": {"disponible": True}})
    print(f" {result.modified_count} produits mis à jour avec le champ 'disponible'.")


def supprimer_commande():
    client_nom = input("Nom du client : ")
    produit_nom = input("Nom du produit : ")
    client_doc = clients_col.find_one({"nom": client_nom})
    produit_doc = produits_col.find_one({"nom": produit_nom})
    if not client_doc or not produit_doc:
        print(" Client ou produit introuvable.")
        return
    result = commandes_col.delete_one({"client_id": client_doc["_id"], "produit_id": produit_doc["_id"]})
    if result.deleted_count > 0:
        print(" Commande supprimée.")
    else:
        print(" Commande non trouvée.")



def supprimer_commandes_client():
    nom = input("Nom du client : ")
    client_doc = clients_col.find_one({"nom": nom})
    if not client_doc:
        print(" Client introuvable.")
        return
    result = commandes_col.delete_many({"client_id": client_doc["_id"]})
    print(f" {result.deleted_count} commandes supprimées pour le client {nom}.")



def trier_commandes_date():
    print("\n Commandes triées par date (récente → ancienne) :")
    for cmd in commandes_col.find().sort("date_commande", -1):
        print(cmd)



def produits_disponibles():
    print("\n Produits disponibles :")
    for p in produits_col.find({"disponible": True}):
        print(p)



def menu():
    while True:
        print("\n=== MENU E-COMMERCE ===")
        print("1. Ajouter une commande")
        print("2. Afficher tous les produits")
        print("3. Afficher les produits disponibles")
        print("4. Rechercher une commande par client")
        print("5. Mettre à jour un produit")
        print("6. Supprimer une commande")
        print("7. Supprimer les commandes d’un client")
        print("8. Afficher les produits disponibles")
        print("9. Trier les commandes par date")
        print("10. Quitter")

        choix = input(" Votre choix : ")

        if choix == "1": creer_commande()
        elif choix == "2": afficher_tous_les_produits()
        elif choix == "3": produits_disponibles()
        elif choix == "4": rechercher_commandes_client()
        elif choix == "5": maj_produit()
        elif choix == "6": supprimer_commande()
        elif choix == "7": supprimer_commandes_client()
        elif choix == "8": produits_disponibles()
        elif choix == "9": trier_commandes_date()
        elif choix == "10":
            print(" Au revoir !")
            break
        else:
            print(" Choix invalide, réessayez.")

if __name__ == "__main__":
    menu()
