# Deepfake Awareness Study — Streamlit App

**Unit 16 Computing Research Project — GUSTO College**
Aung Min Khant (TJ05666)

A web-based data collection tool for the primary research phase of an investigation
into cybersecurity awareness of deepfake fraud among GUSTO computing students.

---

## Study Flow

1. **Welcome** — brief intro
2. **Consent** — participant reads info and ticks the consent box
3. **Demographics** — 6 short background questions
4. **Pre-test** — 5 videos, each requires: Real/Manipulated + (if manipulated) type + confidence
5. **Training** — educational intervention on manipulation techniques and social engineering
6. **Post-test** — 5 different videos, same format as pre-test
7. **Done** — participant sees their scores; researcher has the JSON

---

## Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Add your videos (see next section)

# 3. Run the app
streamlit run app.py
```

The app opens at `http://localhost:8501` by default.

---

## Folder Layout

```
deepfake_study/
├── app.py               # main Streamlit app
├── requirements.txt
├── README.md
├── videos/
│   ├── pre/             # 5 pre-test videos go here
│   │   ├── 01_original.mp4
│   │   ├── 02_deepfakes.mp4
│   │   ├── 03_faceswap.mp4
│   │   ├── 04_face2face.mp4
│   │   └── 05_neuraltextures.mp4
│   └── post/            # 5 post-test videos go here (different source clips)
│       ├── 01_original.mp4
│       ├── 02_deepfakes.mp4
│       ├── 03_faceswap.mp4
│       ├── 04_face2face.mp4
│       └── 05_neuraltextures.mp4
└── data/                # participant JSON files land here (one per participant)
    └── <participant_id>.json
```

### Filename convention

`NN_label.mp4` — the `label` part determines the correct answer. Recognised labels:

| Filename ending    | Correct answer  |
|--------------------|-----------------|
| `_original.mp4`    | Original        |
| `_deepfakes.mp4`   | Deepfakes       |
| `_faceswap.mp4`    | FaceSwap        |
| `_face2face.mp4`   | Face2Face       |
| `_neuraltextures.mp4` | NeuralTextures |

The `NN` prefix (e.g. `01_`, `02_`) controls the display order in the test. Randomise
the mapping per test to avoid pattern-learning (e.g. put original as `03_` in pre and
`05_` in post).

### Recommended video prep

Trim each clip to 8–10 seconds using ffmpeg:
```bash
ffmpeg -i input.mp4 -t 10 -c:v libx264 -crf 23 -an output.mp4
```
The `-an` strips audio (FaceForensics++ clips have none anyway).

---

## Data Output

Each participant's answers are saved to `data/<participant_id>.json`. Example:

```json
{
  "participant_id": "3f7a1c2b",
  "started_at": "2026-07-10T14:23:01",
  "saved_at": "2026-07-10T14:38:12",
  "consent_given": true,
  "demographics": {
    "age_group": "20–22",
    "gender": "Male",
    "year_of_study": "HND Year 2",
    "prior_awareness": "Somewhat familiar",
    "social_media_hours": "3–4",
    "encountered_deepfake_before": "Yes"
  },
  "pre_test_responses": [
    {
      "video_index": 0,
      "video_file": "01_original.mp4",
      "correct_label": "Original",
      "answer_real_or_fake": "Real",
      "answer_manip_type": null,
      "participant_final_answer": "Original",
      "binary_correct": true,
      "type_correct": true,
      "confidence": 4,
      "timestamp": "2026-07-10T14:26:33"
    }
    /* ... 4 more ... */
  ],
  "post_test_responses": [ /* same shape */ ]
}
```

### Two scoring axes recorded per video

- **`binary_correct`** — Did they correctly say Real vs Manipulated? *This is your primary DV for the hypothesis test.*
- **`type_correct`** — Did they correctly identify the specific manipulation technique? *Secondary DV — measures training-specific technical skill.*

---

## Running a Session

1. Start the app: `streamlit run app.py`
2. Hand the laptop to the participant.
3. When done, note the participant ID shown on the final screen.
4. Click **Reset session** in the sidebar for the next participant.
5. The JSON file for that participant is already saved in `data/`.

---

## Next Steps (not in this skeleton)

- `analysis.py` — aggregate all JSON files into a DataFrame, run paired t-test / Wilcoxon on binary scores, generate charts
- Semi-structured interview guide
- Participant Information Sheet (printable version of the consent screen)
