# Deepfake Awareness Study

**Unit 16 Computing Research Project — GUSTO College**
Aung Min Khant (TJ05666)

A bilingual (English / Burmese) web-based data collection tool for the primary
research phase of an investigation into cybersecurity awareness of deepfake
fraud among GUSTO computing students.

Built with Streamlit, backed by Supabase.

## Study flow

1. **Language** — participant chooses English or Burmese
2. **Welcome** — intro
3. **Consent** — informed consent checkbox
4. **Demographics** — 6 background questions (all required; "Prefer not to say" available)
5. **Pre-test** — 5 videos, real/fake + manipulation type + confidence
6. **Training** — educational module on manipulation techniques and social engineering
7. **Post-test** — 5 different videos, same format
8. **Done** — participant sees their scores; data lands in Supabase

## Repo structure

```
.
├── app.py                       # main Streamlit app
├── requirements.txt
├── organize_videos.py           # helper for setting up video files (run once)
├── .gitignore
├── .streamlit/
│   └── secrets.toml.example     # template — copy to secrets.toml locally, fill in
├── videos/
│   ├── pre/                     # 5 pre-test videos
│   └── post/                    # 5 post-test videos
└── SETUP.md                     # step-by-step deployment guide
```

## Running locally

```bash
pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# edit .streamlit/secrets.toml with real Supabase credentials
streamlit run app.py
```

The app opens at `http://localhost:8501`. If you don't configure secrets, the app
still runs but only writes to local `data/*.json` (useful for testing).

## Deploying to Streamlit Cloud

See **[SETUP.md](SETUP.md)** for the full step-by-step guide covering:
- Supabase project + table creation
- Streamlit Cloud deployment
- Adding secrets

## Data storage

Two Supabase (PostgreSQL) tables:

**`participants`** (one row per participant, written after demographics):

| participant_id | language | started_at | consent_given | age_group | gender | year_of_study | prior_awareness | social_media_hours | encountered_deepfake_before |
|---|---|---|---|---|---|---|---|---|---|

**`responses`** (one row per video answer):

| participant_id | phase | video_index | video_file | correct_label | answer_real_or_fake | answer_manip_type | participant_final_answer | binary_correct | type_correct | confidence | timestamp |
|---|---|---|---|---|---|---|---|---|---|---|---|

`phase` is `pre` or `post`.

## Ethics

Research approved under Unit 16 CRP ethics form. Data is anonymised (8-character
UUID participant ID, no PII collected). Only the researcher has access to the
Supabase database.
