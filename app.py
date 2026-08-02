"""
Deepfake Awareness Study — Streamlit App (New 4-Section Design with Supabase)
GUSTO College | Unit 16 Computing Research Project
Author: Aung Min Khant (TJ05666)

Study flow: Language → Welcome → Consent → Section 1 (Demographics) 
            → Section 2 (Awareness Survey) → Section 3 (Training) 
            → Section 4 (Video Test) → Done

Run with:  streamlit run app.py
"""

import streamlit as st
import json
import uuid
from datetime import datetime
from pathlib import Path

# ============================================================
# CONFIG & STAGES
# ============================================================
DATA_DIR = Path("data")
VIDEOS_DIR = Path("videos")
DATA_DIR.mkdir(exist_ok=True)

STAGES = ["language", "welcome", "consent", "demographics",
          "survey", "training", "video_test", "done"]

LABEL_MAP = {
    "original":       "Original",
    "deepfakes":      "Deepfakes",
    "faceswap":       "FaceSwap",
    "face2face":      "Face2Face",
    "neuraltextures": "NeuralTextures",
}

# ============================================================
# TRANSLATIONS (English / Burmese)
# ============================================================
LANG = {
    "en": {
        "lang_title": "How would you like to answer?",
        "lang_english": "English",
        "lang_burmese": "မြန်မာ (Burmese)",
        "welcome_title": "🎭 Deepfake Awareness Study",
        "welcome_body": (
            "Welcome, and thank you for taking part in this research.\n\n"
            "**Study Structure (about 12–15 minutes):**\n"
            "1. **Section 1:** Demographics & Background\n"
            "2. **Section 2:** Baseline Awareness Survey (10 questions)\n"
            "3. **Section 3:** Educational Training Module\n"
            "4. **Section 4:** Final Practical Video Detection Test (5 clips)\n\n"
            "Your responses are anonymous and stored securely for academic analysis."
        ),
        "welcome_pid_label": "Your anonymous participant ID:",
        "begin_button": "Begin Study",
        "consent_title": "Informed Consent",
        "consent_body": (
            "- This research is part of **Unit 16 Computing Research Project** at GUSTO College.\n"
            "- Participation is voluntary and you may withdraw at any time.\n"
            "- Responses are completely anonymised.\n"
            "- Data will be used strictly for academic evaluation under GUSTO's Ethics Policy."
        ),
        "consent_checkbox": "I consent to participate in this study.",
        "continue_button": "Continue →",
        "please_answer_all": "Please answer all questions to continue.",
        "select_placeholder": "Choose an option",

        # Section 1
        "sec1_title": "Section 1: Demographics & Background",
        "demo_age": "Age group",
        "demo_gender": "Gender",
        "demo_year": "Year of study at GUSTO",
        "demo_social": "Daily social media usage (hours/day)",
        "demo_prior": "Have you heard of deepfakes before today?",
        "demo_encountered": "Have you ever encountered a deepfake in daily life?",

        # Options
        "opt_prefer_not_to_say": "Prefer not to say",
        "opt_under_18": "Under 18",
        "opt_18_21": "18–21",
        "opt_22_plus": "22 and above",
        "opt_male": "Male",
        "opt_female": "Female",
        "opt_year_1": "HNC (Level 4)",
        "opt_year_2": "HND Year 1 (Level 5)",
        "opt_year_3": "HND Year 2 (Level 5)",
        "opt_less_2": "Less than 2 hours",
        "opt_2_4": "2–4 hours",
        "opt_5_6": "5–6 hours",
        "opt_6_plus": "More than 6 hours",
        "opt_yes": "Yes",
        "opt_no": "No",
        "opt_unsure": "Unsure / Not sure",

        # Section 2
        "sec2_title": "Section 2: Baseline Awareness Survey",
        "sec2_quant_head": "Part A: Self-Perception (Rate 1 to 5)",
        "s2_q1": "How confident are you that you could spot a deepfake video?",
        "s2_q2": "How serious do you think the deepfake threat is to cybersecurity?",
        "s2_q3": "How well do you understand how deepfakes are created?",
        "s2_q4": "How likely do you think it is that you could be scammed by a deepfake?",
        "s2_q5": "How aware are you of tools or methods to detect deepfakes?",

        "sec2_qual_head": "Part B: General Awareness & Knowledge",
        "s2_q6": "Have you received any training on deepfake awareness?",
        "s2_q7": "Where did you first hear about deepfakes?",
        "s2_q8": "Which manipulation type do you think is most dangerous?",
        "s2_q9": "Would you report a suspected deepfake if you encountered one?",
        "s2_q10": "Does your college curriculum cover deepfake threats?",

        # Section 3 Training
        "sec3_title": "Section 3: Awareness Training Module",
        "training_next_button": "Next Page →",
        "training_finish_button": "I have completed reading — Proceed to Section 4 Test",
        "training_page_1_caption": "Page {page} of {total} — What is a deepfake?",
        "training_page_1_body": """
### What is a Deepfake?
A **deepfake** is synthetic media (video, image, or audio) generated by AI.

Common creation techniques:
- **Generative Adversarial Networks (GANs):** Two neural networks compete — one creates fakes, the other detects them — until fakes become indistinguishable from reality.
- **Diffusion Models:** AI builds media by gradually removing noise from random pixels.
""",
        "training_page_2_caption": "Page {page} of {total} — The 4 Manipulation Types",
        "training_page_2_body": """
### The 4 Facial Manipulation Types (FaceForensics++)

1. **Deepfakes:** Full facial replacement using deep neural networks.
   * *Clues:* Edge artifacts around hair/face, unnatural eye blinking, inconsistent skin texture.

2. **FaceSwap:** Replacing a face using 3D graphics model transfers.
   * *Clues:* Frozen expressions, misaligned boundary lines, lighting mismatch between head and neck.

3. **Face2Face:** Re-enacting and driving a person's facial expressions in real time.
   * *Clues:* Mouth movements slightly desynchronized from audio, unnatural lip jitter.

4. **NeuralTextures:** Modifying mainly the mouth region using neural rendering.
   * *Clues:* Teeth flickering or blurring, unnatural mouth interior.
""",
        "training_page_3_caption": "Page {page} of {total} — Social Engineering Tactics",
        "training_page_3_body": """
### Social Engineering Tactics Used in Scams

Deepfake scams succeed by exploiting human vulnerabilities, not just technology:
* **Authority Bias:** Impersonating CEOs or college principals requesting urgent money transfers.
* **Artificial Urgency:** Creating fake emergencies ("Act within 10 mins!") to disable critical thinking.
* **Emotional Manipulation:** Cloned voices mimicking family members claiming to be in trouble.
""",
        "training_page_4_caption": "Page {page} of {total} — How to Protect Yourself",
        "training_page_4_body": """
### Practical Detection & Defense Habits

1. **Verify via Second Channel:** Hang up and call back on a verified direct number.
2. **Slow Down:** Emergency requests are usually traps.
3. **Check Visual Artifacts:** Look for blinking anomalies, lip-sync glitches, and edge blurring.
4. **Use Family Secret Words:** Set a passphrase with close contacts.
5. **Report Suspicious Media:** Notify IT support or platform administrators.
""",

        # Section 4 Test
        "sec4_title": "Section 4: Final Video Detection Test",
        "video_progress": "Video Clip {i} of {n}",
        "q_real_or_fake": "Is this video Real or Manipulated?",
        "opt_real": "Real",
        "opt_manipulated": "Manipulated",
        "q_manip_type": "If manipulated, which technique was used?",
        "q_confidence": "Confidence level (1 = Low, 5 = High)",
        "submit_video_button": "Submit Answer & Next Video",
        "no_videos_error": "No test videos found in `videos/test/`. Please add 5 MP4 clips.",

        # Done
        "done_title": "Study Completed! 🎉",
        "done_body": "Thank you for completing the Deepfake Awareness Study.",
        "score_binary": "Detection Accuracy (Real vs Fake)",
        "score_type": "Technique Identification Accuracy",
        "done_pid": "Participant ID:",

        "sidebar_session": "Session Controls",
        "sidebar_stage": "Stage:",
        "sidebar_pid": "Participant:",
        "sidebar_reset": "Reset Session",
    },

    "my": {
        "lang_title": "ဘယ်ဘာသာစကားဖြင့် ဖြေဆိုလိုပါသနည်း။",
        "lang_english": "English",
        "lang_burmese": "မြန်မာ (Burmese)",
        "welcome_title": "🎭 Deepfake အသိပညာပေး လေ့လာမှုစစ်တမ်း",
        "welcome_body": (
            "မင်္ဂလာပါ။ ဤသုတေသနပရောဂျက်တွင် ပါဝင်ပေးသည့်အတွက် ကျေးဇူးတင်ပါသည်။\n\n"
            "**စစ်တမ်းအစီအစဉ် (၁၂ မိနစ် - ၁၅ မိနစ်ခန့်):**\n"
            "1. **Section 1:** နောက်ခံမေးခွန်းများ (Demographics)\n"
            "2. **Section 2:** အသိပညာအဆင့် စစ်ဆေးသည့် မေးခွန်း ၁၀ ခု (Awareness Survey)\n"
            "3. **Section 3:** Deepfake အကြောင်း လေ့လာမှုသင်ခန်းစာ (Training)\n"
            "4. **Section 4:** လက်တွေ့ ဗီဒီယိုခွဲခြားစစ်ဆေးမှု ၅ ခု (Final Video Test)\n\n"
            "ဖြေဆိုချက်များကို အမည်မဖော်ဘဲ လျှို့ဝှက်စွာ သိမ်းဆည်းထားမည် ဖြစ်ပါသည်။"
        ),
        "welcome_pid_label": "သင်၏ Anonymous Participant ID:",
        "begin_button": "စတင်မည်",
        "consent_title": "သုတေသနတွင် ပါဝင်ရန် သဘောတူညီချက်",
        "consent_body": (
            "- ဤသုတေသနသည် GUSTO College ၏ **Unit 16 Computing Research Project** အတွက် ပြုလုပ်ခြင်းဖြစ်သည်။\n"
            "- စစ်တမ်းတွင် ပါဝင်ခြင်းသည် မိမိသဘောဆန္ဒအလျောက်သာ ဖြစ်ပြီး မည်သည့်အချိန်မဆို ရပ်ဆိုင်းနိုင်သည်။\n"
            "- ဖြေဆိုချက်အားလုံးကို အမည်မဖော်ဘဲ လျှို့ဝှက်သိမ်းဆည်းမည်။\n"
            "- အချက်အလက်များကို ပညာရေးသုတေသနအတွက်သာ အသုံးပြုမည်။"
        ),
        "consent_checkbox": "ဤသုတေသနတွင် ပါဝင်ရန် သဘောတူပါသည်။",
        "continue_button": "ရှေ့ဆက်မည် →",
        "please_answer_all": "ဆက်လက်ဆောင်ရွက်ရန် မေးခွန်းအားလုံးကို ဖြေဆိုပေးပါ။",
        "select_placeholder": "ရွေးချယ်ပါ",

        # Section 1
        "sec1_title": "Section 1: နောက်ခံမေးခွန်းများ (Demographics)",
        "demo_age": "အသက်အုပ်စု",
        "demo_gender": "ကျား/မ သဘာဝ",
        "demo_year": "GUSTO တွင် လက်ရှိတက်ရောက်နေသည့် ပညာသင်နှစ်",
        "demo_social": "တစ်နေ့လျှင် Social Media သုံးစွဲချိန် (နာရီ)",
        "demo_prior": "ယနေ့မတိုင်မီ Deepfake အကြောင်း ကြားဖူးခြင်း ရှိပါသလား။",
        "demo_encountered": "လက်တွေ့တွင် Deepfake ဟု သံသယရှိရသော အကြောင်းအရာများ ကြုံဖူးပါသလား။",

        # Options
        "opt_prefer_not_to_say": "မဖြေဆိုလိုပါ",
        "opt_under_18": "၁၈ နှစ်အောက်",
        "opt_18_21": "၁၈ နှစ်မှ ၂၁ နှစ်ကြား",
        "opt_22_plus": "၂၂ နှစ်နှင့်အထက်",
        "opt_male": "ကျား",
        "opt_female": "မ",
        "opt_year_1": "HNC (Level 4)",
        "opt_year_2": "HND Year 1 (Level 5)",
        "opt_year_3": "HND Year 2 (Level 5)",
        "opt_less_2": "၂ နာရီအောက်",
        "opt_2_4": "၂ နာရီမှ ၄ နာရီကြား",
        "opt_5_6": "၅ နာရီမှ ၆ နာရီကြား",
        "opt_6_plus": "၆ နာရီထက်ပိုသည်",
        "opt_yes": "ကြုံဖူးပါသည် / ကြားဖူးပါသည်",
        "opt_no": "မကြုံဖူးပါ / မကြားဖူးပါ",
        "opt_unsure": "မသေချာပါ",

        # Section 2
        "sec2_title": "Section 2: အသိပညာအဆင့် စစ်ဆေးသည့် စစ်တမ်း",
        "sec2_quant_head": "Part A: မိမိကိုယ်ကို အကဲဖြတ်မှု (Rate 1 to 5)",
        "s2_q1": "Deepfake ဗီဒီယိုတစ်ခုကို ခွဲခြားနိုင်ရန် မိမိကိုယ်ကို မည်မျှ ယုံကြည်မှုရှိပါသလဲ။",
        "s2_q2": "Deepfake ခြိမ်းခြောက်မှုသည် Cybersecurity အတွက် မည်မျှ စိုးရိမ်ဖွယ်ရှိသည်ဟု ထင်ပါသလဲ။",
        "s2_q3": "Deepfake များကို မည်သို့ ဖန်တီးထားကြောင်း မည်မျှ နားလည်ပါသလဲ။",
        "s2_q4": "Deepfake လိမ်လည်မှုတစ်ခုခုဖြင့် လှည့်စားခံရနိုင်ခြေ မည်မျှရှိသည်ဟု ထင်ပါသလဲ။",
        "s2_q5": "Deepfake ခွဲခြားသည့် Tool များနှင့် နည်းလမ်းများအကြောင်း မည်မျှ သိရှိပါသလဲ။",

        "sec2_qual_head": "Part B: အထွေထွေ အသိပညာ မေးခွန်းများ",
        "s2_q6": "Deepfake အသိပညာပေး သင်တန်း သို့မဟုတ် လမ်းညွှန်မှုများ ရရှိဖူးပါသလား။",
        "s2_q7": "Deepfake အကြောင်းကို စတင် ကြားသိခဲ့ရသည့် အဓိက လမ်းကြောင်းမှာ မည်သည့်အရာလဲ။",
        "s2_q8": "မည်သည့် Deepfake အမျိုးအစားသည် အန္တရာယ်အရှိဆုံးဟု ထင်ပါသလဲ။",
        "s2_q9": "Deepfake အတုဟု သံသယရှိပါက သတင်းပို့/တိုင်ကြားမည် ထင်ပါသလား။",
        "s2_q10": "ကျောင်း၏ သင်ရိုးညွှန်းတမ်းတွင် Deepfake အန္တရာယ်အကြောင်း ထည့်သွင်းသင်ကြားပါသလား။",

        # Section 3
        "sec3_title": "Section 3: Deepfake အသိပညာပေး သင်ခန်းစာ",
        "training_next_button": "နောက်တစ်မျက်နှာ →",
        "training_finish_button": "ဖတ်ရှုပြီးပါပြီ — Section 4 ဗီဒီယိုစမ်းသပ်မှုသို့ သွားမည်",
        "training_page_1_caption": "စာမျက်နှာ {page} / {total} — Deepfake ဆိုသည်မှာ",
        "training_page_1_body": """
### Deepfake ဆိုသည်မှာ အဘယ်နည်း
Deepfake ဆိုသည်မှာ AI နည်းပညာဖြင့် ဖန်တီးထားသော ဗီဒီယို၊ ဓာတ်ပုံ သို့မဟုတ် အသံ (Synthetic Media) ဖြစ်ပါသည်။
""",
        "training_page_2_caption": "စာမျက်နှာ {page} / {total} — ပြုပြင်နည်း ၄ မျိုး",
        "training_page_2_body": """
### မျက်နှာ ပြုပြင်နည်း ၄ မျိုး (FaceForensics++)
1. **Deepfakes:** မျက်နှာတစ်ခုလုံးကို AI ဖြင့် အစားထိုးခြင်း။
2. **FaceSwap:** 3D Graphics ဖြင့် မျက်နှာအစားထိုးခြင်း။
3. **Face2Face:** မျက်နှာအမူအရာကို ပြောင်းလဲခြင်း။
4. **NeuralTextures:** ပါးစပ်ဒေသကို အဓိက ပြောင်းလဲခြင်း။
""",
        "training_page_3_caption": "စာမျက်နှာ {page} / {total} — လှည့်စားသည့် နည်းလမ်းများ",
        "training_page_3_body": """
### စိတ်ပညာဆိုင်ရာ လှည့်ကွက်များ
* **Authority Bias:** ရာထူးကြီးသူများအသွင် ဟန်ဆောင်၍ အရေးပေါ် ငွေတောင်းခြင်း။
* **Artificial Urgency:** "ချက်ချင်းမလုပ်ပါက ဒုက္ခရောက်မည်" ဟု ခြိမ်းခြောက်ခြင်း။
* **Emotional Manipulation:** မိသားစုဝင် အသံတုဖြင့် အရေးပေါ် ငွေတောင်းခြင်း။
""",
        "training_page_4_caption": "စာမျက်နှာ {page} / {total} — လက်တွေ့ ကာကွယ်ရေး",
        "training_page_4_body": """
### လက်တွေ့ ကာကွယ်ရေး နည်းလမ်းများ
1. **ဒုတိယ လမ်းကြောင်းမှ အတည်ပြုပါ:** သိပြီးသား ဖုန်းနံပါတ်သို့ ပြန်ခေါ်ပါ။
2. **လောမကြီးပါနှင့်:** အရေးပေါ်တောင်းဆိုမှုတိုင်းကို သံသယဝင်ပါ။
3. **အမြင်အာရုံ လက္ခဏာများ စစ်ဆေးပါ:** မျက်တောင်ခတ်ပုံနှင့် မျက်နှာအနားစွန်းများကို ကြည့်ပါ။
4. **မိသားစု လျှို့ဝှက်စကားလုံး ထားပါ:** အရေးပေါ် ငွေတောင်းပါက Code word မေးပါ။
""",

        # Section 4
        "sec4_title": "Section 4: လက်တွေ့ ဗီဒီယို ခွဲခြားစစ်ဆေးမှု",
        "video_progress": "ဗီဒီယို စစ်ဆေးမှု - {i} / {n}",
        "q_real_or_fake": "ဤဗီဒီယိုသည် အစစ် (Real) လား၊ အတု (Manipulated) လား။",
        "opt_real": "အစစ် (Real)",
        "opt_manipulated": "အတု (Manipulated)",
        "q_manip_type": "အတုဖြစ်ပါက မည်သည့် နည်းပညာကို သုံးထားသည်ဟု ထင်ပါသလဲ။",
        "q_confidence": "မိမိဖြေဆိုချက်အပေါ် ယုံကြည်မှုအဆင့် (၁ = နည်း၊ ၅ = များ)",
        "submit_video_button": "အဖြေတင်သွင်းပြီး အောက်ပါဗီဒီယိုသို့ သွားမည်",
        "no_videos_error": "`videos/test/` ထဲတွင် စစ်ဆေးမည့် ဗီဒီယို မရှိပါ။ MP4 ဗီဒီယို ၅ ခု ထည့်ပေးပါ။",

        # Done
        "done_title": "စစ်တမ်း ပြီးဆုံးပါပြီ။ 🎉",
        "done_body": "သုတေသနတွင် ပါဝင်ပေးသည့်အတွက် ကျေးဇူးအထူးတင်ရှိပါသည်။",
        "score_binary": "အစစ်/အတု မှန်ကန်စွာ ခွဲခြားနိုင်မှု",
        "score_type": "နည်းပညာအမျိုးအစား မှန်ကန်စွာ ခွဲခြားနိုင်မှု",
        "done_pid": "Participant ID:",

        "sidebar_session": "Session ထိန်းချုပ်မှု",
        "sidebar_stage": "အဆင့်:",
        "sidebar_pid": "Participant ID:",
        "sidebar_reset": "ပြန်လည်စတင်မည်",
    }
}

