"""
Deepfake Awareness Study — Streamlit App (Bilingual: English / Burmese)
GUSTO College | Unit 16 Computing Research Project
Author: Aung Min Khant (TJ05666)

Study flow: Language → Welcome → Consent → Demographics → Pre-test → Training → Post-test → Done
Run with:  streamlit run app.py
"""

import streamlit as st
import json
import uuid
from datetime import datetime
from pathlib import Path

# ============================================================
# CONFIG
# ============================================================
DATA_DIR = Path("data")
VIDEOS_DIR = Path("videos")
DATA_DIR.mkdir(exist_ok=True)

STAGES = ["language", "welcome", "consent", "demographics",
          "pre_test", "training", "post_test", "done"]

LABEL_MAP = {
    "original":       "Original",
    "deepfakes":      "Deepfakes",
    "faceswap":       "FaceSwap",
    "face2face":      "Face2Face",
    "neuraltextures": "NeuralTextures",
}


# ============================================================
# TRANSLATIONS
# ============================================================
LANG = {
    "en": {
        # --- Language picker ---
        "lang_title": "How would you like to answer?",
        "lang_english": "English",
        "lang_burmese": "မြန်မာ (Burmese)",

        # --- Welcome ---
        "welcome_title": "🎭 Deepfake Awareness Study",
        "welcome_body": (
            "Welcome, and thank you for taking part in this research.\n\n"
            "**What you'll do (about 15 minutes):**\n"
            "1. Read the consent information\n"
            "2. Answer a few background questions\n"
            "3. Watch 5 short videos and identify if each is real or manipulated (**pre-test**)\n"
            "4. Read a short training module on deepfake techniques\n"
            "5. Watch 5 more videos (**post-test**)\n\n"
            "Your responses are anonymous and stored securely on the researcher's device."
        ),
        "welcome_pid_label": "Your anonymous participant ID:",
        "begin_button": "Begin",

        # --- Consent ---
        "consent_title": "Informed Consent",
        "consent_body": (
            "Please read the following before continuing:\n\n"
            "- This research is part of **Unit 16 Computing Research Project** at GUSTO College.\n"
            "- Your participation is entirely **voluntary**.\n"
            "- You may **withdraw at any time** without giving a reason and without consequence.\n"
            "- Your responses will be **anonymised** — no personally identifiable information is stored.\n"
            "- Data will be kept on password-protected devices and used only for this project.\n"
            "- You may skip any question you don't wish to answer.\n"
            "- Findings will be reported in aggregate; no individual will be identifiable.\n\n"
            "By ticking the box below you confirm that you have read and understood the above."
        ),
        "consent_checkbox": "I consent to participate in this study.",
        "continue_button": "Continue",

        # --- Demographics ---
        "demo_title": "Background Questions",
        "demo_caption": "Please answer all questions. If you'd rather not disclose an answer, choose \"Prefer not to say\".",
        "select_placeholder": "Choose an option",
        "please_answer_all": "Please answer all questions to continue.",
        "demo_age": "Age group",
        "demo_gender": "Gender",
        "demo_year": "Year of study at GUSTO",
        "demo_prior": "Before today, how familiar were you with the term 'deepfake'?",
        "demo_social": "How many hours per day do you spend on social media / video platforms?",
        "demo_encountered": "Have you ever encountered content you suspected was a deepfake?",

        # Options
        "opt_prefer_not_to_say": "Prefer not to say",
        "opt_under_18": "Under 18",
        "opt_18_21": "18–21",
        "opt_22_plus": "22 and above",
        "opt_male": "Male",
        "opt_female": "Female",
        "opt_year_1": "Year 1",
        "opt_year_2": "Year 2",
        "opt_final_year": "Final Year",
        "opt_never_heard": "Never heard of it",
        "opt_heard_no_details": "Heard of it but don't know details",
        "opt_somewhat_familiar": "Somewhat familiar",
        "opt_very_familiar": "Very familiar",
        "opt_less_than_1": "Less than 1",
        "opt_1_2": "1–2",
        "opt_3_4": "3–4",
        "opt_5_plus": "5+",
        "opt_no": "No",
        "opt_maybe": "Maybe / Not sure",
        "opt_yes": "Yes",

        # --- Video test ---
        "pretest_title": "Pre-Test",
        "posttest_title": "Post-Test",
        "video_progress": "Video {i} of {n}",
        "no_videos_error": (
            "No videos found in `videos/{sub}/`.\n\n"
            "Please add 5 videos named like:\n"
            "- `01_original.mp4`\n- `02_deepfakes.mp4`\n- `03_faceswap.mp4`\n"
            "- `04_face2face.mp4`\n- `05_neuraltextures.mp4`"
        ),
        "assessment_heading": "Your Assessment",
        "q_real_or_fake": "Is this video real or manipulated?",
        "opt_real": "Real",
        "opt_manipulated": "Manipulated",
        "q_manip_type": "What type of manipulation do you think it is?",
        "opt_not_sure": "Not sure",
        "q_confidence": "How confident are you in this answer?",
        "confidence_help": "1 = not confident at all, 5 = very confident",
        "submit_button": "Submit and continue",

        # --- Training ---
        "training_title": "Training Module: Understanding Deepfakes",
        "training_next_button": "Continue →",
        "training_button": "I've read everything — start the post-test",

        "training_page_1_caption": "Page {page} of {total} — What is a deepfake?",
        "training_page_1_body": """
### What is a Deepfake?

A **deepfake** is synthetic media — video, image, or audio — generated by artificial intelligence.

Most deepfakes today are made using:
- **Generative Adversarial Networks (GANs)** — two neural networks compete: one creates fake images, the other tries to detect them. Over time the fakes become more and more realistic.
- **Diffusion models** — the newer approach behind tools like DALL·E and Midjourney, which build images by gradually "cleaning up" random noise.

**Why this matters now:** what used to require Hollywood-grade VFX studios can now be produced by anyone with a laptop and free open-source software. Face-swap apps exist that anyone can install in minutes.

You are likely encountering deepfake content more often than you realise — in memes, in advertising, in political content, and in scams.
""",

        "training_page_2_caption": "Page {page} of {total} — The four manipulation techniques",
        "training_page_2_body": """
### The Four Manipulation Techniques You Just Saw

The videos in your pre-test used four different techniques. Here's how each works and what to look for.

---

**1. Deepfakes**
The whole face of the target person is **replaced** with someone else's face using deep learning.
🔍 *Look for:* mismatched skin tone at the face edges, unnatural blinking rate, artifacts or blur around the hair.

---

**2. FaceSwap**
A computer-graphics based method that transfers a face onto a target using **3D face models** (not deep learning).
🔍 *Look for:* rigid or "frozen" facial expressions, misaligned edges around the face, inconsistent lighting between the face and the neck.

---

**3. Face2Face**
Only the target person's **facial expressions** are altered in real time, driven by a source actor. The identity of the person stays the same — but the words and expressions are not really theirs.
🔍 *Look for:* mouth movements that don't quite match the audio, over-smooth skin, small jitter around the lips.

---

**4. NeuralTextures**
A learned rendering method that modifies mainly the **mouth region** of the target.
🔍 *Look for:* teeth that flicker or blur between frames, mouth interior that looks "painted on" or blurred.
""",

        "training_page_3_caption": "Page {page} of {total} — How deepfake scams trick you",
        "training_page_3_body": """
### How Deepfake Scams Trick You

Spotting a deepfake technically is only half the battle. Fraudsters exploit **human psychology**, not just the technology.

The four most common psychological tactics:

---

**🎩 Authority Bias**
A video call "from your CEO" or "from a senior manager" telling you to wire funds urgently. We're wired to comply with authority figures without checking.

---

**⏰ Urgency & Fear**
"Your account will be locked in 10 minutes." "You need to act right now." Panic disables careful thinking.

---

**👥 Social Proof**
A fake video of a trusted celebrity endorsing an investment scam. "If a famous person is doing it, it must be legitimate."

---

**💔 Emotional Manipulation**
A cloned voice pretending to be a family member in distress, asking for emergency money. Fear and love override caution.

---

### Real-world examples

📌 **2019 — UK CEO voice-clone scam**: A UK energy firm's CEO was tricked into wiring **€220,000** to fraudsters using an AI-cloned voice of his boss.

📌 **2024 — Hong Kong deepfake video call**: A finance worker at a multinational paid out **US$25 million** after joining a video call where every single "colleague" was a deepfake.

These are not small crimes. They are targeting exactly the kind of workplaces you may join after graduation.
""",

        "training_page_4_caption": "Page {page} of {total} — Practical defenses",
        "training_page_4_body": """
### Practical Defenses You Can Use Today

Five concrete habits that defeat almost every deepfake scam:

---

**1. Verify through a second channel** 📞
If a "boss" or "colleague" video-calls asking for money or credentials, hang up and call back on a **known** number. Real people won't mind. Scammers will make excuses.

---

**2. Slow down** 🐢
Urgency is a red flag. Legitimate requests survive a 5-minute delay. Any request that "can't wait" deserves suspicion.

---

**3. Look for visual cues** 👀
- Unnatural blinking rate (too fast, too slow, or absent)
- Lip-sync mismatch with audio
- Inconsistent lighting on the face vs neck
- Blurry or shifting edges of face and hair

---

**4. Agree a code word** 🔐
Set a secret word with family members. If they call in an "emergency" asking for money, ask for the code word. No code word = not really them.

---

**5. Report suspicious media** 🚨
If you receive suspicious content aimed at your institution or family, report it to your IT team or the platform. Faster reporting protects others.

---

You are now ready for the post-test. The next 5 videos will test what you've just learned.
""",


        # --- Done ---
        "done_title": "Thank You! 🎉",
        "done_body": "You've completed the study. Your responses have been saved.",
        "done_pid_label": "Your participant ID:",
        "score_pre_binary": "Pre-test — real vs fake",
        "score_post_binary": "Post-test — real vs fake",
        "score_pre_type": "Pre-test — manipulation type",
        "score_post_type": "Post-test — manipulation type",
        "done_interview_title": "Optional: Interview follow-up",
        "done_interview_body": (
            "Would you be willing to participate in a short 10-minute interview about your "
            "experience? If yes, please let the researcher know at the end of this session.\n\n"
            "Thank you for contributing to this research!"
        ),

        # --- Sidebar ---
        "sidebar_session": "Session",
        "sidebar_stage": "Stage:",
        "sidebar_pid": "Participant:",
        "sidebar_researcher": "Researcher controls",
        "sidebar_reset": "Reset session",
    },

    "my": {
        # --- Language picker ---
        "lang_title": "ဘယ်ဘာသာစကားနဲ့ ဖြေဆိုမလဲ။",
        "lang_english": "English",
        "lang_burmese": "မြန်မာ (Burmese)",

        # --- Welcome ---
        "welcome_title": "🎭 Deepfake နည်းပညာ အသိပညာပေး လေ့လာမှုစစ်တမ်း",
        "welcome_body": (
            "မင်္ဂလာပါ။ ဤသုတေသနပရောဂျက်မှာ ပါဝင်ကူညီပေးတဲ့အတွက် ကျေးဇူးအထူးတင်ပါတယ်။\n\n"
            "**လုပ်ဆောင်ရမည့်အချက်များ (၁၅ မိနစ်ခန့် ကြာပါမည်):**\n"
            "1. သုတေသနဆိုင်ရာ သဘောတူညီချက်ကို ဖတ်ရှုပါ။\n"
            "2. နောက်ခံမေးခွန်းအနည်းငယ်ကို ဖြေဆိုပါ။\n"
            "3. ဗီဒီယိုတို ၅ ပုဒ်ကို ကြည့်ပြီး အစစ်လား၊ အတုလား ခွဲခြားပေးပါ (**Pre-Test**)\n"
            "4. Deepfake နည်းပညာများအကြောင်း ရှင်းပြထားသည့် လေ့လာမှုအပိုင်းကို ဖတ်ရှုပါ။\n"
            "5. ဗီဒီယို ၅ ပုဒ်ကို ထပ်မံကြည့်ရှုပြီး ခွဲခြားပေးပါ (**Post-Test**)\n\n"
            "ဖြေဆိုသူ၏ အချက်အလက်များကို အမည်မဖော်ဘဲ လုံခြုံစွာ လျှို့ဝှက်သိမ်းဆည်းပေးသွားမှာ ဖြစ်ပါတယ်။"
        ),
        "welcome_pid_label": "သင်၏ Anonymous Participant ID:",
        "begin_button": "စတင်မည်",

        # --- Consent ---
        "consent_title": "သုတေသနတွင် ပါဝင်ရန် သဘောတူညီချက်",
        "consent_body": (
            "ရှေ့မဆက်မီ အောက်ပါအချက်များကို ကျေးဇူးပြု၍ ဖတ်ရှုပေးပါ-\n\n"
            "- ဤသုတေသနသည် GUSTO College ၏ **Unit 16 Computing Research Project** အတွက် ပြုလုပ်ခြင်း ဖြစ်သည်။\n"
            "- စစ်တမ်းတွင် ပါဝင်ခြင်းသည် **မိမိသဘောဆန္ဒအလျောက်သာ** ဖြစ်သည်။\n"
            "- စစ်တမ်းဖြေဆိုနေစဉ်အတွင်း မည်သည့်အချိန်တွင်မဆို အကြောင်းပြချက်ပေးရန်မလိုဘဲ **ချက်ချင်းရပ်ဆိုင်းခွင့်** ရှိပြီး မည်သည့်ထိခိုက်နစ်နာမှုမျှ ရှိမည်မဟုတ်ပါ။\n"
            "- ဖြေဆိုချက်အားလုံးကို **အမည်မဖော်ဘဲ (Anonymized)** သိမ်းဆည်းမည်ဖြစ်ပြီး ကိုယ်ရေးကိုယ်တာ အချက်အလက်များကို သိမ်းဆည်းမည်မဟုတ်ပါ။\n"
            "- အချက်အလက်များကို Password ကာကွယ်ထားသော စက်ပစ္စည်းများတွင်သာ သိမ်းဆည်းပြီး ဤပရောဂျက်အတွက်သာ အသုံးပြုမည်။\n"
            "- မဖြေဆိုလိုသော မေးခွန်းများရှိပါက ကျော်သွားနိုင်သည်။\n"
            "- စစ်တမ်းရလဒ်များကို စုပေါင်းအချက်အလက် (Aggregate Data) အနေဖြင့်သာ တင်ပြမည်ဖြစ်ပြီး မည်သူမည်ဝါဖြစ်ကြောင်း ဖော်ထုတ်မည်မဟုတ်ပါ။\n\n"
            "အောက်ပါ Checkbox ကို အမှတ်ခြစ်ခြင်းဖြင့် အထက်ပါအချက်များကို ဖတ်ရှုနားလည်ပြီး သဘောတူညီကြောင်း အတည်ပြုပါသည်။"
        ),
        "consent_checkbox": "ဤသုတေသနစစ်တမ်းတွင် ပါဝင်ရန် သဘောတူပါသည်။",
        "continue_button": "ရှေ့ဆက်မည်",

        # --- Demographics ---
        "demo_title": "နောက်ခံမေးခွန်းများ",
        "demo_caption": "မေးခွန်းအားလုံးကို ဖြေဆိုပေးပါ။ မဖြေဆိုလိုပါက \"မဖြေဆိုလိုပါ\" ကို ရွေးချယ်ပေးပါ။",
        "select_placeholder": "ရွေးချယ်ပါ",
        "please_answer_all": "ဆက်လက်ဆောင်ရွက်ရန် မေးခွန်းအားလုံးကို ဖြေဆိုပါ။",
        "demo_age": "အသက်အုပ်စု",
        "demo_gender": "ကျား/မ သဘာဝ",
        "demo_year": "GUSTO တွင် လက်ရှိတက်ရောက်နေသည့် ပညာသင်နှစ်",
        "demo_prior": "ယနေ့မတိုင်ခင်က 'Deepfake' ဆိုသည့် ဝေါဟာရကို မည်မျှ ရင်းနှီးကျွမ်းဝင်မှု ရှိပါသလဲ။",
        "demo_social": "လူမှုကွန်ရက်စာမျက်နှာများ သို့မဟုတ် ဗီဒီယိုပလပ်ဖောင်းများပေါ်တွင် တစ်နေ့လျှင် ပျမ်းမျှ အချိန်မည်မျှ သုံးစွဲပါသလဲ။",
        "demo_encountered": "Deepfake ဟု သံသယရှိရသော ဗီဒီယို/ဓာတ်ပုံ/အသံမျိုးကို လက်တွေ့ ကြုံတွေ့ဖူးခြင်း ရှိပါသလဲ။",

        # Options
        "opt_prefer_not_to_say": "မဖြေဆိုလိုပါ",
        "opt_under_18": "၁၈ နှစ်အောက်",
        "opt_18_21": "၁၈ နှစ်မှ ၂၁ နှစ်ကြား",
        "opt_22_plus": "၂၂ နှစ်နှင့်အထက်",
        "opt_male": "ကျား",
        "opt_female": "မ",
        "opt_year_1": "HND Year 1",
        "opt_year_2": "HND Year 2",
        "opt_final_year": "Final Year",
        "opt_never_heard": "တစ်ခါမှ မကြားဖူးပါ",
        "opt_heard_no_details": "ကြားဖူးသော်လည်း အသေးစိတ် သေချာမသိပါ",
        "opt_somewhat_familiar": "အနည်းငယ် သိရှိနားလည်ပါသည်",
        "opt_very_familiar": "အလွန် ကောင်းမွန်စွာ သိရှိနားလည်ပါသည်",
        "opt_less_than_1": "၁ နာရီအောက်",
        "opt_1_2": "၁ နာရီမှ ၂ နာရီကြား",
        "opt_3_4": "၃ နာရီမှ ၄ နာရီကြား",
        "opt_5_plus": "၅ နာရီနှင့်အထက်",
        "opt_no": "မကြုံဖူးပါ",
        "opt_maybe": "မသေချာပါ / ဖြစ်နိုင်ပါသည်",
        "opt_yes": "ကြုံဖူးပါသည်",

        # --- Video test ---
        "pretest_title": "ကနဦးစစ်ဆေးမှု (Pre-Test)",
        "posttest_title": "နောက်ဆက်တွဲစစ်ဆေးမှု (Post-Test)",
        "video_progress": "ဗီဒီယိုတွဲ - {i} / {n}",
        "no_videos_error": (
            "`videos/{sub}/` folder ထဲတွင် ဗီဒီယိုဖိုင်များ ရှာမတွေ့ပါ။\n\n"
            "ကျေးဇူးပြု၍ အောက်ပါပုံစံအတိုင်း အမည်ပေးထားသည့် ဗီဒီယို ၅ ခု ထည့်ပေးပါ-\n"
            "- `01_original.mp4`\n- `02_deepfakes.mp4`\n- `03_faceswap.mp4`\n"
            "- `04_face2face.mp4`\n- `05_neuraltextures.mp4`"
        ),
        "assessment_heading": "သင်၏ အကဲဖြတ်ချက်",
        "q_real_or_fake": "ဤဗီဒီယိုသည် အစစ် (Real) လား၊ သို့မဟုတ် ပြုပြင်ဖန်တီးထားသည့် အတု (Manipulated) လား။",
        "opt_real": "အစစ် (Real)",
        "opt_manipulated": "အတု (Manipulated)",
        "q_manip_type": "မည်သည့် Deepfake နည်းပညာကို အသုံးပြုထားသည်ဟု ထင်ပါသလဲ။",
        "opt_not_sure": "မသေချာပါ",
        "q_confidence": "မိမိဖြေဆိုခဲ့သည့် အဖြေအပေါ် မည်မျှ ယုံကြည်မှု ရှိပါသလဲ။",
        "confidence_help": "၁ = လုံးဝမယုံကြည်ပါ၊ ၅ = အလွန်ယုံကြည်ပါသည်",
        "submit_button": "အဖြေတင်သွင်းပြီး ရှေ့ဆက်မည်",

        # --- Training ---
        # --- Training ---
        "training_title": "လေ့လာမှုကဏ္ဍ - Deepfake နည်းပညာများကို နားလည်ခြင်း",
        "training_next_button": "ဆက်လုပ်မည် →",
        "training_button": "အားလုံးဖတ်ရှုပြီးပါပြီ — Post-Test ကို စတင်မည်",

        "training_page_1_caption": "စာမျက်နှာ {page} / {total} — Deepfake ဆိုသည်မှာ",
        "training_page_1_body": """
### Deepfake ဆိုသည်မှာ အဘယ်နည်း

**Deepfake** ဆိုသည်မှာ AI ဖြင့် ဖန်တီးထားသော ဗီဒီယို၊ ဓာတ်ပုံ သို့မဟုတ် အသံ (Synthetic Media) များကို ခေါ်ဆိုခြင်း ဖြစ်ပါသည်။

ယနေ့ Deepfake များစွာကို ဖန်တီးရာတွင် အသုံးပြုသည့် နည်းပညာများမှာ -
- **Generative Adversarial Networks (GANs)** — Neural Network နှစ်ခုကို ယှဉ်ပြိုင်စေခြင်း ဖြစ်ပါသည်။ တစ်ခုက ဓာတ်ပုံအတုကို ဖန်တီးပြီး၊ နောက်တစ်ခုက ဒါဟာ အတုမှန်း ရှာဖွေရသည်။ အချိန်ကြာလာသည်နှင့်အမျှ ဖန်တီးထားသည့် အတုများသည် ပိုပိုပြီး အစစ်နှင့်တူလာသည်။
- **Diffusion Models** — DALL·E၊ Midjourney ကဲ့သို့သော tool များ၏ နောက်ကွယ်မှ နည်းလမ်းသစ်ဖြစ်ပြီး၊ ဆူညံသံ (Noise) မှတဆင့် တဖြည်းဖြည်း "သန့်ရှင်း" စေခြင်းဖြင့် ရုပ်ပုံများကို တည်ဆောက်ပါသည်။

**ဒါက ဘာလို့ ယခုအခါ အရေးကြီးလာသလဲ:** တစ်ချိန်က Hollywood အဆင့်မြင့် VFX studio များမှသာ ဖန်တီးနိုင်ခဲ့သည့်အရာများကို ယခုအခါ Laptop တစ်လုံးနှင့် အခမဲ့ Open-source Software ရှိရုံဖြင့် မည်သူမဆို ဖန်တီးလာနိုင်ပါပြီ။ မိနစ်ပိုင်းဖြင့် Install လုပ်နိုင်သည့် Face-swap App များ ရှိပါသည်။

သင်သည် ကိုယ်တိုင်မသိရှိဘဲ ကြော်ငြာများ၊ Meme များ၊ နိုင်ငံရေးဆိုင်ရာ အကြောင်းအရာများ၊ လိမ်လည်မှုများတွင် Deepfake များကို မကြာခဏ ကြုံတွေ့နေရနိုင်ပါသည်။
""",

        "training_page_2_caption": "စာမျက်နှာ {page} / {total} — ပြင်ဆင်နည်း လေးမျိုး",
        "training_page_2_body": """
### သင် Pre-Test တွင် ကြည့်ခဲ့ရသည့် ပြင်ဆင်နည်း လေးမျိုး

Pre-Test တွင် အသုံးပြုခဲ့သည့် ဗီဒီယိုများသည် မတူညီသည့် နည်းလမ်း လေးမျိုးဖြင့် ဖန်တီးထားခြင်း ဖြစ်ပါသည်။ တစ်ခုချင်းစီအကြောင်း လေ့လာကြည့်ကြပါစို့။

---

**၁။ Deepfakes**
ပစ်မှတ်လူပုဂ္ဂိုလ်၏ မျက်နှာတစ်ခုလုံးကို Deep Learning နည်းလမ်းဖြင့် အခြားတစ်ဦး၏ မျက်နှာဖြင့် **လုံးဝ အစားထိုးပစ်ခြင်း** ဖြစ်သည်။
🔍 *သတိထားကြည့်ရမည့်အချက်များ:* မျက်နှာအနားစွန်းများတွင် အသားရောင် မကိုက်ညီခြင်း၊ မျက်တောင်ခတ်နှုန်း မသဘာဝကျခြင်း၊ ဆံပင်ဝန်းကျင်တွင် အနှောင့်အယှက် (Artifacts) များ သို့မဟုတ် မှုန်ဝါးမှုများ။

---

**၂။ FaceSwap**
Deep Learning မဟုတ်ဘဲ **3D Face Model** များကို အသုံးပြု၍ မျက်နှာတစ်ခုကို ပစ်မှတ်တစ်ခုပေါ်သို့ ပြောင်းလဲသည့် ကွန်ပျူတာဂရပ်ဖစ်နည်းလမ်း ဖြစ်သည်။
🔍 *သတိထားကြည့်ရမည့်အချက်များ:* တင်းမာသော သို့မဟုတ် "ခဲထားသလို" ဖြစ်နေသည့် မျက်နှာအမူအရာများ၊ မျက်နှာဘေးအနားများ မကိုက်ညီခြင်း၊ မျက်နှာနှင့် လည်ကုပ်ကြားတွင် အလင်းရောင် မကိုက်ညီခြင်း။

---

**၃။ Face2Face**
ပစ်မှတ်လူ၏ **မျက်နှာအမူအရာ** ကိုသာ Real-time ဖြင့် ပြောင်းလဲသည်။ လူ၏ ကိုယ်ရေးအထောက်အထားက မပြောင်းလဲပါ — သို့သော် ပြောနေသည့် စကားလုံးများနှင့် အမူအရာများသည် သူ့အစစ်မဟုတ်ပါ။
🔍 *သတိထားကြည့်ရမည့်အချက်များ:* အသံနှင့် ကိုက်ညီမှုမရှိသော ပါးစပ်လှုပ်ရှားမှုများ၊ လွန်ကဲစွာ ချောမွေ့နေသော အသားအရေ၊ နှုတ်ခမ်းဝန်းကျင်တွင် အနည်းငယ် တုန်ခါမှုများ။

---

**၄။ NeuralTextures**
ပစ်မှတ်၏ **ပါးစပ်ဒေသ** ကို အဓိကထား၍ ပြင်ဆင်သည့် သင်ကြားထားသော Rendering နည်းလမ်း ဖြစ်သည်။
🔍 *သတိထားကြည့်ရမည့်အချက်များ:* Frame တစ်ခုနှင့်တစ်ခုကြားတွင် သွားများ တောက်ပြောင်ခြင်း သို့မဟုတ် မှုန်ဝါးခြင်း၊ ပါးစပ်အတွင်းပိုင်း "ဆေးရောင်ခြယ်ထားသလို" ဖြစ်ခြင်း သို့မဟုတ် မှုန်ဝါးခြင်း။
""",

        "training_page_3_caption": "စာမျက်နှာ {page} / {total} — Deepfake လိမ်လည်မှုများက သင့်ကို လှည့်စားပုံ",
        "training_page_3_body": """
### Deepfake လိမ်လည်မှုများက သင့်ကို လှည့်စားပုံ

Deepfake ကို နည်းပညာမျက်စိဖြင့် ရှာဖွေခြင်းသည် တိုက်ပွဲ၏ တစ်ဝက်သာ ဖြစ်ပါသည်။ လိမ်လည်သူများသည် နည်းပညာသာမက **လူသားစိတ်ပညာ** ကိုပါ အသုံးချကြပါသည်။

အသုံးများသည့် စိတ်ပညာဆိုင်ရာ လှည့်ကွက် လေးမျိုး -

---

**🎩 Authority Bias (ရာထူးအာဏာကို အသုံးချခြင်း)**
"CEO က ဖုန်းခေါ်နေတယ်" သို့မဟုတ် "အထက်လူကြီးက ခေါ်နေတယ်" ဆိုပြီး ငွေချက်ချင်း လွှဲပေးရန် တိုက်တွန်းခြင်း။ လူသားများသည် အာဏာပိုင်များ၏ အမိန့်ကို မစစ်ဆေးဘဲ လိုက်နာလေ့ရှိကြသည်။

---

**⏰ Urgency & Fear (အလျင်စလို & ကြောက်ရွံ့မှု)**
"နောက် ၁၀ မိနစ်အတွင်း သင့်အကောင့် ပိတ်ခံရမည်။" "ချက်ချင်း လုပ်ဆောင်ရမည်။" — ကြောက်ရွံ့ခြင်းက စဉ်းစားနိုင်စွမ်းကို ပိတ်ဆို့ပစ်သည်။

---

**👥 Social Proof (ယုံကြည်ရသူများကို အသုံးချခြင်း)**
နာမည်ကြီးသူ တစ်ဦး၏ Deepfake ဗီဒီယိုဖြင့် ရင်းနှီးမြှုပ်နှံမှုလိမ်လည်ခြင်း။ "နာမည်ကြီးသူတွေ လုပ်နေတယ်ဆိုတော့ တရားဝင်တာဖြစ်မယ်" ဟု ထင်စေခြင်း။

---

**💔 Emotional Manipulation (စိတ်ခံစားချက်ကို ကစားခြင်း)**
မိသားစုဝင်တစ်ဦး၏ အသံကို Clone လုပ်ပြီး ဒုက္ခရောက်နေသည်ဟု ဟန်ဆောင်ကာ အရေးပေါ် ငွေတောင်းခြင်း။ ကြောက်ရွံ့ခြင်း၊ ချစ်ခြင်းများက သတိထားမှုကို ဖုံးလွှမ်းစေသည်။

---

### လက်တွေ့ဖြစ်ရပ် ဥပမာများ

📌 **၂၀၁၉ — UK CEO Voice-Clone Scam**: UK စွမ်းအင်ကုမ္ပဏီတစ်ခု၏ CEO သည် သူ့အထက်လူကြီး၏ AI Voice Clone အသံဖြင့် လှည့်စားခံရပြီး **ယူရို ၂၂၀,၀၀၀** လွှဲပေးလိုက်ရပါသည်။

📌 **၂၀၂၄ — Hong Kong Deepfake Video Call**: နိုင်ငံစုံ ကုမ္ပဏီတစ်ခုမှ ဘဏ္ဍာရေးဝန်ထမ်း တစ်ဦးသည် Video Call ထဲက "လုပ်ဖော်ကိုင်ဖက်" တိုင်းသည် Deepfake ဖြစ်နေမှန်း မသိဘဲ **US$25 သန်း** ပေးချေခဲ့ရသည်။

ဤသည်တို့သည် သေးငယ်သော ရာဇဝတ်မှုများ မဟုတ်ပါ။ သင် ဘွဲ့ရပြီးနောက် ဝင်ရောက် လုပ်ကိုင်နိုင်သည့် လုပ်ငန်းခွင်များအား တိုက်ရိုက် ပစ်မှတ်ထားခြင်း ဖြစ်သည်။
""",

        "training_page_4_caption": "စာမျက်နှာ {page} / {total} — လက်တွေ့ ကာကွယ်ရေး နည်းလမ်းများ",
        "training_page_4_body": """
### ယနေ့ကိုက အသုံးပြုနိုင်သည့် လက်တွေ့ ကာကွယ်ရေး နည်းလမ်းများ

Deepfake လိမ်လည်မှုအားလုံးနီးပါးကို ဖျက်ဆီးနိုင်သည့် ကျင့်ဝတ်ငါးမျိုး -

---

**၁။ အခြားလမ်းကြောင်းမှ အတည်ပြုပါ (Cross-check)** 📞
"အထက်လူကြီး" သို့မဟုတ် "လုပ်ဖော်ကိုင်ဖက်" က Video Call ဖြင့် ငွေ သို့မဟုတ် Credential တောင်းလာလျှင် ဖုန်းချလိုက်ပြီး သိထားသည့် **နံပါတ်အစစ်** သို့ ပြန်ခေါ်ပါ။ လူအစစ်များက စိတ်မဆိုးပါ။ လိမ်လည်သူများသာ ဆင်ခြေပေးလိမ့်မည်။

---

**၂။ လောမကြီးပါနှင့်** 🐢
အလျင်စလို လုပ်ခိုင်းခြင်းသည် အန္တရာယ်လက္ခဏာ ဖြစ်သည်။ တရားဝင် တောင်းဆိုမှုများသည် မိနစ် ၅ မိနစ် စောင့်ဆိုင်းနိုင်ပါသည်။ "မစောင့်နိုင်ဘူး" ဆိုသည့် ကိစ္စတိုင်း သံသယဖြစ်ဖွယ်ရာ ဖြစ်သည်။

---

**၃။ အမြင်အာရုံဆိုင်ရာ လက္ခဏာများကို စောင့်ကြည့်ပါ** 👀
- မျက်တောင်ခတ်နှုန်း မသဘာဝကျခြင်း (မြန်လွန်း၊ နှေးလွန်း သို့မဟုတ် မခတ်ခြင်း)
- နှုတ်ခမ်းနှင့် အသံ ကိုက်ညီမှုမရှိခြင်း
- မျက်နှာနှင့် လည်ကုပ်ကြားတွင် အလင်းရောင် မကိုက်ညီခြင်း
- မျက်နှာနှင့် ဆံပင်၏ အနားစွန်းများ မှုန်ဝါးခြင်း သို့မဟုတ် ရွေ့လျားနေခြင်း

---

**၄။ Code Word သတ်မှတ်ပါ** 🔐
မိသားစုအချင်းချင်း လျှို့ဝှက်စကားလုံး တစ်လုံး သတ်မှတ်ထားပါ။ "အရေးပေါ်" ဆိုပြီး ငွေတောင်းဖုန်း ဆက်လာလျှင် Code Word မေးပါ။ Code Word မမှန်လျှင် အစစ်မဟုတ်ပါ။

---

**၅။ သံသယဖြစ်ဖွယ် အကြောင်းအရာများကို တင်ပြပါ** 🚨
သင့်ကျောင်း သို့မဟုတ် မိသားစုကို ပစ်မှတ်ထားသည့် သံသယဖြစ်ဖွယ် အကြောင်းအရာများ ရရှိပါက IT အဖွဲ့ သို့မဟုတ် Platform သို့ ချက်ချင်း တိုင်ကြားပါ။ မြန်ဆန်စွာ တိုင်ကြားခြင်းသည် အခြားသူများကို ကာကွယ်ပေးပါသည်။

---

သင်သည် Post-Test အတွက် အသင့်ဖြစ်နေပါပြီ။ နောက်လာမည့် ဗီဒီယို ၅ ခုသည် သင်ခုတလော လေ့လာခဲ့သည့်အရာများကို စစ်ဆေးပါမည်။
""",

        # --- Done ---
        "done_title": "ကျေးဇူးတင်ပါသည်! 🎉",
        "done_body": "လေ့လာမှု စစ်တမ်းကို အောင်မြင်စွာ ဖြေဆိုပြီးဆုံးပါပြီ။ သင်၏ အဖြေများကို လုံခြုံစွာ သိမ်းဆည်းလိုက်ပါပြီ။",
        "done_pid_label": "သင်၏ Participant ID:",
        "score_pre_binary": "Pre-Test — အစစ်/အတု ခွဲခြားနိုင်မှု",
        "score_post_binary": "Post-Test — အစစ်/အတု ခွဲခြားနိုင်မှု",
        "score_pre_type": "Pre-Test — နည်းပညာအမျိုးအစား ခွဲခြားနိုင်မှု",
        "score_post_type": "Post-Test — နည်းပညာအမျိုးအစား ခွဲခြားနိုင်မှု",
        "done_interview_title": "ဖြည့်စွက်ချက် - အင်တာဗျူးတွင် ပါဝင်ကူညီနိုင်ခြင်း",
        "done_interview_body": (
            "ဤသုတေသနနဲ့ ပတ်သက်ပြီး သင်၏ အတွေ့အကြုံကို ၁၀ မိနစ်ခန့်တိုတောင်းသော အင်တာဗျူးတွင် ဆက်လက်ပါဝင် ဆွေးနွေးပေးလိုပါသလား။ "
            "ပါဝင်လိုပါက ယခု စစ်တမ်းအပြီးတွင် သုတေသီ (Researcher) အား အသိပေးပြောကြားပေးပါရန် မေတ္တာရပ်ခံအပ်ပါသည်။\n\n"
            "သုတေသန ပရောဂျက်အတွက် အဖိုးတန်အချက်အလက်များ ကူညီပေးမှုကို ကျေးဇူးအထူးတင်ရှိပါသည်။"
        ),

        # --- Sidebar ---
        "sidebar_session": "Session",
        "sidebar_stage": "Stage:",
        "sidebar_pid": "Participant:",
        "sidebar_researcher": "Researcher controls",
        "sidebar_reset": "Reset session",
    },
}


