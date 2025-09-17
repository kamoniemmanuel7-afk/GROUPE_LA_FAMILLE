from flask import Flask, render_template

app = Flask(__name__, template_folder="templates", static_folder="static")

# Page d'accueil
@app.route("/")
def index():
    sections = {
        "Nos projets": [
            ("logo1.png", "Espoirs des Enfants Orphelins", "espoir"),
            ("logo2.png", "Autobiographie", "autobiographie"),
            ("logo3.png", "IDTG", "idtg"),
            ("logo4.png", "RIK", "rik"),
            ("logo5.png", "Sokafa", "sokafa"),
        ],
        "Informations": [
            ("logo6.png", "À propos", "apropos"),
            ("logo7.png", "Contact", "contact"),
            ("logo8.png", "Équipe", "equipe")  # ✅ ajout du lien vers l'équipe
        ]
    }
    return render_template("index.html", sections=sections)

# Routes pour chaque page
@app.route("/espoir")
def espoir():
    return render_template("espoirs-des-enfants-orphelins.html")

@app.route("/autobiographie")
def autobiographie():
    return render_template("autobiographie.html")

@app.route("/idtg")
def idtg():
    return render_template("idtg.html")

@app.route("/rik")
def rik():
    return render_template("rik.html")

@app.route("/sokafa")
def sokafa():
    return render_template("sokafa.html")

@app.route("/apropos")
def apropos():
    return render_template("apropos.html")

@app.route("/contact")
def contact():
    return render_template("contact.html")

# ✅ Page Équipe
@app.route("/equipe")
def equipe():
    team = {
        "Fondateur": [
            {
                "nom": "Emmanuel Kamoni",  # 👉 Ton nom
                "role": "Fondateur",
                "photo": "fondateur.jpg"   # 👉 Mets ta photo dans static/images/fondateur.jpg
            }
        ],
        "Développeurs": [
            {
                "nom": "Marie Claire",
                "role": "Développeuse",
                "photo": "dev1.jpg"
            }
        ],
        "Responsables de modules": [
            {
                "nom": "Ali Omar",
                "role": "Responsable Module Formation",
                "photo": "module1.jpg"
            },
            {
                "nom": "Fatima Ndiaye",
                "role": "Responsable Module Communication",
                "photo": "module2.jpg"
            }
        ]
    }
    return render_template("equipe.html", team=team)

if __name__ == "__main__":
    app.run(debug=True)