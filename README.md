
# Streamlit Login + Cadastro (Demo)

Pequeno exemplo de **página de login** com **cadastro** usando **Streamlit** e **SQLite**.  
Assim que o cadastro é concluído com sucesso, o app exibe a mensagem **"cadastro cocluido"**.

> ⚠️ Segurança: este projeto usa `hashlib.sha256` para simplificar o demo.
> Em produção, **use um hasher de senhas apropriado** (ex.: `passlib[bcrypt]`).

## Como rodar

1. **Crie e ative um ambiente virtual (opcional, mas recomendado):**
   ```bash
   python -m venv .venv
   # Windows:
   .venv\Scripts\activate
   # macOS/Linux:
   source .venv/bin/activate
   ```

2. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Execute o app:**
   ```bash
   streamlit run app.py
   ```

4. O navegador abrirá em algo como `http://localhost:8501`.

## Estrutura

```
.
├── app.py            # App Streamlit (login/cadastro + mensagens)
├── requirements.txt  # Dependências
└── users.db          # (criado automaticamente ao rodar) banco SQLite
```

## Notas

- O banco `users.db` é criado no mesmo diretório na primeira execução.
- Para **limpar** os usuários, pare o app e apague o arquivo `users.db`.
- Para **produzir**: troque `hashlib` por `passlib`/`bcrypt`, use variáveis de ambiente e um banco gerenciado (Postgres, MySQL), etc.
- Para **personalizar** a mensagem, basta alterar a string em `st.success("cadastro cocluido")`.
