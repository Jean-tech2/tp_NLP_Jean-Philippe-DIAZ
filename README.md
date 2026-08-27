# TP — Modèles de langage basés sur les N-grammes

## Présentation

Ce projet a été réalisé dans le cadre d'un travail pratique de **Traitement Automatique du Langage Naturel (NLP)**.

L'objectif est de construire un modèle de langage statistique basé sur les **N-grammes** et de l'utiliser pour analyser et générer du texte.

## Objectifs du TP

Le programme permet de :

- tokeniser un corpus de textes ;
- construire les unigrammes ;
- construire les bigrammes ;
- construire les trigrammes ;
- calculer les fréquences des N-grammes ;
- calculer les probabilités conditionnelles ;
- prédire le mot suivant ;
- générer une phrase ;
- calculer la probabilité d'une phrase ;
- comparer deux phrases ;
- effectuer une correction contextuelle ;
- appliquer le lissage de Laplace.

## Structure du projet

```text
TP-Ngrammes/
│
├── README.md
├── tp_ngrammes.py
│
└── rapport/
    └── Rapport_TP_Ngrammes_complet.docx

## Corpus utilisé

Le corpus principal utilisé dans le programme est composé des phrases suivantes :

Le chat mange du poisson.
Le chat aime le poisson.
Le chien mange de la viande.
Le chien aime la viande.
Le chat joue dans le jardin.
Le chien joue dans le jardin.