from datetime import datetime
FICHIER_OPERATIONS = "budget.txt"
FICHIER_PARAMETRES = "parametres.txt"
DEVISES = ["EUR", "USD", "GBP", "XOF", "XAF"]
# Mots ou symboles qui permettent de reconnaître la devise d'une ligne du fichier
MARQUES_DEVISE = {
    "EUR": ["EUR", "EUROS", "€"],
    "USD": ["USD", "$"],
    "GBP": ["GBP", "£"],
    "XOF": ["XOF"],
    "XAF": ["XAF"],
}
# Symboles à enlever pour pouvoir lire le montant (EUROS avant EUR)
SYMBOLES = ["EUROS", "EUR", "€", "USD", "$", "GBP", "£", "XOF", "XAF", "FCFA", "CFA"]
revenus = 0
depenses = 0
operations = []
def enregistrer_operation(operation):
    date = datetime.now().strftime("%d/%m/%Y %H:%M")
    with open(FICHIER_OPERATIONS, "a", encoding="utf-8") as fichier:
        fichier.write(operation + " | " + date + "\n")
def lire_historique():
    try:
        with open(FICHIER_OPERATIONS, "r", encoding="utf-8") as fichier:
            return fichier.read()
    except FileNotFoundError:
        return ""
def ligne_dans_devise(texte, devise):
    """Dit si une ligne du fichier est dans la devise choisie."""
    texte = texte.upper()
    for marque in MARQUES_DEVISE.get(devise, [devise]):
        if marque in texte:
            return True
    return False
def lire_montant(ligne):
    """Extrait le montant d'une ligne du type 'Dépense : 50.0 EUR | date'."""
    montant_texte = ligne.split(":")[1].split("|")[0].upper()
    for symbole in SYMBOLES:
        montant_texte = montant_texte.replace(symbole, "")
    return float(montant_texte.strip().replace(",", "."))
def calculer_soldes(devise):
    soldes = {
        "mensuel": {"revenus": 0, "depenses": 0},
        "annuel": {"revenus": 0, "depenses": 0},
        "global": {"revenus": 0, "depenses": 0},
    }
    maintenant = datetime.now()
    try:
        with open(FICHIER_OPERATIONS, "r", encoding="utf-8") as fichier:
            for ligne in fichier:
                texte = ligne.strip()
                texte_min = texte.lower()
                if "revenu" in texte_min:
                    type_operation = "revenus"
                elif "dépense" in texte_min:
                    type_operation = "depenses"
                else:
                    continue
                if not ligne_dans_devise(texte, devise):
                    continue
                try:
                    montant = lire_montant(texte)
                    date_texte = texte.split("|")[1].strip()
                    date_operation = datetime.strptime(date_texte, "%d/%m/%Y %H:%M")
                except (ValueError, IndexError):
                    continue
                # Solde global : toutes les dates
                soldes["global"][type_operation] += montant
                if date_operation.year == maintenant.year:
                    soldes["annuel"][type_operation] += montant
                    if date_operation.month == maintenant.month:
                        soldes["mensuel"][type_operation] += montant
    except FileNotFoundError:
        print("Aucun historique trouvé.")
    return soldes
def charger_budget(devise):
    total_revenus = 0
    total_depenses = 0
    if devise is None:
        return 0, 0
    try:
        with open(FICHIER_OPERATIONS, "r", encoding="utf-8") as fichier:
            for ligne in fichier:
                ligne = ligne.strip()
                if not ligne_dans_devise(ligne, devise):
                    continue
                try:
                    montant = lire_montant(ligne)
                except (ValueError, IndexError):
                    print("Montant invalide dans le fichier :", ligne)
                    continue
                if "dépense" in ligne.lower():
                    total_depenses += montant
                elif "revenu" in ligne.lower():
                    total_revenus += montant
    except FileNotFoundError:
        pass  # Pas encore d'historique : on part de zéro
    return total_revenus, total_depenses
def afficher_devise(devise):
    if devise == "EUR":
        return "€"
    elif devise == "USD":
        return "$"
