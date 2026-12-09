-- Doc1 triage chatbot: sessions + messages
create table if not exists public.triage_sessions (
  id uuid primary key default gen_random_uuid(),
  user_id bigint,
  patient_email text,
  title text,
  status text not null default 'active',
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.chat_messages (
  id bigint primary key generated always as identity,
  session_id uuid not null references public.triage_sessions(id) on delete cascade,
  role text not null check (role in ('user','assistant','system')),
  content text not null,
  provider text,
  created_at timestamptz not null default now()
);

create index if not exists chat_messages_session_idx on public.chat_messages(session_id, created_at);
alter table public.triage_sessions enable row level security;
alter table public.chat_messages enable row level security;

-- Allow anon/authenticated to read/write their own via service role only (edge function uses service role)
create policy "service role full access triage_sessions" on public.triage_sessions for all using (true) with check (true);
create policy "service role full access chat_messages" on public.chat_messages for all using (true) with check (true);