def t(key: str) -> str:
    """Translate a key using the participant's chosen language, falling back to English."""
    lang = st.session_state.get("language", "en")
    return LANG.get(lang, LANG["en"]).get(key, LANG["en"].get(key, f"[{key}]"))


# ============================================================
# VIDEO HELPERS
# ============================================================
def get_videos(subfolder: str):
    folder = VIDEOS_DIR / subfolder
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
# SESSION STATE
# ============================================================
def init_state():
    defaults = {
        "participant_id": str(uuid.uuid4())[:8],
        "stage": "language",
        "language": None,
        "consent_given": False,
        "demographics": {},
        "pre_test_responses": [],
        "post_test_responses": [],
        "pre_test_index": 0,
        "post_test_index": 0,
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
# ============================================================
# STORAGE — Supabase (primary) + local JSON (backup)
# ============================================================
try:
    from supabase import create_client, Client
    _SUPABASE_AVAILABLE = True
except ImportError:
    _SUPABASE_AVAILABLE = False


@st.cache_resource(show_spinner=False)
def _get_supabase():
    """Return a Supabase client, or None if unconfigured/unavailable."""
    if not _SUPABASE_AVAILABLE:
        return None
    try:
        url = st.secrets["supabase"]["url"]
        key = st.secrets["supabase"]["key"]
    except Exception:
        return None
    try:
        return create_client(url, key)
    except Exception as e:
        st.warning(f"Cloud storage unavailable ({type(e).__name__}). Data will save locally only.")
        return None


def _local_backup():
    """Write full participant snapshot to local JSON. On Streamlit Cloud this
    is ephemeral but harmless; useful when running locally."""
    try:
        filepath = DATA_DIR / f"{st.session_state.participant_id}.json"
        payload = {
            "participant_id": st.session_state.participant_id,
            "language": st.session_state.language,
            "started_at": st.session_state.started_at,
            "saved_at": datetime.now().isoformat(),
            "consent_given": st.session_state.consent_given,
            "demographics": st.session_state.demographics,
            "pre_test_responses": st.session_state.pre_test_responses,
            "post_test_responses": st.session_state.post_test_responses,
        }
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2, ensure_ascii=False)
    except Exception:
        pass


