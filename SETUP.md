# Deployment Setup Guide

Follow these steps in order. Total time: **~30 minutes** the first time.

- [Part 1 — Supabase project + tables](#part-1--supabase-project--tables)
- [Part 2 — Streamlit Cloud](#part-2--streamlit-cloud)
- [Part 3 — Testing + Troubleshooting](#part-3--testing--troubleshooting)

---

## Part 1 — Supabase project + tables

### 1.1 Create a Supabase project
1. Go to https://supabase.com/ → **Start your project** → sign in with GitHub.
2. Click **New project**.
3. Fill in:
   - **Name:** `deepfake-study`
   - **Database password:** generate a strong one and save it somewhere (you won't need it often but you can't recover it).
   - **Region:** pick the one closest to you (Singapore for Myanmar).
4. Click **Create new project**. Wait ~2 minutes for provisioning.

### 1.2 Create the tables
1. Left sidebar → **SQL Editor** → click **+ New query**.
2. Paste this whole SQL block and click **Run**:

```sql
create table participants (
    id bigserial primary key,
    participant_id text unique not null,
    language text,
    started_at timestamptz,
    consent_given boolean,
    age_group text,
    gender text,
    year_of_study text,
    prior_awareness text,
    social_media_hours text,
    encountered_deepfake_before text,
    created_at timestamptz default now()
);

create table responses (
    id bigserial primary key,
    participant_id text not null,
    phase text not null,
    video_index int,
    video_file text,
    correct_label text,
    answer_real_or_fake text,
    answer_manip_type text,
    participant_final_answer text,
    binary_correct boolean,
    type_correct boolean,
    confidence int,
    timestamp timestamptz,
    created_at timestamptz default now()
);

create index on responses (participant_id);
create index on responses (phase);
```

3. You should see **Success. No rows returned**. If you refresh and go to **Table Editor** (left sidebar), you'll see the two new tables.

### 1.3 Grab your API credentials
1. Left sidebar → **Project Settings** (the gear icon at the bottom).
2. Click **API**.
3. Copy two things:
   - **Project URL** — looks like `https://abcdefghijklmnop.supabase.co`
   - **service_role** key (**not** the anon key) — long string starting with `eyJ...`. Click the eye icon to reveal, then copy.

The service_role key is powerful — it bypasses row-level security. Keep it secret. You'll only paste it into Streamlit Cloud secrets (server-side, never exposed to browsers).

---

## Part 2 — Streamlit Cloud

### 2.1 Push the updated code
Make sure the latest code is on GitHub:

```powershell
cd deepfake_study
git add .
git commit -m "Switch to Supabase backend"
git push
```

### 2.2 Deploy (or redeploy)

**If you're deploying for the first time:**
1. Go to https://share.streamlit.io/ → **Create app** → **Deploy a public app from GitHub**.
2. Repository: `aungminkhant-rain/deepfake-study` (shorthand — not the SSH URL).
3. Branch: `main`.
4. Main file path: `app.py`.
5. App URL: `gusto-deepfake-study` (or your preferred subdomain).
6. Click **Advanced settings**.

**If you already deployed the Google Sheets version:**
1. Go to your app's Streamlit Cloud dashboard.
2. Click the ⋮ menu → **Settings** → **Secrets**.

### 2.3 Add secrets
In the **Secrets** box, paste this and fill in the two values from Part 1.3:

```toml
[supabase]
url = "https://YOUR-PROJECT-ID.supabase.co"
key = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

Click **Save**. If deploying, click **Deploy!**.

Streamlit Cloud will restart the app with the new secrets in ~30 seconds.

---

## Part 3 — Testing + Troubleshooting

### 3.1 Do a full test run
1. Open the deployed URL.
2. Click through all 8 stages with dummy answers.
3. Open your Supabase dashboard → **Table Editor** → check:
   - `participants` table has 1 new row
   - `responses` table has 10 new rows (5 pre + 5 post)
4. Delete those test rows before real participants start. (Select rows → trash icon.)

### 3.2 Downloading data for analysis
When collection is complete:
1. Supabase dashboard → **Table Editor** → open a table → click **Export** → **CSV**.
2. Repeat for the other table.

Or in Python (recommended, uses the same SDK):

```python
from supabase import create_client
sb = create_client("YOUR_URL", "YOUR_SERVICE_ROLE_KEY")

participants = sb.table("participants").select("*").execute().data
responses    = sb.table("responses").select("*").execute().data

import pandas as pd
p = pd.DataFrame(participants)
r = pd.DataFrame(responses)

# Score summary per participant
scores = r.groupby(["participant_id", "phase"])["binary_correct"].sum().unstack()
scores["improvement"] = scores["post"] - scores["pre"]
print(scores.describe())
```

### 3.3 Common errors

**"Cloud storage unavailable (APIError)"**
- Check the `url` and `key` in Streamlit Cloud secrets exactly match Supabase → Settings → API.
- Make sure you copied the **service_role** key, not the **anon** key.

**"Could not save demographics: relation 'participants' does not exist"**
- The SQL to create tables didn't run successfully. Re-run Part 1.2.

**"Could not save demographics: duplicate key value violates unique constraint"**
- A participant with this ID already exists (only happens if they click "Reset session" mid-study and start again). Not a real problem in production.

**App runs but data doesn't appear in tables**
- Check the Supabase dashboard → **Logs** → **API logs**. You'll see the actual insert request and any error.
