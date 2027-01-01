# vishnuprasadns.com (v2)

Freelance performance marketing site with a client login.

- `python3 build.py` rebuilds every public page. All facts and figures live in `build.py`.
- `assets/portal.js` is the client login. It needs a Supabase project: run `supabase/schema.sql`
  in the Supabase SQL editor, then put the project address and public key in `assets/portal-config.js`.
- `/client/#demo` shows the client login with invented sample data and needs no account.
- The previous site is kept at the tag `backup-2027-01-01-personal-hub`.