def save_participant_row():
    """Insert 1 row into 'participants' table (called once after demographics)."""
    _local_backup()
    sb = _get_supabase()
    if sb is None:
        return
    demo = st.session_state.demographics or {}
    try:
        sb.table("participants").insert({
            "participant_id": st.session_state.participant_id,
            "language": st.session_state.language,
            "started_at": st.session_state.started_at,
            "consent_given": st.session_state.consent_given,
            "age_group": demo.get("age_group"),
            "gender": demo.get("gender"),
            "year_of_study": demo.get("year_of_study"),
            "prior_awareness": demo.get("prior_awareness"),
            "social_media_hours": demo.get("social_media_hours"),
            "encountered_deepfake_before": demo.get("encountered_deepfake_before"),
        }).execute()
    except Exception as e:
        st.error(f"Could not save demographics to cloud: {e}")


def save_response_row(phase: str, response: dict):
    """Insert 1 row into 'responses' table (called after each video)."""
    _local_backup()
    sb = _get_supabase()
    if sb is None:
        return
    try:
        sb.table("responses").insert({
            "participant_id": st.session_state.participant_id,
            "phase": phase,
            "video_index": response.get("video_index"),
            "video_file": response.get("video_file"),
            "correct_label": response.get("correct_label"),
            "answer_real_or_fake": response.get("answer_real_or_fake"),
            "answer_manip_type": response.get("answer_manip_type"),
            "participant_final_answer": response.get("participant_final_answer"),
            "binary_correct": response.get("binary_correct"),
            "type_correct": response.get("type_correct"),
            "confidence": response.get("confidence"),
            "timestamp": response.get("timestamp"),
        }).execute()
    except Exception as e:
        st.error(f"Could not save response to cloud: {e}")


