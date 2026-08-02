"""
Deepfake Awareness Study — Streamlit App (New 4-Section Design with Supabase)
GUSTO College | Unit 16 Computing Research Project
Author: Aung Min Khant (TJ05666)

Study flow: Language → Welcome → Consent → Section 1 (Demographics) 
            → Section 2 (Awareness Survey) → Section 3 (Expanded Training) 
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
            "3. **Section 3:** Educational Training Module (Detailed Guide)\n"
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
        "opt_year_1": "HND Year 1 (Level 4)",
        "opt_year_2": "HND Year 2 (Level 5)",
        "opt_year_3": "Cohort (Level 6)",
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

        # Section 3 Training (EXPANDED CONTENT)
        "sec3_title": "Section 3: Awareness Training Module",
        "training_next_button": "Next Page →",
        "training_finish_button": "I have completed reading — Proceed to Section 4 Test",
        "training_page_1_caption": "Page {page} of {total} — Fundamentals & Technical Creation Mechanisms",
        "training_page_1_body": """
### 1. What is Synthetic Media & Deepfake?
A **Deepfake** is AI-synthesized media (video, image, or audio) created by manipulating existing footage or generating entirely new synthetic human representations. Unlike traditional Photoshop or CGI requiring manual editing, AI deepfakes automate the process using deep learning algorithms.

---
### 2. Deep Technical Creation Mechanisms
* **Generative Adversarial Networks (GANs):** Consists of two neural networks battling each other:
  1. *Generator:* Creates fake images from random noise attempting to fool the detector.
  2. *Discriminator:* Evaluates image authenticity against thousands of real training images.
  3. *Result:* Over millions of training iterations, the generator learns to produce photorealistic fakes that bypass visual detection.
* **Autoencoders (Encoder-Decoder Architecture):** Extracts facial features (e.g., expressions, eye angles, lighting) from a source face and reconstructs them onto a target person's face.
* **Diffusion Models:** The latest paradigm behind tools like DALL-E 3 and Sora, generating high-definition video frames by progressively removing Gaussian noise.

---
### 3. Escalating Threat Landscape
Commercial AI tools and open-source GitHub repositories have democratized deepfake creation. Anyone with a mid-range GPU or cloud subscription can generate realistic facial swaps or voice clones in minutes, eliminating the technical barrier to entry.
""",
        "training_page_2_caption": "Page {page} of {total} — Forensic Classification of 4 Manipulation Types",
        "training_page_2_body": """
### FaceForensics++ Scientific Classification Matrix

The benchmark study *FaceForensics++* categorizes video facial manipulations into 4 specific techniques. Understanding these differences is crucial for practical identification:

---
#### 1. Deepfakes (Learning-Based Full Face Replacement)
* **How it works:** Replaces the entire facial area within the bounding box using deep neural networks trained on two individuals.
* **Key Artifacts:** Edge blurring around the jawline/hairline, mismatched skin tone transitions, abnormal eye blinking rates, or flickering teeth.

---
#### 2. FaceSwap (Computer Graphics Bounding Swap)
* **How it works:** A traditional 3D graphics model transfers facial feature landmarks (eyes, nose, mouth) onto another person's head without deep neural network training.
* **Key Artifacts:** Rigid "mask-like" expressions, unnatural lighting/color transitions between the neck and face, and misaligned facial borders when turning the head.

