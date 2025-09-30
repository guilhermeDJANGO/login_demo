
import streamlit as st
import sqlite3
from pathlib import Path
import hashlib
from datetime import datetime

DB_PATH = Path("users.db")

# ---------------------- DB helpers ----------------------
def get_conn():
    return sqlite3.connect(DB_PATH)

def init_db():
    with get_conn() as con:
        con.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        con.commit()

def hash_password(password: str) -> str:
    """Simple SHA256 hash (ok for demo; prefer passlib/bcrypt in production)."""
    return hashlib.sha256(password.encode("utf-8")).hexdigest()

def user_exists(username: str) -> bool:
    with get_conn() as con:
        cur = con.execute("SELECT 1 FROM users WHERE username = ?", (username,))
        return cur.fetchone() is not None

def create_user(username: str, password: str) -> bool:
    try:
        with get_conn() as con:
            con.execute(
                "INSERT INTO users (username, password_hash, created_at) VALUES (?, ?, ?)",
                (username, hash_password(password), datetime.utcnow().isoformat(timespec="seconds")),
            )
            con.commit()
        return True
    except sqlite3.IntegrityError:
        return False

def check_credentials(username: str, password: str) -> bool:
    with get_conn() as con:
        cur = con.execute(
            "SELECT password_hash FROM users WHERE username = ?", (username,)
        )
        row = cur.fetchone()
        if not row:
            return False
        return row[0] == hash_password(password)

# ---------------------- UI ----------------------
st.set_page_config(page_title="Demo Login Streamlit", page_icon="🔐", layout="centered")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "username" not in st.session_state:
    st.session_state.username = ""

st.title("🔐 Área de Acesso")

# Tabs for UX: Entrar | Cadastrar
tab_login, tab_register = st.tabs(["Entrar", "Cadastrar"])

with tab_login:
    st.subheader("Faça login")
    with st.form("login_form", clear_on_submit=False):
        u = st.text_input("Usuário", placeholder="seu_usuario")
        p = st.text_input("Senha", type="password", placeholder="••••••••")
        submit_login = st.form_submit_button("Entrar")
    if submit_login:
        init_db()
        if check_credentials(u.strip(), p):
            st.session_state.logged_in = True
            st.session_state.username = u.strip()
            st.success(f"Bem-vindo(a), {st.session_state.username}!")
        else:
            st.error("Usuário ou senha inválidos.")

with tab_register:
    st.subheader("Crie sua conta")
    with st.form("register_form", clear_on_submit=True):
        new_u = st.text_input("Novo usuário", placeholder="novo_usuario")
        new_p = st.text_input("Senha", type="password", placeholder="mín. 6 caracteres")
        new_p2 = st.text_input("Confirmar senha", type="password", placeholder="repita a senha")
        submit_register = st.form_submit_button("Cadastrar")

    if submit_register:
        init_db()
        nu = new_u.strip()
        if not nu or not new_p:
            st.warning("Preencha usuário e senha.")
        elif len(new_p) < 6:
            st.warning("A senha deve ter pelo menos 6 caracteres.")
        elif new_p != new_p2:
            st.warning("As senhas não conferem.")
        elif user_exists(nu):
            st.info("Usuário já existe. Tente outro nome.")
        else:
            ok = create_user(nu, new_p)
            if ok:
                # Mensagem exigida: "cadastro cocluido"
                st.success("cadastro cocluido")
            else:
                st.error("Não foi possível criar o usuário. Tente novamente.")

st.divider()

# Área privada (aparece apenas para logados)
if st.session_state.logged_in:
    st.success(f"✅ Você está logado como **{st.session_state.username}**.")
    st.write("Conteúdo restrito…")
    if st.button("Sair"):
        st.session_state.logged_in = False
        st.session_state.username = ""
        st.info("Sessão encerrada.")