# Backwards-compatible alias — keeps old call sites working
def save_data():
    _local_backup()


def mark_completed():
    """Update participant row: set completed=true and completed_at=now.
    Called once at the start of the 'done' stage."""
    _local_backup()
    sb = _get_supabase()
    if sb is None:
        return
    try:
        sb.table("participants").update({
            "completed": True,
            "completed_at": datetime.now().isoformat(),
        }).eq("participant_id", st.session_state.participant_id).execute()
    except Exception as e:
        st.error(f"Could not mark completion: {e}")

# ============================================================
# STAGE RENDERERS
# ============================================================
def render_language():
    st.title("🎭 Deepfake Awareness Study")
    st.markdown("### How would you like to answer? / မည်သည့်ဘာသာဖြင့် ဖြေဆိုလိုပါသနည်း")
    st.write("")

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
    st.title(t("demo_title"))
    st.caption(t("demo_caption"))

    # Age
    age_opts = ["Prefer not to say", "Under 18", "18-21", "22+"]
    age_labels = {
        "Prefer not to say": "opt_prefer_not_to_say",
        "Under 18": "opt_under_18",
        "18-21": "opt_18_21",
        "22+": "opt_22_plus",
    }
    age = st.selectbox(
        t("demo_age"), age_opts,
        format_func=lambda x: t(age_labels[x]),
        index=None, placeholder=t("select_placeholder"),
    )

    # Gender
    gender_opts = ["Prefer not to say", "Male", "Female"]
    gender_labels = {
        "Prefer not to say": "opt_prefer_not_to_say",
        "Male": "opt_male",
        "Female": "opt_female",
    }
    gender = st.selectbox(
        t("demo_gender"), gender_opts,
        format_func=lambda x: t(gender_labels[x]),
        index=None, placeholder=t("select_placeholder"),
    )

    # Year
    year_opts = ["Prefer not to say", "Year 1", "Year 2", "Final Year"]
    year_labels = {
        "Prefer not to say": "opt_prefer_not_to_say",
        "Year 1": "opt_year_1",
        "Year 2": "opt_year_2",
        "Final Year": "opt_final_year",
    }
    year = st.selectbox(
        t("demo_year"), year_opts,
        format_func=lambda x: t(year_labels[x]),
        index=None, placeholder=t("select_placeholder"),
    )

    # Prior awareness
    prior_opts = [
        "Prefer not to say",
        "Never heard of it",
        "Heard of it but don't know details",
        "Somewhat familiar",
        "Very familiar",
    ]
    prior_labels = {
        "Prefer not to say": "opt_prefer_not_to_say",
        "Never heard of it": "opt_never_heard",
        "Heard of it but don't know details": "opt_heard_no_details",
        "Somewhat familiar": "opt_somewhat_familiar",
        "Very familiar": "opt_very_familiar",
    }
    prior_awareness = st.radio(
        t("demo_prior"),
        prior_opts,
        format_func=lambda x: t(prior_labels[x]),
        index=None,
    )

    # Social media hours
    sm_opts = ["Prefer not to say", "Less than 1", "1-2", "3-4", "5+"]
    sm_labels = {
        "Prefer not to say": "opt_prefer_not_to_say",
        "Less than 1": "opt_less_than_1",
        "1-2": "opt_1_2",
        "3-4": "opt_3_4",
        "5+": "opt_5_plus",
    }
    social_media = st.selectbox(
        t("demo_social"), sm_opts,
        format_func=lambda x: t(sm_labels[x]),
        index=None, placeholder=t("select_placeholder"),
    )

    # Encountered a deepfake
    enc_opts = ["Prefer not to say", "No", "Maybe / Not sure", "Yes"]
    enc_labels = {
        "Prefer not to say": "opt_prefer_not_to_say",
        "No": "opt_no",
        "Maybe / Not sure": "opt_maybe",
        "Yes": "opt_yes",
    }
    encountered = st.radio(
        t("demo_encountered"),
        enc_opts,
        format_func=lambda x: t(enc_labels[x]),
        index=None,
    )

    # Continue is disabled until every question has a value
    all_answered = all(v is not None for v in
                       [age, gender, year, prior_awareness, social_media, encountered])

    if not all_answered:
        st.caption(t("please_answer_all"))

    if st.button(t("continue_button"), type="primary", disabled=not all_answered):
        st.session_state.demographics = {
            "age_group": age,
            "gender": gender,
            "year_of_study": year,
            "prior_awareness": prior_awareness,
            "social_media_hours": social_media,
            "encountered_deepfake_before": encountered,
        }
        save_participant_row()
        advance_stage()


