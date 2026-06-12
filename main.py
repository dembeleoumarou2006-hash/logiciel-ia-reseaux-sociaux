def analyser_post(texte):
    score = 50

    if len(texte) > 100:
        score += 20

    mots_forts = ["gratuit", "nouveau", "astuce", "secret", "incroyable"]

    for mot in mots_forts:
        if mot.lower() in texte.lower():
            score += 5

    return min(score, 100)

print("=== MON LOGICIEL IA ===")

texte = input("Écris ton post : ")

score = analyser_post(texte)

print("Score engagement :", score, "/100")
