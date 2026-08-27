from collections import Counter

corpus = [
    "Le chat mange du poisson.",
    "Le chat aime le poisson.",
    "Le chien mange de la viande.",
    "Le chien aime la viande.",
    "Le chat joue dans le jardin.",
    "Le chien joue dans le jardin."
]

def tokeniser(phrase):
    phrase = phrase.lower().replace(".", "")
    return ["<s>"] + phrase.split() + ["</s>"]

corpus_tokenise = [tokeniser(p) for p in corpus]

def construire_unigrammes(corpus):
    return Counter(token for phrase in corpus for token in phrase)

def construire_bigrammes(corpus):
    c = Counter()
    for phrase in corpus:
        for i in range(len(phrase)-1):
            c[(phrase[i], phrase[i+1])] += 1
    return c

def construire_trigrammes(corpus):
    c = Counter()
    for phrase in corpus:
        for i in range(len(phrase)-2):
            c[(phrase[i], phrase[i+1], phrase[i+2])] += 1
    return c

unigrammes = construire_unigrammes(corpus_tokenise)
bigrammes = construire_bigrammes(corpus_tokenise)
trigrammes = construire_trigrammes(corpus_tokenise)

def probabilite_bigramme(mot_precedent, mot):
    total = unigrammes[mot_precedent]
    if total == 0:
        return 0
    return bigrammes[(mot_precedent, mot)] / total

def probabilite_laplace(mot_precedent, mot):
    V = len(unigrammes)
    return (bigrammes[(mot_precedent, mot)] + 1) / (
        unigrammes[mot_precedent] + V
    )

def predire_mot_suivant(contexte):
    tokens = contexte.lower().split()
    if not tokens:
        return {}
    dernier = tokens[-1]
    candidats = {}
    for (precedent, suivant), freq in bigrammes.items():
        if precedent == dernier:
            candidats[suivant] = freq / unigrammes[precedent]
    return candidats

def probabilite_phrase(phrase):
    tokens = tokeniser(phrase)
    p = 1.0
    for i in range(1, len(tokens)):
        p *= probabilite_bigramme(tokens[i-1], tokens[i])
    return p

def generer_phrase():
    mot = "<s>"
    phrase = []
    while mot != "</s>":
        candidats = predire_mot_suivant(mot)
        if not candidats:
            break
        maximum = max(candidats.values())
        meilleurs = [m for m,p in candidats.items() if p == maximum]
        mot = meilleurs[0]
        if mot != "</s>":
            phrase.append(mot)
    return " ".join(phrase)

corpus_correction = [
    "Il a sept ans.",
    "Elle a sept ans.",
    "Mon frère a sept ans.",
    "Il a cet objet.",
    "Elle a cet objet.",
    "Il prend cet objet."
]

correction_tokenisee = [tokeniser(p) for p in corpus_correction]
unigrammes_corr = construire_unigrammes(correction_tokenisee)
bigrammes_corr = construire_bigrammes(correction_tokenisee)

def prob_corr(precedent, mot):
    total = unigrammes_corr[precedent]
    if total == 0:
        return 0
    return bigrammes_corr[(precedent, mot)] / total

def corriger_phrase(phrase):
    tokens = phrase.lower().replace(".", "").split()
    resultat = []
    for i, mot in enumerate(tokens):
        if mot == "cet" and i > 0 and tokens[i-1] == "a":
            if prob_corr("a", "sept") > prob_corr("a", "cet"):
                resultat.append("sept")
            else:
                resultat.append("cet")
        else:
            resultat.append(mot)
    return " ".join(resultat)

def comparer_phrases(p1, p2):
    a = probabilite_phrase(p1)
    b = probabilite_phrase(p2)
    print("Phrase 1 :", p1, "| Probabilité :", a)
    print("Phrase 2 :", p2, "| Probabilité :", b)
    if a > b:
        print("La phrase 1 est plus probable.")
    elif b > a:
        print("La phrase 2 est plus probable.")
    else:
        print("Les deux phrases ont la même probabilité.")

while True:
    print("\n========== MINI MODELE DE LANGAGE ==========")
    print("1. Afficher le vocabulaire")
    print("2. Afficher les unigrammes")
    print("3. Afficher les bigrammes")
    print("4. Afficher les trigrammes")
    print("5. Calculer une probabilité")
    print("6. Prédire le mot suivant")
    print("7. Générer une phrase")
    print("8. Calculer la probabilité d'une phrase")
    print("9. Corriger une phrase")
    print("10. Comparer deux phrases")
    print("11. Quitter")

    choix = input("Votre choix : ")

    if choix == "1":
        print(sorted(unigrammes.keys()))

    elif choix == "2":
        for mot, freq in unigrammes.items():
            print(mot, ":", freq)

    elif choix == "3":
        for bg, freq in bigrammes.items():
            print(bg, ":", freq)

    elif choix == "4":
        for tg, freq in trigrammes.items():
            print(tg, ":", freq)

    elif choix == "5":
        precedent = input("Mot précédent : ").lower()
        mot = input("Mot : ").lower()
        print("Probabilité =", probabilite_bigramme(precedent, mot))

    elif choix == "6":
        contexte = input("Contexte : ")
        candidats = predire_mot_suivant(contexte)
        for mot, p in candidats.items():
            print(mot, ":", p)

    elif choix == "7":
        print("Phrase générée :", generer_phrase())

    elif choix == "8":
        phrase = input("Phrase : ")
        print("Probabilité :", probabilite_phrase(phrase))

    elif choix == "9":
        phrase = input("Phrase à corriger : ")
        print("Correction :", corriger_phrase(phrase))

    elif choix == "10":
        p1 = input("Première phrase : ")
        p2 = input("Deuxième phrase : ")
        comparer_phrases(p1, p2)

    elif choix == "11":
        print("Fin du programme.")
        break

    else:
        print("Choix invalide.")