def render_video_test(stage_name: str):
    is_pre = stage_name == "pre_test"
    subfolder = "pre" if is_pre else "post"
    responses_key = "pre_test_responses" if is_pre else "post_test_responses"
    index_key = "pre_test_index" if is_pre else "post_test_index"

    videos = get_videos(subfolder)
    total = len(videos)
    idx = st.session_state[index_key]

    st.title(t("pretest_title") if is_pre else t("posttest_title"))

    if total == 0:
        st.error(t("no_videos_error").format(sub=subfolder))
        return

    st.progress(idx / total)
    st.caption(t("video_progress").format(i=idx + 1, n=total))

    video_path, correct_label = videos[idx]
    st.video(video_path)

    st.markdown(f"### {t('assessment_heading')}")

    rf_opts = ["Real", "Manipulated"]
    rf_labels = {"Real": "opt_real", "Manipulated": "opt_manipulated"}
    real_or_fake = st.radio(
        t("q_real_or_fake"),
        rf_opts,
        format_func=lambda x: t(rf_labels[x]),
        key=f"{stage_name}_rf_{idx}",
        index=None,
        horizontal=True,
    )

    manip_type = None
    if real_or_fake == "Manipulated":
        mt_opts = ["Deepfakes", "FaceSwap", "Face2Face", "NeuralTextures", "Not sure"]
        mt_labels = {
            "Deepfakes": None, "FaceSwap": None, "Face2Face": None, "NeuralTextures": None,
            "Not sure": "opt_not_sure",
        }

        def mt_display(x):
            key = mt_labels.get(x)
            return t(key) if key else x  # technical names stay in English

        manip_type = st.radio(
            t("q_manip_type"),
            mt_opts,
            format_func=mt_display,
            key=f"{stage_name}_type_{idx}",
            index=None,
        )

    confidence = st.slider(
        t("q_confidence"),
        min_value=1, max_value=5, value=3,
        help=t("confidence_help"),
        key=f"{stage_name}_conf_{idx}",
    )

    submit_disabled = real_or_fake is None or (
        real_or_fake == "Manipulated" and manip_type is None
    )

    if st.button(
        t("submit_button"),
        type="primary",
        disabled=submit_disabled,
        key=f"{stage_name}_submit_{idx}",
    ):
        final_answer = "Original" if real_or_fake == "Real" else manip_type
        binary_correct = (correct_label == "Original" and real_or_fake == "Real") or (
            correct_label != "Original" and real_or_fake == "Manipulated"
        )
        type_correct = final_answer == correct_label

        response = {
            "video_index": idx,
            "video_file": Path(video_path).name,
            "correct_label": correct_label,
            "answer_real_or_fake": real_or_fake,
            "answer_manip_type": manip_type,
            "participant_final_answer": final_answer,
            "binary_correct": binary_correct,
            "type_correct": type_correct,
            "confidence": confidence,
            "timestamp": datetime.now().isoformat(),
        }
        st.session_state[responses_key].append(response)
        phase = "pre" if is_pre else "post"
        save_response_row(phase, response)

        if idx + 1 < total:
            st.session_state[index_key] = idx + 1
            st.rerun()
        else:
            advance_stage()


