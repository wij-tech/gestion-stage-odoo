# Gestion des stages — Module Odoo

Module Odoo destiné à gérer les demandes de stage et les conventions de stage au sein d'un établissement d'enseignement.

## Fonctionnalités présentes

- Création et suivi des demandes de stage.
- Types de stage proposés : initiation, PFA et PFE.
- Références générées automatiquement pour les demandes et les conventions.
- Statuts de demande : brouillon, validée, convention créée, terminée et refusée.
- Création de conventions avec entreprise, encadrant et dates de stage.
- Association de demandes validées à une convention.
- Vues formulaire et liste, actions et menus Odoo.

## Technologies

- Odoo (version déclarée dans le manifeste : 19.0)
- Python
- XML
- CSV

## Structure

```text
gestion-stage-odoo/
├── gestion_stage/
│   ├── models/
│   │   ├── __init__.py
│   │   └── stage.py
│   ├── security/
│   │   └── ir.model.access.csv
│   ├── views/
│   │   └── gestion_stage_views.xml
│   ├── __init__.py
│   └── __manifest__.py
├── .gitignore
└── README.md
```

## Installation

1. Copier le dossier `gestion_stage` dans un répertoire d'addons personnalisé d'Odoo.
2. Vérifier que ce répertoire est déclaré dans `addons_path`.
3. Redémarrer le serveur Odoo.
4. Activer le mode développeur, mettre à jour la liste des applications, puis installer **Stage**.

Le manifeste déclare `base` comme dépendance et charge les droits d'accès ainsi que les vues XML.

## Points à vérifier avant une utilisation réelle

Cette publication reprend le code fourni. Le module n'a pas été exécuté ni validé dans une instance Odoo dans le cadre de sa préparation. Avant une utilisation réelle, il faut notamment :

- définir des groupes et des droits d'accès adaptés aux rôles (gestionnaire, responsable, etc.) ;
- contrôler les transitions d'état et compléter le traitement du refus ;
- vérifier les règles d'association et de désassociation des demandes aux conventions ;
- tester la compatibilité des vues avec la version exacte d'Odoo utilisée ;
- tester les scénarios de création, validation, convention et clôture.

## Licence

Le manifeste du module déclare la licence **LGPL-3**.
