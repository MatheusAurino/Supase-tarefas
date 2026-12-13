"""
Tarefas com Supabase (BaaS)
Front em Flask; autenticação, banco e regras de acesso ficam no Supabase.
"""
import os

from dotenv import load_dotenv
from flask import Flask, flash, redirect, render_template, request, session, url_for
from supabase import Client, ClientOptions, create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")  # anon key (pública)

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET", "troque-esta-chave")


def supabase_publico() -> Client:
    """Cliente sem usuário: usado só para login e cadastro."""
    return create_client(SUPABASE_URL, SUPABASE_KEY)


def supabase_do_usuario() -> Client:
    """Cliente que fala com o banco em nome do usuário logado (o RLS usa esse token)."""
    token = session["token"]
    return create_client(
        SUPABASE_URL,
        SUPABASE_KEY,
        options=ClientOptions(headers={"Authorization": f"Bearer {token}"}),
    )


def tratar_erro(e: Exception):
    """Token vencido -> volta pro login; outros erros -> mostra na tela."""
    if "JWT" in str(e) or "401" in str(e):
        session.clear()
        flash("Sessão expirada, entre novamente.")
        return redirect(url_for("login"))
    flash(f"Erro: {e}")
    return redirect(url_for("listar"))


# ---------------- Autenticação (Supabase Auth) ----------------

@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        if "token" in session:
            return redirect(url_for("listar"))
        return render_template("login.html")

    email = request.form["email"].strip()
    senha = request.form["senha"]
    acao = request.form["acao"]
    credenciais = {"email": email, "password": senha}

    try:
        sb = supabase_publico()
        if acao == "cadastrar":
            resp = sb.auth.sign_up(credenciais)
        else:
            resp = sb.auth.sign_in_with_password(credenciais)
    except Exception as e:
        flash(f"Não foi possível {acao}: {e}")
        return redirect(url_for("login"))

    if resp.session is None:  # quando a confirmação por e-mail está ligada
        flash("Cadastro feito! Confirme o e-mail e depois entre.")
        return redirect(url_for("login"))

    session["token"] = resp.session.access_token
    session["email"] = resp.user.email
    return redirect(url_for("listar"))


@app.route("/sair")
def sair():
    session.clear()
    return redirect(url_for("login"))


# ---------------- CRUD de tarefas (Supabase Database) ----------------

@app.before_request
def exigir_login():
    if request.endpoint not in ("login", "static") and "token" not in session:
        return redirect(url_for("login"))


@app.route("/tarefas")
def listar():
    try:
        resp = (
            supabase_do_usuario()
            .table("tarefas")
            .select("*")
            .order("criada_em", desc=True)
            .execute()
        )
    except Exception as e:
        if "JWT" in str(e) or "401" in str(e):
            return tratar_erro(e)
        flash(f"Erro: {e}")
        return render_template("tarefas.html", tarefas=[])
    return render_template("tarefas.html", tarefas=resp.data)


@app.post("/tarefas")
def criar():
    titulo = request.form["titulo"].strip()
    if titulo:
        try:
            supabase_do_usuario().table("tarefas").insert({"titulo": titulo}).execute()
        except Exception as e:
            return tratar_erro(e)
    return redirect(url_for("listar"))


@app.post("/tarefas/<int:id>/alternar")
def alternar(id):
    concluida = request.form["concluida"] == "true"
    try:
        supabase_do_usuario().table("tarefas").update({"concluida": not concluida}).eq("id", id).execute()
    except Exception as e:
        return tratar_erro(e)
    return redirect(url_for("listar"))


@app.post("/tarefas/<int:id>/excluir")
def excluir(id):
    try:
        supabase_do_usuario().table("tarefas").delete().eq("id", id).execute()
    except Exception as e:
        return tratar_erro(e)
    return redirect(url_for("listar"))


if __name__ == "__main__":
    app.run(debug=True)
