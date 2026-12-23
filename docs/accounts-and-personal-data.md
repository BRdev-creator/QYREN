# QYREN Accounts and Personal Data

## Product behavior

QYREN is a multi-user application. Each account must have its own profile, conversations, messages, and user-controlled memories. One user must never be able to read or modify another user's private records.

## Selected foundation

- Supabase Auth for sign-up, sign-in, sign-out, and password recovery.
- Supabase PostgreSQL for profiles, conversations, messages, and memories.
- PostgreSQL Row Level Security (RLS) to enforce ownership in the database.

Supabase Auth owns credentials and identity. QYREN's public profile table stores only app-specific profile fields. Do not store passwords in QYREN tables.

## Data model

| Table | Purpose | Owner |
|---|---|---|
| profiles | Display name and avatar reference | Auth user ID |
| conversations | A user's chat threads | user_id |
| messages | Messages belonging to a conversation | Parent conversation owner |
| memories | Explicit, user-controlled memory entries | user_id |

The SQL migration is at `supabase/migrations/202612230001_user_data.sql`.

## Database isolation

The migration:
- Creates a profile row when a Supabase Auth user is created.
- Enables RLS on all four tables.
- Revokes broad default table privileges and grants only required operations.
- Adds owner-scoped policies for profile, conversation, message, and memory operations.
- Cascades account deletion to the user's profile and owned conversations/memories; conversation deletion cascades to its messages.

The migration is committed to GitHub but has NOT been applied to a live Supabase project or tested against one.

## Required setup

1. Create a Supabase project for QYREN.
2. Open its SQL Editor and apply the migration file.
3. In the project API settings, copy the project URL and publishable/anon key.
4. Configure the frontend environment with the project URL and publishable key. These are public client configuration values; they are not substitutes for RLS.
5. Keep any Supabase secret/service-role key server-side only. Never add it to Vite variables or frontend code.
6. Configure allowed redirect URLs for local development and the production QYREN website.
7. Test with two separate accounts and verify that neither account can access the other's records.

Do not send passwords, verification codes, access tokens, or secret/service-role keys in chat.

## Frontend implementation plan

- Add a dedicated sign-up / sign-in / password-reset experience.
- Restore and refresh authenticated sessions safely with the Supabase client.
- Show the chat interface only after a valid session is available.
- Add account menu and sign-out.
- Save each chat under the authenticated user's ID.
- Add profile settings and memory controls.
- Provide account/data deletion and export behavior before public launch.

## Backend integration requirement

The FastAPI chat endpoint must also verify the signed-in user's Supabase access token before spending NVIDIA inference resources. Do not treat a user ID sent in JSON as authentication. The backend must validate token issuer, audience, signature, and expiry, and must never expose the NVIDIA key.

## Privacy principles

Collect only the profile information QYREN needs. Do not automatically turn every conversation into a memory. Users must be able to inspect, edit, and delete memory entries. Document retention and deletion behavior before public launch.