def render_training():
    # Track sub-page (1..4) inside the training stage
    if "training_page" not in st.session_state:
        st.session_state.training_page = 1
    page = st.session_state.training_page
    total_pages = 4

    st.title(t("training_title"))
    st.caption(t(f"training_page_{page}_caption").format(page=page, total=total_pages))
    st.progress(page / total_pages)

    st.markdown(t(f"training_page_{page}_body"))

    # Button label depends on whether we're on the last page
    if page < total_pages:
        button_label = t("training_next_button")
    else:
        button_label = t("training_button")  # "Start post-test" wording

    if st.button(button_label, type="primary"):
        if page < total_pages:
            st.session_state.training_page = page + 1
            st.rerun()
        else:
            advance_stage()


def render_done():
    # Mark as completed exactly once (not on every rerun)
    if not st.session_state.get("completion_marked", False):
        mark_completed()
        st.session_state.completion_marked = True

    st.title(t("done_title"))
    st.balloons()
    st.markdown(
        f"{t('done_body')}\n\n"
        f"**{t('done_pid_label')}** `{st.session_state.participant_id}`"
    )

    pre = st.session_state.pre_test_responses
    post = st.session_state.post_test_responses
    pre_bin = sum(1 for r in pre if r["binary_correct"])
    post_bin = sum(1 for r in post if r["binary_correct"])
    pre_type = sum(1 for r in pre if r["type_correct"])
    post_type = sum(1 for r in post if r["type_correct"])

    col1, col2 = st.columns(2)
    col1.metric(t("score_pre_binary"), f"{pre_bin}/{len(pre)}")
    col2.metric(t("score_post_binary"), f"{post_bin}/{len(post)}", delta=post_bin - pre_bin)
    col1.metric(t("score_pre_type"), f"{pre_type}/{len(pre)}")
    col2.metric(t("score_post_type"), f"{post_type}/{len(post)}", delta=post_type - pre_type)

    st.markdown(f"---\n### {t('done_interview_title')}\n\n{t('done_interview_body')}")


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
    st.caption(t("sidebar_researcher"))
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
elif stage == "pre_test":
    render_video_test("pre_test")
elif stage == "training":
    render_training()
elif stage == "post_test":
    render_video_test("post_test")
elif stage == "done":
    render_done()
