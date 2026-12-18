# Gestionnaire de budget

Programme en Python pour gérer son budget au quotidien : suivre les entrées et sorties d'argent, consulter l'historique des opérations et suivre l'évolution de son solde.

## Fonctionnalités

Le programme propose un menu de 7 options :

1. Ajouter une dépense
2. Ajouter un revenu
3. Voir mon solde
4. Quitter
5. Voir l'historique des opérations
6. Entrer votre devise
7. Définir votre budget mensuel

On peut aussi choisir sa devise (EUR, USD, GBP, XOF, XAF). Les données sont conservées dans des fichiers, donc on les retrouve d'une utilisation à l'autre.

## Lancer le programme

Python 3 doit être installé.

```
python main.py
```

Au premier lancement, le programme demande d'enregistrer son budget et sa devise. Ensuite, grâce aux boucles, le menu se réaffiche après chaque action, jusqu'à ce que l'on choisisse de quitter.

## Ce que j'ai utilisé

Python, avec Visual Studio Code. Notions mises en pratique :

- variables et données
- boucles "while True" et "with"
- fonctions ("def") et "return"
- gestion des erreurs ("try" / "except")
- conditions ("if" / "elif" / "else")
- lecture et écriture de fichiers

## Ce que j'ai appris

Je n'avais jamais appris à programmer. J'ai fait ce projet pour découvrir la programmation, et j'ai été guidé par un chatbot tout au long du travail. Il m'a permis de comprendre les bases de Python et de les appliquer concrètement dans un vrai programme.

C'est la première version : ce n'est pas encore une application avec interface, mais elle fonctionne, et j'en suis fier.

## Améliorations prévues

- Soldes par mois et par année (version 2)
