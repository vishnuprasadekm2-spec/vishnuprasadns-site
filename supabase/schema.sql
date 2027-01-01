-- Client login for vishnuprasadns.com. Run this once in the Supabase SQL editor.
-- Rule of the whole file: a client sees only rows of their own client; the admin sees and edits everything.

create table if not exists public.clients (
  id uuid primary key default gen_random_uuid(),
  name text not null,
  created_at timestamptz not null default now()
);

create table if not exists public.profiles (
  id uuid primary key references auth.users on delete cascade,
  email text,
  role text not null default 'client' check (role in ('admin', 'client')),
  client_id uuid references public.clients on delete set null,
  created_at timestamptz not null default now()
);

create table if not exists public.items (          -- creatives sent for approval
  id uuid primary key default gen_random_uuid(),
  client_id uuid not null references public.clients on delete cascade,
  title text not null,
  channel text,
  caption text,
  due_date date,
  status text not null default 'pending' check (status in ('pending', 'approved', 'changes', 'published')),
  version int not null default 1,
  file_path text,
  created_at timestamptz not null default now(),
  decided_at timestamptz
);

create table if not exists public.comments (       -- change requests and replies
  id uuid primary key default gen_random_uuid(),
  item_id uuid not null references public.items on delete cascade,
  author uuid references auth.users on delete set null,
  from_admin boolean not null default false,
  body text not null,
  created_at timestamptz not null default now()
);

create table if not exists public.work (           -- what was done each month
  id uuid primary key default gen_random_uuid(),
  client_id uuid not null references public.clients on delete cascade,
  month date not null,
  title text not null,
  detail text,
  status text not null default 'planned' check (status in ('planned', 'in_progress', 'done')),
  created_at timestamptz not null default now()
);

create table if not exists public.invoices (
  id uuid primary key default gen_random_uuid(),
  client_id uuid not null references public.clients on delete cascade,
  number text,
  month date not null,
  description text,
  amount numeric(14, 2) not null,
  currency text not null default 'INR',
  status text not null default 'due' check (status in ('due', 'paid')),
  due_date date,
  paid_on date,
  pay_link text,
  file_path text,
  created_at timestamptz not null default now()
);

-- Who is asking. "security definer" lets these read profiles without tripping its own rules.
create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as
$$ select exists (select 1 from profiles where id = auth.uid() and role = 'admin') $$;

create or replace function public.my_client() returns uuid
language sql stable security definer set search_path = public as
$$ select client_id from profiles where id = auth.uid() $$;

-- Every new sign-in account gets a profile with no client attached; the admin attaches it.
create or replace function public.handle_new_user() returns trigger
language plpgsql security definer set search_path = public as
$$ begin insert into profiles (id, email) values (new.id, new.email) on conflict (id) do nothing; return new; end $$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created after insert on auth.users
for each row execute function public.handle_new_user();

alter table public.clients  enable row level security;
alter table public.profiles enable row level security;
alter table public.items    enable row level security;
alter table public.comments enable row level security;
alter table public.work     enable row level security;
alter table public.invoices enable row level security;

drop policy if exists clients_read on public.clients;
create policy clients_read on public.clients for select to authenticated using (is_admin() or id = my_client());
drop policy if exists clients_admin on public.clients;
create policy clients_admin on public.clients for all to authenticated using (is_admin()) with check (is_admin());

drop policy if exists profiles_read on public.profiles;
create policy profiles_read on public.profiles for select to authenticated using (is_admin() or id = auth.uid());
drop policy if exists profiles_admin on public.profiles;
create policy profiles_admin on public.profiles for update to authenticated using (is_admin()) with check (is_admin());

drop policy if exists items_read on public.items;
create policy items_read on public.items for select to authenticated using (is_admin() or client_id = my_client());
drop policy if exists items_admin on public.items;
create policy items_admin on public.items for all to authenticated using (is_admin()) with check (is_admin());