def t(key: str) -> str:
    lang = st.session_state.get("language", "en")
    return LANG.get(lang, LANG["en"]).get(key, LANG["en"].get(key, f"[{key}]"))

# ============================================================
# VIDEO TEST HELPERS
# ============================================================
def get_test_videos():
    folder = VIDEOS_DIR / "test"
    if not folder.exists():
        return []
    videos = sorted(folder.glob("*.mp4"))
    out = []
    for v in videos:
        stem_parts = v.stem.split("_", 1)
        if len(stem_parts) < 2:
            continue
        key = stem_parts[1].lower()
        label = LABEL_MAP.get(key, key)
        out.append((str(v), label))
    return out

# ============================================================
# SESSION STATE & STORAGE
# ============================================================
def init_state():
    defaults = {
        "participant_id": str(uuid.uuid4())[:8],
        "stage": "language",
        "language": None,
        "consent_given": False,
        "demographics": {},
        "survey_responses": {},
        "video_responses": [],
        "video_index": 0,
        "started_at": datetime.now().isoformat(),
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def advance_stage():
    idx = STAGES.index(st.session_state.stage)
    if idx < len(STAGES) - 1:
        st.session_state.stage = STAGES[idx + 1]
    st.rerun()

# ============================================================
# SUPABASE INTEGRATION
# ============================================================
try:
    from supabase import create_client
    _SUPABASE_AVAILABLE = True
except ImportError:
    _SUPABASE_AVAILABLE = False

@st.cache_resource(show_spinner=False)
def _get_supabase():
    if not _SUPABASE_AVAILABLE:
        return None
    try:
        url = st.secrets["supabase"]["url"]
        key = st.secrets["supabase"]["key"]
        return create_client(url, key)
    except Exception:
        return None

def _local_backup():
    try:
        filepath = DATA_DIR / f"{st.session_state.participant_id}.json"
        payload = {
            "participant_id": st.session_state.participant_id,
            "language": st.session_state.language,
            "started_at": st.session_state.started_at,
            "completed_at": datetime.now().isoformat(),
            "demographics": st.session_state.demographics,
            "survey_responses": st.session_state.survey_responses,
            "video_responses": st.session_state.video_responses,
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
    except Exception:
        pass

def save_to_supabase():
    """Inserts full survey, demographics, and video responses into Supabase."""
    _local_backup()
    sb = _get_supabase()
    if sb is None:
        return
    
    demo = st.session_state.get("demographics", {})
    survey = st.session_state.get("survey_responses", {})
    
    try:
        # 1. Insert/Upsert into participants_v2
        sb.table("participants_v2").insert({
            "participant_id": st.session_state.participant_id,
            "language": st.session_state.language,
            "started_at": st.session_state.started_at,
            "consent_given": st.session_state.consent_given,
            "completed": True,
            "completed_at": datetime.now().isoformat(),
            "age_group": demo.get("age_group"),
            "gender": demo.get("gender"),
            "year_of_study": demo.get("year_of_study"),
            "social_media_hours": demo.get("social_media_hours"),
            "heard_of_deepfakes": demo.get("heard_of_deepfakes"),
            "encountered_deepfakes": demo.get("encountered_deepfakes"),
            "q1_confidence": survey.get("q1_confidence"),
            "q2_severity": survey.get("q2_severity"),
            "q3_understand_tech": survey.get("q3_understand_tech"),
            "q4_scam_likelihood": survey.get("q4_scam_likelihood"),
            "q5_aware_tools": survey.get("q5_aware_tools"),
            "q6_training_received": survey.get("q6_training_received"),
            "q7_first_source": survey.get("q7_first_source"),
            "q8_dangerous_type": survey.get("q8_dangerous_type"),
            "q9_would_report": survey.get("q9_would_report"),
            "q10_curriculum_covered": survey.get("q10_curriculum_covered"),
        }).execute()

        # 2. Insert Video Responses into video_responses_v2
        for resp in st.session_state.get("video_responses", []):
            sb.table("video_responses_v2").insert({
                "participant_id": st.session_state.participant_id,
                "video_index": resp.get("video_index"),
                "video_file": resp.get("video_file"),
                "correct_label": resp.get("correct_label"),
                "answer_real_or_fake": resp.get("answer_real_or_fake"),
                "answer_manip_type": resp.get("answer_manip_type"),
                "final_answer": resp.get("final_answer"),
                "binary_correct": resp.get("binary_correct"),
                "type_correct": resp.get("type_correct"),
                "confidence": resp.get("confidence")
            }).execute()

    except Exception as e:
        st.warning(f"Note: Saved locally. Supabase Cloud Sync Info: {e}")

# ============================================================
# STAGE RENDERERS
# ============================================================

def render_language():
    st.title("🎭 Deepfake Awareness Study")
    st.markdown("### Choose Language / ဘာသာစကား ရွေးချယ်ပါ")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🇬🇧 English", use_container_width=True):
            st.session_state.language = "en"
            advance_stage()
    with col2:
        if st.button("🇲🇲 မြန်မာ (Burmese)", use_container_width=True):
            st.session_state.language = "my"
            advance_stage()

def render_welcome():
    st.title(t("welcome_title"))
    st.markdown(t("welcome_body"))
    st.info(f"{t('welcome_pid_label')} **{st.session_state.participant_id}**")
    if st.button(t("begin_button"), type="primary"):
        advance_stage()

def render_consent():
    st.title(t("consent_title"))
    st.markdown(t("consent_body"))
    consent = st.checkbox(t("consent_checkbox"))
    if st.button(t("continue_button"), type="primary", disabled=not consent):
        st.session_state.consent_given = True
        advance_stage()

def render_demographics():
    st.title(t("sec1_title"))

    age = st.selectbox(t("demo_age"), ["Under 18", "18-21", "22+"], index=None, placeholder=t("select_placeholder"))
    gender = st.selectbox(t("demo_gender"), ["Male", "Female", "Prefer not to say"], index=None, placeholder=t("select_placeholder"))
    year = st.selectbox(t("demo_year"), ["HNC (Level 4)", "HND Year 1 (Level 5)", "HND Year 2 (Level 5)"], index=None, placeholder=t("select_placeholder"))
    social = st.selectbox(t("demo_social"), ["Less than 2 hours", "2–4 hours", "5–6 hours", "More than 6 hours"], index=None, placeholder=t("select_placeholder"))
    prior = st.radio(t("demo_prior"), ["Yes", "No", "Unsure"], index=None)
    encountered = st.radio(t("demo_encountered"), ["Yes", "No", "Unsure"], index=None)

    all_answered = all(v is not None for v in [age, gender, year, social, prior, encountered])
    if not all_answered:
        st.caption(t("please_answer_all"))

    if st.button(t("continue_button"), type="primary", disabled=not all_answered):
        st.session_state.demographics = {
            "age_group": age,
            "gender": gender,
            "year_of_study": year,
            "social_media_hours": social,
            "heard_of_deepfakes": prior,
            "encountered_deepfakes": encountered
        }
        advance_stage()

def render_survey():
    st.title(t("sec2_title"))

    st.markdown(f"#### {t('sec2_quant_head')}")
    q1 = st.slider(t("s2_q1"), 1, 5, 3)
    q2 = st.slider(t("s2_q2"), 1, 5, 3)
    q3 = st.slider(t("s2_q3"), 1, 5, 3)
    q4 = st.slider(t("s2_q4"), 1, 5, 3)
    q5 = st.slider(t("s2_q5"), 1, 5, 3)

    st.divider()
    st.markdown(f"#### {t('sec2_qual_head')}")

    q6 = st.radio(t("s2_q6"), ["Yes", "No", "Not sure"], index=None)
    q7 = st.radio(t("s2_q7"), ["Social media", "News / Media", "College / University", "Friends / Peers", "Never heard before"], index=None)
    q8 = st.radio(t("s2_q8"), ["FaceSwap", "Face2Face", "Voice cloning", "Fully AI generated video", "Don't know"], index=None)
    q9 = st.radio(t("s2_q9"), ["Yes", "No", "Not sure"], index=None)
    q10 = st.radio(t("s2_q10"), ["Yes", "No", "Partially", "Not sure"], index=None)

    all_qual_answered = all(v is not None for v in [q6, q7, q8, q9, q10])
    if not all_qual_answered:
        st.caption(t("please_answer_all"))

    if st.button(t("continue_button"), type="primary", disabled=not all_qual_answered):
        st.session_state.survey_responses = {
            "q1_confidence": q1,
            "q2_severity": q2,
            "q3_understand_tech": q3,
            "q4_scam_likelihood": q4,
            "q5_aware_tools": q5,
            "q6_training_received": q6,
            "q7_first_source": q7,
            "q8_dangerous_type": q8,
            "q9_would_report": q9,
            "q10_curriculum_covered": q10,
        }
        advance_stage()

def render_training():
    if "training_page" not in st.session_state:
        st.session_state.training_page = 1
    page = st.session_state.training_page
    total_pages = 4

    st.title(t("sec3_title"))
    st.caption(t(f"training_page_{page}_caption").format(page=page, total=total_pages))
    st.progress(page / total_pages)

    st.markdown(t(f"training_page_{page}_body"))

    btn_label = t("training_next_button") if page < total_pages else t("training_finish_button")

    if st.button(btn_label, type="primary"):
        if page < total_pages:
            st.session_state.training_page = page + 1
            st.rerun()
        else:
            advance_stage()

def render_video_test():
    st.title(t("sec4_title"))
    videos = get_test_videos()
    total = len(videos)
    idx = st.session_state.video_index

    if total == 0:
        st.error(t("no_videos_error"))
        return

    st.progress(idx / total)
    st.caption(t("video_progress").format(i=idx + 1, n=total))

    video_path, correct_label = videos[idx]
    st.video(video_path)

    real_or_fake = st.radio(t("q_real_or_fake"), ["Real", "Manipulated"], index=None, horizontal=True, key=f"v_rf_{idx}")

    manip_type = None
    if real_or_fake == "Manipulated":
        manip_type = st.radio(t("q_manip_type"), ["Deepfakes", "FaceSwap", "Face2Face", "NeuralTextures", "Not sure"], index=None, key=f"v_type_{idx}")

    confidence = st.slider(t("q_confidence"), 1, 5, 3, key=f"v_conf_{idx}")

    submit_disabled = real_or_fake is None or (real_or_fake == "Manipulated" and manip_type is None)

    if st.button(t("submit_video_button"), type="primary", disabled=submit_disabled, key=f"v_sub_{idx}"):
        final_answer = "Original" if real_or_fake == "Real" else manip_type
        binary_correct = (correct_label == "Original" and real_or_fake == "Real") or (correct_label != "Original" and real_or_fake == "Manipulated")
        type_correct = final_answer == correct_label

        res = {
            "video_index": idx,
            "video_file": Path(video_path).name,
            "correct_label": correct_label,
            "answer_real_or_fake": real_or_fake,
            "answer_manip_type": manip_type,
            "final_answer": final_answer,
            "binary_correct": binary_correct,
            "type_correct": type_correct,
            "confidence": confidence
        }
        st.session_state.video_responses.append(res)

        if idx + 1 < total:
            st.session_state.video_index = idx + 1
            st.rerun()
        else:
            save_to_supabase()  # Automatically pushes all responses to Supabase Cloud
            advance_stage()

def render_done():
    st.title(t("done_title"))
    st.balloons()
    st.markdown(f"{t('done_body')}\n\n**{t('done_pid')}** `{st.session_state.participant_id}`")

    v_resp = st.session_state.video_responses
    if v_resp:
        bin_score = sum(1 for r in v_resp if r["binary_correct"])
        type_score = sum(1 for r in v_resp if r["type_correct"])
        col1, col2 = st.columns(2)
        col1.metric(t("score_binary"), f"{bin_score} / {len(v_resp)}")
        col2.metric(t("score_type"), f"{type_score} / {len(v_resp)}")

# ============================================================
# MAIN
# ============================================================
st.set_page_config(page_title="Deepfake Awareness Study", page_icon="🎭", layout="centered")
init_state()

with st.sidebar:
    st.subheader(t("sidebar_session"))
    st.caption(f"{t('sidebar_stage')} `{st.session_state.stage}`")
    st.caption(f"{t('sidebar_pid')} `{st.session_state.participant_id}`")
    st.divider()
    if st.button(t("sidebar_reset")):
        for k in list(st.session_state.keys()):
            del st.session_state[k]
        st.rerun()

stage = st.session_state.stage
if stage == "language":
    render_language()
elif stage == "welcome":
    render_welcome()
elif stage == "consent":
    render_consent()
elif stage == "demographics":
    render_demographics()
elif stage == "survey":
    render_survey()
elif stage == "training":
    render_training()
elif stage == "video_test":
    render_video_test()
elif stage == "done":
    render_done()