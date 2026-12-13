# Tarefas com Supabase

Trabalho de Tópicos Especiais em Banco de Dados - IFPR
Aluno: Matheus Aurino

Lista de tarefas em Python (Flask) usando o Supabase como BaaS. O Supabase cuida do login (Auth), do banco (PostgreSQL) e da segurança com RLS, assim cada usuário só vê as próprias tarefas.

## Como rodar

1. Criar um projeto no supabase.com
2. No SQL Editor, rodar o arquivo `supabase/migrations/20261209000000_tarefas.sql`
3. Em Authentication > Sign In / Providers, desligar o "Confirm email"
4. Copiar o `.env.example` para `.env` e colocar a URL e a chave do projeto (botão Connect)
5. Instalar e rodar:

```
pip install -r requirements.txt
python app.py
```

Abrir http://127.0.0.1:5000
