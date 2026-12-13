-- Tabela de tarefas: cada linha pertence a um usuário do Supabase Auth
create table if not exists public.tarefas (
  id         bigint generated always as identity primary key,
  user_id    uuid not null default auth.uid() references auth.users (id) on delete cascade,
  titulo     text not null check (char_length(titulo) between 1 and 120),
  concluida  boolean not null default false,
  criada_em  timestamptz not null default now()
);

-- Libera a tabela para usuários logados (a API REST do Supabase usa o papel "authenticated")
grant select, insert, update, delete on public.tarefas to authenticated;

-- Row Level Security: o próprio banco garante que cada usuário só mexe nas suas tarefas
alter table public.tarefas enable row level security;

create policy "ver as proprias tarefas" on public.tarefas
  for select to authenticated using (auth.uid() = user_id);

create policy "criar as proprias tarefas" on public.tarefas
  for insert to authenticated with check (auth.uid() = user_id);

create policy "editar as proprias tarefas" on public.tarefas
  for update to authenticated using (auth.uid() = user_id) with check (auth.uid() = user_id);

create policy "excluir as proprias tarefas" on public.tarefas
  for delete to authenticated using (auth.uid() = user_id);
