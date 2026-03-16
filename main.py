from flask import Flask, render_template, request, redirect, url_for, session, flash

app = Flask(__name__)
app.secret_key = "segredo_super_secreto"

# Rota inicial
@app.route("/")
def index():
    return render_template("index.html")

# Cadastro
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        nome = request.form["nome"]
        email = request.form["email"]
        senha = request.form["senha"]

        flash("Cadastro realizado com sucesso!", "success")
        return redirect(url_for("login"))

    return render_template("register.html")

# Login
@app.route("/login", methods=["GET", "POST"])
def login():
    return render_template("login.html")

# Logout
@app.route("/logout")
def logout():
    session.pop("user_id", None)
    flash("Logout realizado!", "info")
    return redirect(url_for("index"))

# Perfil
@app.route("/profile")
def profile():
   # if "user_id" not in session:
        #flash("Faça login para acessar o perfil!", "warning")
        #return redirect(url_for("login"))

    # user = User.query.get(session["user_id"])
    return render_template("profile.html", user={})

# Editar perfil
@app.route("/edit_profile", methods=["GET", "POST"])
def edit_profile():
    #if "user_id" not in session:
        #return redirect(url_for("login"))

    user = {} # User.query.get(session["user_id"])
    if request.method == "POST":
        user.nome = request.form["nome"]
        flash("Perfil atualizado!", "success")
        return redirect(url_for("profile"))

    return render_template("edit_profile.html", user=user)

# Excluir conta
@app.route("/delete_account")
def delete_account():
    if "user_id" not in session:
        return redirect(url_for("login"))

    session.pop("user_id", None)
    flash("Conta excluída!", "danger")
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