drop policy if exists comments_read on public.comments;
create policy comments_read on public.comments for select to authenticated
using (is_admin() or exists (select 1 from items i where i.id = item_id and i.client_id = my_client()));
drop policy if exists comments_admin on public.comments;
create policy comments_admin on public.comments for all to authenticated using (is_admin()) with check (is_admin());

drop policy if exists work_read on public.work;
create policy work_read on public.work for select to authenticated using (is_admin() or client_id = my_client());
drop policy if exists work_admin on public.work;
create policy work_admin on public.work for all to authenticated using (is_admin()) with check (is_admin());

drop policy if exists invoices_read on public.invoices;
create policy invoices_read on public.invoices for select to authenticated using (is_admin() or client_id = my_client());
drop policy if exists invoices_admin on public.invoices;
create policy invoices_admin on public.invoices for all to authenticated using (is_admin()) with check (is_admin());

-- The only thing a client can change: approve a waiting creative, or ask for a change with a note.
create or replace function public.decide_item(p_item uuid, p_decision text, p_note text default null) returns void
language plpgsql security definer set search_path = public as
$$
declare it items;
begin
  select * into it from items where id = p_item;
  if it.id is null or not (is_admin() or it.client_id = my_client()) then raise exception 'Not found'; end if;
  if it.status <> 'pending' then raise exception 'This has already been decided'; end if;
  if p_decision not in ('approved', 'changes') then raise exception 'Unknown decision'; end if;
  if p_decision = 'changes' and coalesce(trim(p_note), '') = '' then raise exception 'Please write what you want changed'; end if;
  update items set status = p_decision, decided_at = now() where id = p_item;
  if coalesce(trim(p_note), '') <> '' then
    insert into comments (item_id, author, from_admin, body) values (p_item, auth.uid(), is_admin(), left(trim(p_note), 2000));
  end if;
end $$;

revoke all on function public.decide_item(uuid, text, text) from public, anon;
grant execute on function public.decide_item(uuid, text, text) to authenticated;
grant execute on function public.is_admin() to authenticated;
grant execute on function public.my_client() to authenticated;

-- Private file storage. Files live under "<client id>/..." so the rule can read the owner from the path.
insert into storage.buckets (id, name, public) values ('client-files', 'client-files', false) on conflict (id) do nothing;

drop policy if exists client_files_read on storage.objects;
create policy client_files_read on storage.objects for select to authenticated
using (bucket_id = 'client-files' and (public.is_admin() or (storage.foldername(name))[1] = public.my_client()::text));
drop policy if exists client_files_admin on storage.objects;
create policy client_files_admin on storage.objects for all to authenticated
using (bucket_id = 'client-files' and public.is_admin()) with check (bucket_id = 'client-files' and public.is_admin());

-- Enquiries from the public form. Anyone may add one; only the admin can read them.
create table if not exists public.leads (
  id uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  name text not null check (char_length(name) <= 120),
  company text check (char_length(company) <= 160),
  website text check (char_length(website) <= 200),
  email text not null check (char_length(email) <= 200),
  phone text check (char_length(phone) <= 40),
  currency text check (char_length(currency) <= 10),
  budget text check (char_length(budget) <= 60),
  need text check (char_length(need) <= 80),
  message text check (char_length(message) <= 4000),
  channel text check (char_length(channel) <= 20),
  page text check (char_length(page) <= 200)
);
alter table public.leads enable row level security;
drop policy if exists leads_add on public.leads;
create policy leads_add on public.leads for insert to anon, authenticated with check (true);
drop policy if exists leads_admin on public.leads;
create policy leads_admin on public.leads for select to authenticated using (is_admin());
drop policy if exists leads_admin_delete on public.leads;
create policy leads_admin_delete on public.leads for delete to authenticated using (is_admin());

-- After you create your own login, make yourself the admin (replace the address):
--   update public.profiles set role = 'admin' where email = 'you@example.com';