---
#### 3. Face2Face (Real-Time Facial Expression Re-enactment)
* **How it works:** An actor's facial expressions drive and control the target person's face in real-time. The target's identity remains intact, but their speech and emotion are manipulated.
* **Key Artifacts:** Lip-sync desynchronization (audio doesn't match mouth movement), unnatural warping around the cheekbones, and over-smoothed skin texture.

---
#### 4. NeuralTextures (Neural Rendering Lip-Syncing)
* **How it works:** Modifies only the mouth interior and lip regions using neural textures to match modified audio tracks.
* **Key Artifacts:** Blurry or flickering teeth, unnatural tongue rendering, and static cheek expressions while speaking.
""",
        "training_page_3_caption": "Page {page} of {total} — Psychological Manipulation & Real-World Fraud Vectors",
        "training_page_3_body": """
### Psychological Exploitation in Deepfake Fraud

Deepfake cybercrimes rarely rely solely on technical perfection; they exploit **human cognitive biases** and emotional vulnerabilities:

1. **Authority Bias:** Victims comply with commands from perceived figures of authority (CEOs, professors, university directors) without double-checking legitimacy.
2. **Artificial Urgency & Fear:** Scammers fabricate high-stress scenarios ("Your account will be permanently terminated in 10 minutes!") to bypass logical evaluation.
3. **Trust & Affection Exploitation:** Synthetic voice clones simulate family members or close friends claiming to be in an emergency, triggering panic-driven actions.
4. **Social Proof:** Fake endorsements by trusted public figures lower the victim's guard in investment scams.

---
### Documented Corporate & Individual Attack Vectors

* 📌 **2019 UK Energy Firm CEO Scam:** Fraudsters cloned the voice of a German CEO over a phone call, tricking the UK executive into transferring **€220,000** to a fraudulent account.
* 📌 **2024 Hong Kong US$25M Video Conference Fraud:** A finance clerk joined a video call where **every single colleague and the CFO were AI deepfakes**, resulting in multiple unauthorized transfers totaling **US$25 Million**.
* 📌 **Academic & Student Sextortion Scams:** Malicious actors harvest public social media photos to generate non-consensual synthetic images, extortionately targeting young adults.
""",
        "training_page_4_caption": "Page {page} of {total} — Multi-Layered Defensive Framework & Verification Habits",
        "training_page_4_body": """
### Multi-Layered Defense & Verification Protocol

To effectively safeguard yourself against deepfake fraud, implement this 5-step operational protocol:

---
#### 1. Out-of-Band Secondary Channel Verification 📞
* **Rule:** Never execute financial transactions or credential shares based on an incoming video call or audio message.
* **Action:** Hang up immediately and contact the individual via a trusted, pre-verified number or separate communication platform (e.g., direct phone call).

---
#### 2. Visual & Auditory Forensic Inspection Checklist 🔍
* **Profile Turn Test:** Ask a suspicious video caller to turn their face 90 degrees sideways. Deepfake models struggle to render side profiles accurately.
* **Lighting Check:** Inspect whether shadows on the cheeks match the background light sources.
* **Blinking & Lip Sync:** Look for static eyes, unnatural blinking, or teeth that appear as a blurred white block.

---
#### 3. Establish Emergency Duress Passphrases 🔐
* Establish a private, offline passphrase with your family and trusted colleagues. If a "relative" calls asking for emergency funds, demand the secret phrase.

---
#### 4. Enforce the "Pause & Verify" Mindset 🐢
* Recognize artificial urgency as an immediate indicator of compromise. Legitimate institutional requests can always withstand a 5-minute verification delay.

---
#### 5. Incident Escalation & Reporting 🚨
* Report suspected synthetic media targeting your institution to GUSTO IT/Security administrators or local cyber crime response units immediately.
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

        # Sidebar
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
            "3. **Section 3:** Deepfake အကြောင်း အသေးစိတ် သင်ခန်းစာ (Training Module)\n"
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
        "opt_year_1": "HND Year 1 (Level 4)",
        "opt_year_2": "HND Year 2 (Level 5)",
        "opt_year_3": "Cohort (Level 6)",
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

        # Section 3 (EXPANDED BURMESE CONTENT)
        "sec3_title": "Section 3: Deepfake အသိပညာပေး သင်ခန်းစာ",
        "training_next_button": "နောက်တစ်မျက်နှာ →",
        "training_finish_button": "ဖတ်ရှုပြီးပါပြီ — Section 4 ဗီဒီယိုစမ်းသပ်မှုသို့ သွားမည်",
        "training_page_1_caption": "စာမျက်နှာ {page} / {total} — အခြေခံသဘောတရားနှင့် နည်းပညာရပ်ဆိုင်ရာ ဖန်တီးပုံများ",
        "training_page_1_body": """
### 1. Synthetic Media နှင့် Deepfake ဆိုသည်မှာ အဘယ်နည်း
**Deepfake** ဆိုသည်မှာ AI နည်းပညာ (Artificial Intelligence) ကို အသုံးပြု၍ ရှိပြီးသား ဗီဒီယို၊ ဓာတ်ပုံ သို့မဟုတ် အသံများကို ပြုပြင်ဖန်တီးထားခြင်း သို့မဟုတ် လူအစစ်နှင့် တူသော ရုပ်ပုံအသစ်များကို ဖန်တီးထားသည့် Synthetic Media ဖြစ်ပါသည်။ Photoshop သို့မဟုတ် CGI ကဲ့သို့ လူက ကိုယ်တိုင် ပြင်ဆင်ရန် မလိုဘဲ AI Algorithm များက အလိုအလျောက် ရင်းနှီးစွာ ဖန်တီးပေးခြင်း ဖြစ်ပါသည်။

---
### 2. နည်းပညာရပ်ဆိုင်ရာ ဖန်တီးပုံ Mechanism များ
* **Generative Adversarial Networks (GANs):** AI ကွန်ရက် နှစ်ခုကို ယှဉ်ပြိုင်ခိုင်းသည့် နည်းလမ်းဖြစ်ပါသည်-
  1. *Generator (ဖန်တီးသူ):* ဓာတ်ပုံအတုများကို စတင်ဖန်တီးပြီး Detector ကို လှည့်စားရန် ကြိုးစားသည်။
  2. *Discriminator (စစ်ဆေးသူ):* ဓာတ်ပုံအစစ် ထောင်ပေါင်းများစွာနှင့် နှိုင်းယှဉ်၍ အတုဟုတ်မဟုတ် စစ်ဆေးသည်။
  3. *ရလဒ်:* အကြိမ်ပေါင်း သန်းပေါင်းများစွာ လေ့ကျင့်ပြီးနောက် Generator သည် မျက်စိဖြင့် မခွဲခြားနိုင်လောက်အောင် အစစ်နှင့် တူသော အတုများကို ဖန်တီးလာနိုင်ပါသည်။
* **Autoencoders (Encoder-Decoder Architecture):** လူတစ်ဦး၏ မျက်နှာအမူအရာ၊ အလင်းအမှောင်နှင့် ဒေါင့်များကို Extract လုပ်ယူပြီး အခြားသူတစ်ဦး၏ မျက်နှာပေါ်သို့ အစားထိုး တည်ဆောက်ခြင်း ဖြစ်ပါသည်။
* **Diffusion Models:** DALL-E 3 နှင့် Sora ကဲ့သို့သော AI Tool များ၏ နောက်ကွယ်မှ နည်းလမ်းသစ်ဖြစ်ပြီး Pixel များထဲမှ Noise များကို တဖြည်းဖြည်း သန့်စင်ပေးခြင်းဖြင့် အဆင့်မြင့် ဗီဒီယိုများကို ဖန်တီးပေးပါသည်။

---
### 3. အန္တရာယ် မြင့်မားလာရသည့် အကြောင်းအရင်း
ယခုအခါ အခမဲ့ အသုံးပြုနိုင်သော Open-source AI Tool များ ပေါများလာသည့်အတွက် နည်းပညာ အထူးမသိသူများပင်လျှင် မိနစ်ပိုင်းအတွင်း မျက်နှာအစားထိုးခြင်းနှင့် အသံတုပြုလုပ်ခြင်းများကို Laptop တစ်လုံးဖြင့် အလွယ်တကူ ပြုလုပ်လာနိုင်ကြပါသည်။
""",
        "training_page_2_caption": "စာမျက်နှာ {page} / {total} — မျက်နှာ ပြုပြင်နည်း ၄ မျိုး (FaceForensics++)",
        "training_page_2_body": """
### FaceForensics++ ၏ သိပ္ပံနည်းကျ ခွဲခြားမှု ၄ မျိုး

*FaceForensics++* သုတေသနတွင် Deepfake ဗီဒီယိုများကို နည်းပညာ ၄ မျိုးဖြင့် ခွဲခြားထားပါသည်။ ယင်းတို့ကို ခွဲခြားသိမြင်နိုင်ရန် အလွန် အရေးကြီးပါသည်-

---
#### 1. Deepfakes (Full Face Replacement)
* **ပြုလုပ်ပုံ:** Deep Neural Network ကို အသုံးပြု၍ ပစ်မှတ်လူ၏ မျက်နှာတစ်ခုလုံးကို အခြားသူတစ်ဦး၏ မျက်နှာဖြင့် အစားထိုးခြင်း ဖြစ်သည်။
* **သတိပြုရန် လက္ခဏာများ:** မေးရိုး သို့မဟုတ် ဆံပင်အစွန်းများတွင် မှုန်ဝါးနေခြင်း၊ အသားရောင် အကူးအပြောင်း မသဘာဝကျခြင်း၊ မျက်တောင်မခတ်ခြင်း သို့မဟုတ် သွားများ ပုံစံပျက်နေခြင်း။

---
#### 2. FaceSwap (3D Graphics Swap)
* **ပြုလုပ်ပုံ:** Deep Learning မဟုတ်ဘဲ 3D Computer Graphics Model ကို သုံး၍ မျက်နှာအစိတ်အပိုင်းများကို အခြားသူပေါ်သို့ ကူးပြောင်းခြင်း ဖြစ်သည်။
* **သတိပြုရန် လက္ခဏာများ:** မျက်နှာအမူအရာများ တင်းမာစိမ်းကားနေခြင်း (Frozen Expression)၊ ခေါင်းလှည့်ချိန်တွင် မျက်နှာဘေးအနားစွန်းများ မကိုက်ညီခြင်း၊ လည်ပင်းနှင့် မျက်နှာ အလင်းရောင် ကွဲပြားနေခြင်း။

---
#### 3. Face2Face (Real-Time Facial Expression Re-enactment)
* **ပြုလုပ်ပုံ:** ပစ်မှတ်လူ၏ ရုပ်ရည်ကို မပြောင်းဘဲ သရုပ်ဆောင်တစ်ဦး၏ မျက်နှာအမူအရာနှင့် နှုတ်ခမ်းလှုပ်ရှားမှုကိုသာ Real-time အစားထိုး ခိုင်းစေခြင်း ဖြစ်သည်။
* **သတိပြုရန် လက္ခဏာများ:** အသံနှင့် ပါးစပ်လှုပ်ရှားမှု မကိုက်ညီခြင်း (Lip-sync mismatch)၊ ပါးပြင်နှင့် နှုတ်ခမ်းဝန်းကျင်တွင် အတုပြုလုပ်ထားသော တုန်ခါမှုများ ရှိနေခြင်း။

---
#### 4. NeuralTextures (Neural Rendering Lip-Syncing)
* **ပြုလုပ်ပုံ:** ပါးစပ်အတွင်းပိုင်းနှင့် နှုတ်ခမ်းဧရိယာကိုသာ အသံအသစ်နှင့် ကိုက်ညီအောင် AI Neural Texture ဖြင့် ပြင်ဆင်ခြင်း ဖြစ်သည်။
* **သတိပြုရန် လက္ခဏာများ:** သွားများ မှုန်ဝါးခြင်း သို့မဟုတ် အရောင်ပြောင်းခြင်း၊ စကားပြောနေချိန်တွင် ပါးပြင်အမူအရာများ သဘာဝမကျဘဲ ငြိမ်နေခြင်း။
""",
        "training_page_3_caption": "စာမျက်နှာ {page} / {total} — စိတ်ပညာဆိုင်ရာ လှည့်ကွက်များနှင့် လက်တွေ့ လိမ်လည်မှုများ",
        "training_page_3_body": """
### စိတ်ပညာဆိုင်ရာ လှည့်ကွက်များ (Human Vulnerabilities)

Deepfake လိမ်လည်မှုများသည် နည်းပညာတစ်ခုတည်းမကဘဲ **လူသားတို့၏ စိတ်ပညာဆိုင်ရာ အားနည်းချက်များ** ကို အသုံးချကြသည်-

1. **Authority Bias (အာဏာပိုင်မှုကို ယုံကြည်ခြင်း):** CEO သို့မဟုတ် ကျောင်းအုပ်ကြီး ကဲ့သို့သော ရာထူးကြီးသူများ၏ ဗီဒီယို/အသံကို သုံး၍ ခိုင်းစေသည့်အခါ မစစ်ဆေးဘဲ ချက်ချင်း လိုက်နာတတ်ကြသည်။
2. **Artificial Urgency & Fear (အရေးပေါ် ကြောက်ရွံ့မှု ဖန်တီးခြင်း):** "၁၀ မိနစ်အတွင်း မလုပ်ရင် အကောင့်ပိတ်မယ်" ဟု ခြိမ်းခြောက်ကာ စဉ်းစားဆင်ခြင်နိုင်စွမ်းကို ပိတ်ဆို့ပစ်သည်။
3. **Emotional Manipulation (စိတ်ခံစားချက်ကို ကစားခြင်း):** မိသားစုဝင်များ ဒုက္ခရောက်နေသည်ဟု အသံတုဖြင့် အရေးပေါ် ငွေတောင်းခံကာ ကြောက်ရွံ့စိုးရိမ်စိတ်ကို အသုံးချသည်။
4. **Social Proof (ယုံကြည်ရသူများကို သုံးခြင်း):** ထင်ရှားကျော်ကြားသူများ၏ Deepfake ဗီဒီယိုများဖြင့် ရင်းနှီးမြှုပ်နှံမှု လိမ်လည်ခြင်း။

---
### လက်တွေ့ဖြစ်ရပ် ဥပမာများ

* 📌 **၂၀၁၉ UK Energy Firm CEO Scam:** လိမ်လည်သူများသည် ဂျာမန် CEO ၏ အသံတု (AI Voice Clone) ကို သုံး၍ ဖုန်းဆက်ကာ UK ကုမ္ပဏီအရာရှိထံမှ **ယူရို ၂၂၀,၀၀၀** ကို လိမ်လည်ယူဆောင်ခဲ့သည်။
* 📌 **၂၀၂၄ Hong Kong US$25M Video Conference Fraud:** ဘဏ္ဍာရေးဝန်ထမ်းတစ်ဦးသည် Video Call တွင် ပါဝင်ခဲ့ရာ **ခေါ်ဆိုမှုအတွင်းရှိ လုပ်ဖော်ကိုင်ဖက် တိုင်းသည် AI Deepfake များ** ဖြစ်နေခဲ့ပြီး **ဒေါ်လာ ၂၅ သန်း** လွှဲပြောင်းပေးခဲ့ရသည်။
* 📌 **ကျောင်းသား/လူငယ်များအား ခြိမ်းခြောက်ခြင်း:** Social Media ပေါ်ရှိ ဓာတ်ပုံများကို ယူ၍ မဖွယ်မရာ AI ရုပ်ပုံအတုများ ဖန်တီးကာ ငွေကြေးခြိမ်းခြောက်ခြင်းများ ဖြစ်ပွားလျက်ရှိသည်။
""",
        "training_page_4_caption": "စာမျက်နှာ {page} / {total} — လက်တွေ့ ကာကွယ်ရေးနှင့် စစ်ဆေးနည်းများ",
        "training_page_4_body": """
### လက်တွေ့ ကာကွယ်ရေး လမ်းညွှန်ချက် ၅ ချက်

Deepfake လိမ်လည်မှုများမှ ကာကွယ်ရန် အောက်ပါ အလေ့အကျင့်များကို မပျက်မကွက် ပြုလုပ်ပါ-

---
#### 1. အခြား လမ်းကြောင်းမှ အတည်ပြုပါ (Secondary Channel Verification) 📞
* **နည်းလမ်း:** ဝင်လာသော Video Call သို့မဟုတ် အသံဖိုင်ဖြင့် ငွေလွှဲခိုင်းပါက ဖုန်းချလိုက်ပြီး မိမိသိရှိထားသော **အတည်ပြုပြီး ဖုန်းနံပါတ်အစစ်** သို့ ပြန်လည်ဆက်သွယ်ပါ။

---
#### 2. အမြင်အာရုံ လက္ခဏာများကို စစ်ဆေးပါ (Visual Inspection Checklist) 🔍
* **Profile Turn Test:** သံသယရှိပါက ဗီဒီယိုပြောနေသူကို ဘေးသို့ ၉၀ ဒီဂရီ လှည့်ပြခိုင်းပါ။ Deepfake Model များသည် ဘေးစောင်းရုပ်ပုံများကို သဘာဝကျအောင် မဖန်တီးနိုင်ကြပါ။
* **အလင်းရောင်နှင့် မျက်တောင်ခတ်မှု:** ပါးပြင်ပေါ်ရှိ အလင်းရောင် မသဘာဝကျခြင်း၊ မျက်တောင်မခတ်ခြင်း သို့မဟုတ် သွားများ မှုန်ဝါးနေခြင်းကို စစ်ဆေးပါ။

---
#### 3. မိသားစု လျှို့ဝှက်စကားလုံး သတ်မှတ်ပါ (Emergency Passphrase) 🔐
* မိသားစုဝင်များနှင့် လျှို့ဝှက်စကားလုံး (Code Word) သတ်မှတ်ထားပါ။ အရေးပေါ် ငွေတောင်းဆိုပါက ယင်း Code Word ကို မေးပါ။

---
#### 4. "Pause & Verify" အလေ့အကျင့် မွေးမြူပါ 🐢
* အရေးပေါ် လုပ်ဆောင်ခိုင်းခြင်းသည် လိမ်လည်မှု၏ အဓိက လက္ခဏာဖြစ်သည်။ တရားဝင် တောင်းဆိုမှုများသည် မိနစ်ပိုင်းမျှ စောင့်ဆိုင်းနိုင်ပါသည်။

---
#### 5. သံသယရှိပါက ချက်ချင်း တိုင်ကြားပါ 🚨
* မိမိကျောင်း သို့မဟုတ် အဖွဲ့အစည်းကို ပစ်မှတ်ထားသော Deepfake များကို တွေ့ရှိပါက GUSTO IT/Security တာဝန်ရှိသူများထံ ချက်ချင်း အသိပေးပါ။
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

        # Sidebar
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
    
    # UPDATED GUSTO YEAR OPTIONS HERE
    year = st.selectbox(t("demo_year"), ["HND Year 1 (Level 4)", "HND Year 2 (Level 5)", "Cohort (Level 6)"], index=None, placeholder=t("select_placeholder"))
    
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
            save_to_supabase()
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