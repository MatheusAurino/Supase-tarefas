# Tarefas com Supabase (BaaS) — Python + Flask

Trabalho da disciplina **Tópicos Especiais em Banco de Dados (IFPR)**.

App de lista de tarefas em que **todo o back-end é o Supabase**:
- **Auth** → cadastro e login de usuários
- **Database (PostgreSQL + API REST automática)** → CRUD das tarefas
- **RLS (Row Level Security)** → cada usuário só vê/edita as próprias tarefas, garantido pelo banco

O Flask só monta as telas; não há lógica de banco nem de senha no código.

## Estrutura
```
app.py                     # rotas Flask + chamadas ao Supabase
templates/                 # telas (login e tarefas)
supabase/migrations/       # SQL da tabela + políticas RLS
.env.example               # modelo das variáveis
requirements.txt
```

## Como rodar

### 1. Supabase
**Na nuvem (supabase.com):**
1. Criar um projeto.
2. No **SQL Editor**, executar o conteúdo de `supabase/migrations/20261209000000_tarefas.sql`.
3. Em **Authentication → Sign In / Providers**, desligar **Confirm email**.
4. Em **Connect**, copiar a **Project URL** e a **publishable/anon key**.

**Ou local (precisa de Docker):**
```bash
supabase init
supabase start   # aplica a migration automaticamente e mostra URL + anon key
```

### 2. Python
```bash
python -m venv .supa
# Linux/Mac: source .supa/bin/activate   |   Windows: .supa\Scripts\activate
pip install -r requirements.txt
```

### 3. Variáveis
Copiar `.env.example` para `.env` e preencher:
```
SUPABASE_URL=https://SEU-PROJETO.supabase.co
SUPABASE_KEY=sua_publishable_ou_anon_key
FLASK_SECRET=qualquer-texto
```

### 4. Executar
```bash
python app.py
```
Abrir http://127.0.0.1:5000, cadastrar um usuário e criar tarefas.
