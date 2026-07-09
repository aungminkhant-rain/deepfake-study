# Deployment Setup Guide

Follow these steps in order. Total time: **~45 minutes** the first time.

- [Part 1 — Google Cloud project + Service Account](#part-1--google-cloud-project--service-account)
- [Part 2 — Google Sheet](#part-2--google-sheet)
- [Part 3 — GitHub repo](#part-3--github-repo)
- [Part 4 — Streamlit Cloud](#part-4--streamlit-cloud)
- [Part 5 — Testing + Troubleshooting](#part-5--testing--troubleshooting)

---

## Part 1 — Google Cloud project + Service Account

### 1.1 Create a Google Cloud project
1. Go to https://console.cloud.google.com/
2. Sign in with the Google account you want to own the research data.
3. Top-left, click the **project dropdown → NEW PROJECT**.
4. Name it something like `deepfake-study` and click **CREATE**.
5. Wait ~30 seconds for the project to be created, then switch to it (top-left dropdown).

### 1.2 Enable the required APIs
1. Left sidebar → **APIs & Services → Library**.
2. Search **Google Sheets API** → click it → click **ENABLE**.
3. Go back to Library, search **Google Drive API** → **ENABLE**.

### 1.3 Create a Service Account
A service account is a "robot user" your app logs in as.

1. Left sidebar → **APIs & Services → Credentials**.
2. Click **+ CREATE CREDENTIALS → Service account**.
3. Service account name: `deepfake-study-app`. Click **CREATE AND CONTINUE**.
4. Grant this service account access to project: **skip** (click **CONTINUE**).
5. Grant users access: **skip** (click **DONE**).

### 1.4 Download the key file
1. On the Credentials page, click on the service account you just made.
2. Go to the **KEYS** tab.
3. Click **ADD KEY → Create new key → JSON → CREATE**.
4. A JSON file downloads. **Guard this file like a password** — it grants
   full access to any Sheet the service account can read.
5. Also note the service account's **email** — it looks like
   `deepfake-study-app@deepfake-study.iam.gserviceaccount.com`. You'll need it next.

---

## Part 2 — Google Sheet

### 2.1 Create the sheet
1. Go to https://sheets.google.com and create a **Blank** spreadsheet.
2. Name it `deepfake study data`.

### 2.2 Set up tabs
By default there's one tab called `Sheet1`. You need two tabs:

**Rename `Sheet1` to `participants`**, then add these headers in row 1
(one per column, exactly as shown):

```
participant_id | language | started_at | consent_given | age_group | gender | year_of_study | prior_awareness | social_media_hours | encountered_deepfake_before
```

**Add a second tab called `responses`** (click the `+` bottom-left) with these headers:

```
participant_id | phase | video_index | video_file | correct_label | answer_real_or_fake | answer_manip_type | participant_final_answer | binary_correct | type_correct | confidence | timestamp
```

### 2.3 Share the sheet with the service account
1. Click **Share** (top-right).
2. Paste the service account email (from step 1.4).
3. Change permission to **Editor**.
4. **Uncheck** "Notify people" (service accounts can't read email).
5. Click **Share**.

### 2.4 Note the Sheet key
The URL looks like:
```
https://docs.google.com/spreadsheets/d/1a2B3c4D5e6F7g8H9i0J.../edit
```
The long string between `/d/` and `/edit` is the **sheet key**. Copy it — you'll need it later.

---

## Part 3 — GitHub repo

### 3.1 Create the repo
1. Go to https://github.com/new
2. Repository name: `deepfake-study` (or whatever you prefer).
3. **Set to Private** — important, because your video files are covered by the
   FaceForensics++ Terms of Use which restricts redistribution.
4. **Do not** initialise with a README, .gitignore, or license (this repo already has them).
5. Click **Create repository**.

### 3.2 Push the code
On the next page GitHub shows you commands. From your project folder in PowerShell:

```powershell
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/deepfake-study.git
git push -u origin main
```

If you don't have Git installed:
- Download it from https://git-scm.com/download/win
- OR use GitHub Desktop (https://desktop.github.com/) — click "Add existing repository",
  point it at your folder, click "Publish", make sure "Keep this code private" is checked.

### 3.3 Verify secrets are NOT in the repo
Go to your repo on github.com. Confirm that:
- **`data/`** folder is not there
- **`ff_data/`** folder is not there
- **`.streamlit/secrets.toml`** is not there (only `secrets.toml.example` should be)
- No `.json` file anywhere

If you accidentally committed the service account JSON, **immediately** delete
that key in Google Cloud Console and generate a new one.

---

## Part 4 — Streamlit Cloud

### 4.1 Connect Streamlit Cloud to GitHub
1. Go to https://share.streamlit.io/
2. Sign in with GitHub.
3. Grant access to your repos (private repos too).

### 4.2 Create the app
1. Click **Create app → Deploy a public app from GitHub**.
2. Repository: pick `YOUR-USERNAME/deepfake-study`.
3. Branch: `main`.
4. Main file path: `app.py`.
5. App URL: pick something like `gusto-deepfake-study`.
6. Click **Advanced settings**.

### 4.3 Add secrets
In the **Secrets** box, paste this template and fill in the values from your
downloaded service account JSON:

```toml
[gcp_service_account]
type = "service_account"
project_id = "deepfake-study"
private_key_id = "PASTE_FROM_JSON"
private_key = "-----BEGIN PRIVATE KEY-----\nPASTE_FROM_JSON\n-----END PRIVATE KEY-----\n"
client_email = "deepfake-study-app@deepfake-study.iam.gserviceaccount.com"
client_id = "PASTE_FROM_JSON"
auth_uri = "https://accounts.google.com/o/oauth2/auth"
token_uri = "https://oauth2.googleapis.com/token"
auth_provider_x509_cert_url = "https://www.googleapis.com/oauth2/v1/certs"
client_x509_cert_url = "PASTE_FROM_JSON"
universe_domain = "googleapis.com"

[gsheets]
sheet_key = "PASTE_YOUR_SHEET_KEY_HERE"
```

**Important about `private_key`:** in the downloaded JSON, the private key has
literal `\n` characters as line separators. Keep them as `\n` (backslash + n)
inside the TOML string — do not replace with real newlines.

### 4.4 Deploy
Click **Deploy!**. Wait ~2 minutes. You'll get a URL like
`https://gusto-deepfake-study.streamlit.app` that you can share with participants.

---

## Part 5 — Testing + Troubleshooting

### 5.1 Do a full test run
1. Open the deployed URL.
2. Click through all 8 stages using dummy answers.
3. Open your Google Sheet:
   - `participants` tab: should have 1 new row with your dummy demographics
   - `responses` tab: should have 10 new rows (5 pre + 5 post)
4. Delete those test rows before real participants start.

### 5.2 Common errors

**"Cloud storage unavailable (RefreshError)"**
- Your service account key is wrong or corrupted. Regenerate a new one and
  update the Streamlit Cloud secrets.

**"Cloud storage unavailable (SpreadsheetNotFound)"**
- The `sheet_key` in secrets doesn't match the sheet URL.
- OR you forgot to share the sheet with the service account email.

**"Could not save demographics to cloud: [worksheet not found]"**
- Your tab name has a typo. Must be exactly `participants` and `responses`
  (lowercase, no spaces).

**App runs but data doesn't appear in the sheet**
- The service account email might not have Editor permission. Re-share the sheet.

**Videos don't play**
- Confirm `videos/pre/` and `videos/post/` are pushed to GitHub. Check the repo on github.com.
- If your `.gitignore` blocked them accidentally, remove that rule and re-push.

### 5.3 Downloading data for analysis
When your data collection is complete:
1. Open the Google Sheet.
2. `File → Download → Comma Separated Values (.csv)` for each tab.
3. Load into pandas / Excel / SPSS for analysis.

Or in Python:

```python
import pandas as pd
p = pd.read_csv("participants.csv")
r = pd.read_csv("responses.csv")

# Score summary per participant
scores = r.groupby(["participant_id", "phase"])["binary_correct"].sum().unstack()
scores["improvement"] = scores["post"] - scores["pre"]
print(scores.describe())
```
