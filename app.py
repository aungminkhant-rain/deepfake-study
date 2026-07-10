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
        "training_caption": "Take a few minutes to read this. Your post-test follows.",
        "training_body": """
---
### What is a Deepfake?
A deepfake is synthetic media — video, image, or audio — generated by AI, typically using
**Generative Adversarial Networks (GANs)** or **diffusion models**. What used to require
Hollywood-grade VFX can now be produced by anyone with a laptop and free open-source software.

---
### The Four Manipulation Techniques You Just Saw

**1. Deepfakes** — The whole face of the target person is *replaced* with someone else's face.
Look for: mismatched skin tone at the face edges, unnatural blinking, artifacts around hair.

**2. FaceSwap** — A computer-graphics based method that transfers a face onto a target
using 3D face models. Look for: rigid facial expressions, misaligned edges, inconsistent
lighting between the face and neck.

**3. Face2Face** — Only the *expressions* of the target's face are altered in real time,
driven by a source actor. The identity stays the same. Look for: mouth movements that don't
quite match the audio, over-smooth skin, jitter around the lips.

**4. NeuralTextures** — A learned rendering method that modifies mainly the mouth region.
Look for: teeth that flicker or blur, mouth interior that looks "painted on."

---
### How Deepfake Scams Trick You

Detection is only half the battle. Fraudsters exploit **psychology**, not just technology:

- **Authority bias** — a video call "from your CEO" telling you to wire funds urgently
- **Urgency & fear** — "Your account will be locked in 10 minutes"
- **Social proof** — a fake video of a trusted celebrity endorsing an investment scam
- **Emotional manipulation** — a cloned voice pretending to be a family member in distress

Real-world example: In 2019, a UK energy firm's CEO was tricked into wiring €220,000 to
fraudsters using an AI-cloned voice of his boss. In 2024, a Hong Kong finance worker paid
out $25 million after a video call where every "colleague" was a deepfake.

---
### Practical Defenses

1. **Verify through a second channel** — if a "boss" video-calls asking for money,
   hang up and call back on a known number.
2. **Slow down** — urgency is a red flag. Legitimate requests survive a 5-minute delay.
3. **Look for visual cues** — blinking rate, lip-sync, lighting inconsistencies,
   edges of face and hair.
4. **Agree a code word** with family for emergency phone requests.
5. **Report suspicious media** to your institution's IT team.

---
""",
        "training_button": "I've read this — start the post-test",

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
        "training_title": "လေ့လာမှုကဏ္ဍ - Deepfake နည်းပညာများကို နားလည်ခြင်း",
        "training_caption": "အောက်ပါအချက်အလက်များကို မိနစ်အနည်းငယ် အချိန်ပေး၍ ဖတ်ရှုပေးပါ။ ပြီးလျှင် Post-Test ကို ဆက်လက်ဖြေဆိုရပါမည်။",
        "training_body": """
---
### Deepfake ဆိုတာ ဘာလဲ။
Deepfake ဆိုတာ AI နည်းပညာ (အထူးသဖြင့် **Generative Adversarial Networks (GANs)** သို့မဟုတ် **Diffusion Models**) ကို အသုံးပြုပြီး အလိုအလျောက် ဖန်တီးထားတဲ့ ဗီဒီယို၊ ဓာတ်ပုံ သို့မဟုတ် အသံ (Synthetic Media) တွေကို ခေါ်တာ ဖြစ်ပါတယ်။ တစ်ချိန်က Hollywood အဆင့်မြင့် VFX Visual Effects တွေ သုံးမှရနိုင်မယ့် အရာတွေကို အခုအခါမှာတော့ Laptop တစ်လုံးနဲ့ အခမဲ့ Open-source Software တွေရှိရုံနဲ့ မည်သူမဆို ဖန်တီးလာနိုင်ပြီ ဖြစ်ပါတယ်။

---
### သင် ခုနက ကြည့်ခဲ့ရတဲ့ ပြုပြင်ဖန်တီးမှု နည်းပညာ ၄ မျိုး

**1. Deepfakes** — ပစ်မှတ်လူပုဂ္ဂိုလ်ရဲ့ မျက်နှာတစ်ခုလုံးကို အခြားတစ်ယောက်ရဲ့ မျက်နှာနဲ့ လုံးဝ *အစားထိုးပစ်တာ (Face Replacement)* ဖြစ်ပါတယ်။
*သတိထားကြည့်ရမည့်အချက်များ:* မျက်နှာဘေးဘောင် အနားစွန်းတွေမှာ အသားရောင် မသက်ဆိုင်ဘဲ ကွဲပြားနေတာ၊ မျက်တောင်ခတ်တာ မသဘာဝကျတာ၊ ဆံပင်ဝန်းကျင်မှာ AI Artifacts တွေ မှုန်ဝါးနေတာမျိုး တွေ့ရတတ်ပါတယ်။

**2. FaceSwap** — 3D Face Models တွေကို သုံးပြီး မျက်နှာတစ်ခုကို ကွန်ပျူတာဂရပ်ဖစ်နည်းနဲ့ နောက်တစ်ယောက်ဆီ ပြောင်းလဲပစ်တဲ့နည်း ဖြစ်ပါတယ်။
*သတိထားကြည့်ရမည့်အချက်များ:* မျက်နှာအမူအရာက တင်းမာတောင့်တင်းနေတာ၊ မျက်နှာအနားသတ်တွေ မကိုက်ညီတာ၊ မျက်နှာနဲ့ လည်ပင်းကြား အလင်းအမှောင် (Lighting) ကွဲလွဲနေတာမျိုး ရှိတတ်ပါတယ်။

**3. Face2Face** — ပစ်မှတ်လူရဲ့ ရုပ်သွင်ကို မပြောင်းလဲဘဲ၊ နောက်ထပ် သရုပ်ဆောင်တစ်ယောက်ရဲ့ လှုပ်ရှားမှုအတိုင်း *မျက်နှာအမူအရာ (Expressions)* ကိုပဲ Real-time လိုက်ပြောင်းတာ ဖြစ်ပါတယ်။
*သတိထားကြည့်ရမည့်အချက်များ:* စကားပြောသံနဲ့ နှုတ်ခမ်းလှုပ်ရှားမှု မကိုက်ညီတာ၊ အသားအရေက လွန်လွန်ကဲကဲ ချောမွေ့လွန်းနေတာ၊ နှုတ်ခမ်းတစ်ဝိုက် မှုန်ဝါးတုန်ခါနေတာမျိုး တွေ့ရတတ်ပါတယ်။

**4. NeuralTextures** — AI Machine Learning နည်းလမ်းကို သုံးပြီး အဓိကအားဖြင့် ပါးစပ်နဲ့ နှုတ်ခမ်းတစ်ဝိုက် ဧရိယာကို ပြုပြင်ဖန်တီးတဲ့ Rendering နည်းလမ်းဖြစ်ပါတယ်။
*သတိထားကြည့်ရမည့်အချက်များ:* သွားတွေက Flicker ဖြစ်ပြီး ဝါးသွားတာ၊ ပါးစပ်အတွင်းပိုင်းက သဘာဝမကျဘဲ ဆေးရောင်ခြယ်ထားသလို ဖြစ်နေတာမျိုး တွေ့ရတတ်ပါတယ်။

---
### Deepfake လိမ်လည်မှု (Scams) တွေက သင့်ကို ဘယ်လို လှည့်စားသလဲ။

Deepfake ကို နည်းပညာမျက်စိနဲ့တင် ကြည့်လို့မရပါဘူး။ လိမ်လည်သူတွေက နည်းပညာအပြင် **လူသားတွေရဲ့ စိတ်ပညာ (Psychology)** အားနည်းချက်ကိုပါ အသုံးချကြပါတယ်-

- **Authority Bias (ရာထူးအာဏာကို အသုံးချခြင်း)** — ကိုယ့်ကုမ္ပဏီက CEO က ကိစ္စအရေးကြီးလို့ဆိုပြီး ဗီဒီယိုကောလ် ခေါ်ကာ ငွေချက်ချင်းလွှဲခိုင်းတာမျိုး။
- **Urgency & Fear (အလောတကြီးဖြစ်အောင် ခြောက်လှန့်ခြင်း)** — "နောက် ၁၀ မိနစ်အတွင်း မလုပ်ရင် အကောင့်ပိတ်ခံရမယ်" ဆိုပြီး ဆောက်တည်ရာမရ ဖြစ်အောင် လုပ်တာမျိုး။
- **Social Proof (ယုံကြည်ရသူကို အသုံးချခြင်း)** — လူသိများတဲ့ အနုပညာရှင် ဒါမှမဟုတ် နာမည်ကြီးသူတစ်ဦးရဲ့ ရုပ်သံအတုနဲ့ ရင်းနှီးမြှုပ်နှံမှုလုပ်ဖို့ ဆွဲဆောင်တာမျိုး။
- **Emotional Manipulation (စိတ်ခံစားချက်ကို ကစားခြင်း)** — မိသားစုဝင်တစ်ယောက်ရဲ့ အသံကို ပုံတူပွား (Voice Clone) ပြီး ဒုက္ခရောက်နေလို့ အရေးပေါ် ပိုက်ဆံလွှဲခိုင်းတာမျိုး။

*လက်တွေ့ဖြစ်ရပ်တွဲ ဥပမာ:* ၂၀၁၉ ခုနှစ်က UK စွမ်းအင်ကုမ္ပဏီတစ်ခုရဲ့ CEO ဟာ သူ့ရဲ့အထက်လူကြီး အသံအတု (AI Voice Clone) နဲ့ လှည့်စားတာ ခံရပြီး ယူရို ၂၂၀,၀၀၀ လွှဲပေးခဲ့မိပါတယ်။ ၂၀၂၄ ခုနှစ်မှာလည်း ဟောင်ကောင်က ဘဏ္ဍာရေးဝန်ထမ်းတစ်ဦးဟာ ဗီဒီယိုကောလ်ထဲက လုပ်ဖော်ကိုင်ဖက်တွေအားလုံး Deepfake ဖြစ်နေမှန်းမသိဘဲ အမေရိကန်ဒေါ်လာ ၂၅ သန်းအထိ လိမ်လည်ခြင်း ခံခဲ့ရပါတယ်။

---
### လက်တွေ့ကျတဲ့ ကာကွယ်ရေးနည်းလမ်းများ

1. **အခြားလမ်းကြောင်းကနေ ထပ်ဆင့်အတည်ပြုပါ (Cross-check)** — အထက်လူကြီး ဒါမှမဟုတ် လုပ်ဖော်ကိုင်ဖက်က ဗီဒီယိုကောလ်နဲ့ ငွေတောင်းလာရင် ဖုန်းချလိုက်ပြီး မိမိသိထားတဲ့ ဖုန်းနံပါတ်အစစ်ဆီ ပြန်ခေါ်ပြီး အတည်ပြုပါ။
2. **လောမကြီးပါနဲ့** — အလျင်စလို ငွေလွှဲခိုင်းခြင်းသည် အဓိက သံသယဖြစ်ဖွယ် အချက်ဖြစ်သည်။ တရားဝင်ကိစ္စအစစ်အမှန်များသည် မိနစ်ပိုင်းမျှ စောင့်ဆိုင်းနိုင်ပါသည်။
3. **အမြင်အာရုံဆိုင်ရာ လက္ခဏာများကို စောင့်ကြည့်ပါ** — မျက်တောင်ခတ်နှုန်း၊ နှုတ်ခမ်းနဲ့ အသံ ကိုက်ညီမှု ရှိ/မရှိ၊ မျက်နှာဘေးပတ်ပတ်လည် အလင်းအမှောင်နဲ့ ဆံပင်အနားသတ်တွေကို သေချာကြည့်ပါ။
4. **မိသားစုအတွင်း Safe Word ထားရှိပါ** — အရေးပေါ် ဖုန်းဆက်ငွေတောင်းလာရင် အစစ် ဟုတ်/မဟုတ် သိနိုင်ဖို့ မိသားစုအချင်းချင်းပဲသိတဲ့ လျှို့ဝှက်ကုဒ်စကားလုံး သတ်မှတ်ထားပါ။
5. **သံသယဖြစ်ဖွယ် တွေ့ရှိပါက** ကျောင်း သို့မဟုတ် လုပ်ငန်းခွင်ရှိ IT Support အဖွဲ့ထံ ချက်ချင်း တင်ပြတိုင်ကြားပါ။

---
""",
        "training_button": "ဖတ်ရှုပြီးပါပြီ — Post-Test ကို စတင်မည်",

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
    st.title(t("training_title"))
    st.caption(t("training_caption"))
    st.markdown(t("training_body"))
    if st.button(t("training_button"), type="primary"):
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
