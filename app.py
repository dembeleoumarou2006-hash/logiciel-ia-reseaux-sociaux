from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse

app = FastAPI()

def analyser_post(texte):
    score = 50

    if len(texte) > 100:
        score += 20

    mots_forts = ["gratuit", "nouveau", "astuce", "secret", "incroyable"]

    for mot in mots_forts:
        if mot in texte.lower():
            score += 5

    return min(score, 100)


@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <h1>Mon outil IA</h1>
    <form action="/analyser" method="post">
        <textarea name="texte"></textarea><br>
        <button type="submit">Analyser</button>
    </form>
    """


@app.post("/analyser", response_class=HTMLResponse)
def analyser(texte: str = Form(...)):
    score = analyser_post(texte)

    return f"""
    <h1>Résultat</h1>
    <p>Score : {score}/100</p>
    <a href="/">Retour</a>
    """
