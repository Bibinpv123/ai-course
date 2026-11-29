# Analysis: Top 5 Ways Small Clinics in India Use AI Today

**Analyst:** data-analyst
**Date:** 2026-11-29
**Inputs:** `output/01-plan.md` (plan) and `output/02-findings.md` (findings F1–F47)
**Rule followed:** I used only the findings I was given. I did not add new facts or search the web.

---

## The short answer

| Rank | Use of AI | Confidence | Who the evidence is really about |
|---|---|---|---|
| 1 | AI scribes: voice to notes and prescriptions | Medium | Mostly private doctors (vendor figures), plus hospitals and public facilities |
| 2 | General AI chatbots (like ChatGPT) for medical reference | Medium | Clinicians in India in general (surveys) |
| 3 | AI reading of X-rays, ECGs and other scans | Low for small clinics (medium for public programmes) | Mostly public programmes and hospitals; a few private dental clinics and labs (vendor claims) |
| 4 | WhatsApp and Indian-language patient chatbots | Low | Vendor products said to be sold to clinics; no proof of real clinic use |
| 5 | AI diagnosis suggestions during consultations | Low for small clinics (high for public sector) | Public health centres only (eSanjeevani) |

**Big warning first:** No finding counts how many *small clinics* use any kind of AI, and no named small clinic reports results from using AI (F47, Gaps 1–2). So this list is really "the most likely uses, based on weak evidence." It is not a measured ranking.

---

## Step 1: Grouping the findings into themes

I sorted all 47 findings into themes and merged duplicates (for example, F1, F2 and F3 all describe Eka Care's scribe, so they count as one source family).

| Theme | Findings in it | Notes on merging |
|---|---|---|
| A. AI scribes (voice to notes/prescriptions) | F1, F2, F3, F4, F5, F6, F7, F8, F9, F15 (EpikVoice part), F47 (Hamari Health, Nutrolis) | F1–F3 are one company (Eka Care). F8 is old. F22 and F44 are limits on this theme. |
| B. General AI chatbots for doctors (ChatGPT-style) | F18, F19, F20, F21, F38, F41 | F18–F21 and F38 all come from **one survey series** (Elsevier), so they count as one source, not five. F41 is old and small. |
| C. AI reading of scans and tests | F10, F11, F12, F13, F14, F15 (X-ray AI part), F16, F46 | Includes chest X-ray for TB, ECG, dental X-ray, eye screening and lab microscopy. Merged because they all do the same job: AI looks at an image or signal and flags problems. |
| D. WhatsApp and Indian-language patient chatbots | F3 (MedAssist bot), F24, F33, F34, F35, F36, F37, F39, F45 | F33 and F39 are the same named clinic. F37 is about patients, not clinics. |
| E. AI diagnosis suggestions (decision support) | F25, F26, F27, F28, F23 (attitudes), F21 (basic decision support with general tools) | F25–F28 are all eSanjeevani. |
| F. Claims and billing AI | F17, F5 (mention) | Runs at insurers, not clinics. |
| G. Government voice-call outreach | F32 | Government to citizens; no clinics involved. |

Background only (rules, money, setting): F22, F29, F30, F31, F40, F42, F43, F44, F47.

---

## Step 2: Scoring each theme

**How I scored.** Each of the plan's 5 criteria gets a score from 1 (very weak) to 5 (very strong). The plan says to use the criteria "in this order," so the first one (proof of real use in small clinics) is the most important. To reflect that, **criterion 1 counts double** in the total. If two themes tie, the one with the higher criterion 1 score ranks higher.

Maximum possible total = 30.

### Score table

| Theme | 1. Proof in small clinics (x2) | 2. How widely used | 3. Fit for small clinics | 4. Recent | 5. Independent sources | **Total** |
|---|---|---|---|---|---|---|
| A. AI scribes | 3 (=6) | 3 | 4 | 5 | 3 | **21** |
| B. General AI chatbots | 2 (=4) | 4 | 5 | 5 | 2 | **20** |
| C. Scan and test reading | 2 (=4) | 3 | 3 | 4 | 4 | **18** |
| D. WhatsApp patient chatbots | 2 (=4) | 2 | 5 | 4 | 2 | **17** |
| E. Diagnosis suggestions | 1 (=2) | 4 | 2 | 5 | 4 | **17** |
| F. Claims and billing | 1 (=2) | 2 | 1 | 4 | 1 | **10** |
| G. Government voice calls | 1 (=2) | 3 | 1 | 5 | 1 | **12** |

D and E tie at 17. D ranks higher because it scores higher on criterion 1.

---

## Step 3: The ranked top 5

### 1. AI scribes: voice to notes and prescriptions

**What it is, in plain words:** The doctor talks to the patient as usual. An app on a phone or tablet listens, then writes up the notes and the prescription. Many of these tools work in Hindi and other Indian languages, even when people mix languages. The doctor checks and approves it.

**Real examples from the findings:** EkaScribe by Eka Care (F1–F3), HALO by HealthPlix built with Sarvam AI (F4), VoiceRx in TatvaPractice (F7), EpikVoice by epikdoc for dentists (F15), O-Health and Plenome's Ashwin AI (F9), Augnito (F8, old), Hamari Health and Nutrolis (F47, no results).

**Strongest numbers:**
- "More than 1,000 doctors in private practice" use EkaScribe (F1, company figure reported by AIM). This is the **only user count clearly about private practice** in all the findings.
- "1Mn+ EkaScribe sessions" and "90K+ doctors onboarded" (F3, Eka Care's own website).
- "More than 50,000 consultations" on HALO; "approximately 5 minutes saved per consultation"; "97%+ accuracy" (F4, vendor case study).
- A Bain case study: "more than 100,000 prescriptions," with "roughly 90%" needing no edits (F6, probably a hospital).
- Bain names ambient scribing as one of the main areas of real value right now (F5).
- The national health agency (NHA) chose EkaCare's scribe for public facilities in November 2026 (F2).

**Scores and reasons:**
- Proof in small clinics: **3**. Real private-practice doctors use it, but every count comes from the companies, and none names a small clinic.
- How widely used: **3**. Thousands of doctors claimed, but HALO's 50,000 consultations are tiny next to HealthPlix's 1.5 lakh a day (F4), and most small hospitals still use paper records (F22).
- Fit for small clinics: **4**. Works on a phone, in Indian languages, saves time. But it needs some digital records system, and recording patients needs consent under the privacy law (F44).
- Recent: **5**. Most sources are from 2026 (F1, F2, F4, F5, F6).
- Independent sources: **3**. Several separate companies, a news outlet and Bain. But no independent study and no survey.

**Who the evidence is about:** A mix. F1 is about **private-practice doctors** (good). F2 is about **public facilities**. F6 is probably a **hospital**. F3 mixes clinics and hospitals.

**Confidence: Medium.** Several separate companies say private doctors use it, and an independent report (Bain) agrees it is a leading use. But all user numbers come from the companies themselves, nobody says how many users are active, and the low use of digital records in small facilities (F22) suggests the real reach is small.

---

### 2. General AI chatbots (like ChatGPT) for medical reference

**What it is, in plain words:** Doctors use free, general AI tools such as ChatGPT on their phones to look up drug information, check facts, learn, write patient handouts, or help with notes. These tools were not made for medicine.

**Real examples from the findings:** ChatGPT and other "general-purpose tools" (F21, F41). No other tool names are given.

**Strongest numbers:**
- "Over 40%" of Indian clinicians used AI for work in 2025, up from "12%" the year before (F18, Elsevier survey; India sample of 275).
- "Nearly 41%" in 2025, up from "26% in 2024" (F19, Elsevier press release). **This conflicts with F18.**
- "42%" in 2026 (F20) or "48%" in 2026 (F21), from the same Elsevier report. **These conflict.**
- Of Indian doctors who use AI, "54%" frequently or always rely on general tools, while "26%" regularly use clinical-specific tools (F21).
- Elsevier itself says clinicians "are turning to general-purpose AI tools that may not be designed or validated for healthcare" (F21, Elsevier press release, no numbers).

**Scores and reasons:**
- Proof in small clinics: **2**. Surveys show real use, but by "clinicians in India" in general. There is no split for small clinics.
- How widely used: **4**. Roughly 4 in 10 clinicians use AI, and general tools are the most common kind (F18–F21).
- Fit for small clinics: **5**. Free or cheap, on a phone, no setup.
- Recent: **5**. 2025 and 2026 surveys.
- Independent sources: **2**. Many write-ups, but they all come from **one survey series** (Elsevier). F41 is a small, old study (2024) that points the same way.

**Who the evidence is about:** **Clinicians in general** (doctors and nurses, any setting).

**Confidence: Medium.** The survey is large and repeated each year, and the finding that general tools dominate is clear. But the headline numbers disagree between reports (42% vs 48%; 12% vs 26%), the India sample is small (275) or not stated, and nothing shows this is true for small clinics in particular.

---

### 3. AI reading of X-rays, ECGs and other scans

**What it is, in plain words:** AI software looks at a chest X-ray, ECG, dental X-ray, eye photo or lab slide and flags anything that looks wrong. A human then decides. It helps where there is no specialist on site.

**Real examples from the findings:** Qure.ai for chest X-rays (F10, F11), DeepTek for TB (F12), Tricog and Omron "CardioCheck" for ECGs (F13), epikdoc XRAY AI and Muskan.AI for dental clinics (F15), SigTuple AI100 for blood and urine slides (F16), diabetic eye screening tools (F14).

**Strongest numbers:**
- Delhi TB programme: "1,68,568" people screened at 3,566 camps; AI flagged "18,377"; "877" confirmed TB (F10, peer-reviewed study in the *Indian Journal of Tuberculosis*, 2026). Some sites were private facilities, but only as venues.
- An estimated "35% increase in TB detection" in Maharashtra (F11, Qure.ai's own report).
- "More than 100" dental clinics connected and "more than 1.8 million" AI X-ray reads (F15, paid press release, November 2025). **This is the closest evidence to small private clinics in this theme.**
- Tricog: "about 12,000 hospitals" (F13) vs an older "2,000 ECG diagnosis points" (F13). **These conflict.**
- Bain lists "targeted diagnostic reading" as a main value area (F5).

**Scores and reasons:**
- Proof in small clinics: **2**. Only vendor claims (dental clinics, F15; Tricog in diagnostic clinics, F13). The strong evidence is from public programmes.
- How widely used: **3**. Large in public TB programmes; unknown in private small clinics.
- Fit for small clinics: **3**. Needs an X-ray or ECG machine, so it suits diagnostic centres, dental clinics and labs better than a single-doctor GP clinic.
- Recent: **4**. F10, F11 and F15 are recent; F12, F16 and F46 are old.
- Independent sources: **4**. A peer-reviewed study (F10), a peer-reviewed eye study (F14), Bain (F5), and several separate vendors.

**Who the evidence is about:** Mostly **public facilities and programmes** (F10, F11, F14) and **hospitals** (F13, F16). Only F15 (dental) is about small private clinics, and it is a paid press release.

**Confidence: Low for small clinics; medium for public programmes.** The technology clearly works at scale in government TB screening. But almost nothing shows small private clinics using it, and AI flags many people who turn out not to have the disease (F10: 877 confirmed out of 18,377 flagged; F46: about 26% confirmed in Mumbai, old).

---

### 4. WhatsApp and Indian-language patient chatbots

**What it is, in plain words:** An AI bot on WhatsApp answers patients' messages, books appointments, sends reminders and answers common questions, often in Indian languages or by voice. By law it cannot give a medical consultation; a registered doctor must do that (F45).

**Real examples from the findings:** Eka Care's MedAssist Agent Bot (F3), AiSensy, Edesy and CallMissed (F34), Sarvam Samvaad on WhatsApp (F35), CataractBot by Microsoft Research (F36, in a large eye hospital).

**Strongest numbers:**
- "8Mn+" MedAssist Agent Bot conversations (F3, Eka Care website; does not say if these are on WhatsApp or from small clinics).
- One vendor plan costs "₹3,500 a month"; vendors claim "20+" or "22+" Indian languages (F34, snippets).
- A named Coimbatore children's clinic handles "100 to 150 messages" a day on WhatsApp and connects to "over 12,000 patients a year," **but uses a human assistant, not AI** (F33).
- "61%" of Indians would rather get instant AI or online answers than wait for a doctor (F37, BCG survey of patients).

**Scores and reasons:**
- Proof in small clinics: **2**. Products exist and are sold to clinics, and one vendor gives a conversation count. But the only named small clinic does **not** use AI (F33).
- How widely used: **2**. No user counts at all, except one vendor's conversation number.
- Fit for small clinics: **5**. WhatsApp is already central to small-clinic work (F33), it is cheap (F34), and it works in Indian languages.
- Recent: **4**. 2026 or undated vendor pages; the named clinic blog is January 2025.
- Independent sources: **2**. Mostly vendor pages read only as snippets. Bain actually says chatbots add little value so far (F5).

**Who the evidence is about:** **Vendor products aimed at small clinics.** The patient survey (F37) is about **patients**. The named clinic (F33) is a **small private clinic, but without AI**.

**Confidence: Low.** There is a strong need and many products, but almost no proof of real use. Most findings here are snippets only (F24, F34, F35, F36), and an independent report (Bain, F5) says chatbots add little value.

---

### 5. AI diagnosis suggestions during consultations

**What it is, in plain words:** While a doctor talks to a patient, software asks about symptoms and suggests possible diagnoses for the doctor to consider. The doctor makes the final call.

**Real examples from the findings:** The AI clinical decision support system (CDSS) inside eSanjeevani, the government's telemedicine service, built with Wadhwani AI (F25–F28). Doctors also use general chatbots for "basic decision support" (F21).

**Strongest numbers:**
- "12 million consultations have been aided by AI-recommended diagnoses" (F27, Health Ministry, March 2025; snippet only).
- eSanjeevani has had "319 million" teleconsultations across 28 states and 8 UTs; "62%" of users said consultations were shorter; "85.7%" intend to keep using it (F25, developer report, September 2026). Note: not all of these used the AI.
- eSanjeevani passed "over 50 crore" teleconsultations, and the AI won a Gold Award for e-Governance in 2026 (F26, All India Radio).

**Scores and reasons:**
- Proof in small clinics: **1**. No evidence of private small clinics using it. It runs in government health centres.
- How widely used: **4**. Millions of AI-aided consultations, but all in the public system.
- Fit for small clinics: **2**. Built into a government platform; no private product for small clinics was found.
- Recent: **5**. 2025–2026 figures (F25, F26).
- Independent sources: **4**. Government sources (F26, F27), the developer (F25), and a preprint (F28, not peer reviewed).

**Who the evidence is about:** **Public facilities only** (Ayushman Arogya Mandir health centres and their hub doctors).

**Confidence: Low as an answer to this question (high that it exists in the public sector).** This is included in the top 5 mainly because there was no better fifth candidate. It is the strongest real-world AI use in Indian primary care, but it is government, not small private clinics.

---

## Step 4: What just missed the cut

| Theme | Total | Why it missed |
|---|---|---|
| G. Government AI voice calls to citizens (F32) | 12 | NHA reached "1.4 million" people in 5 languages by phone using Sarvam voice agents. It shows Indian-language voice AI works at scale, but it is government outreach. No clinics were involved. One vendor source only. |
| F. Claims and billing AI (F17) | 10 | Real and growing (Star Health: "around 20%" of claims processed by AI; Medi Assist: "more than 50%" of cashless pre-authorisations in under five minutes). But the AI runs at insurers and claim processors, not inside clinics. Small clinics may get faster approvals, but they are not the users. Snippets only. |
| Sub-items inside theme C | — | Diabetic eye screening (F14) is still studies and pilots. AI lab microscopy (F16) has no count after July 2024. |
| Informal rural providers' views on AI (F23) | — | "69.4%" willing to try AI for TB. This measures attitudes, not use, and informal providers are not "small clinics" under the plan's definition. |

---

## Step 5: Weak spots in the evidence

1. **No survey of small clinics at all.** Not one finding counts small-clinic AI use by type (Gaps 1). The ranking is a judgement from indirect evidence.
2. **No named small clinic with AI results** (F47). The one named clinic (F33) uses WhatsApp but no AI.
3. **Almost all user numbers come from the companies selling the tools**: Eka Care (F1, F3), HealthPlix (F4), epikdoc (F15), Tricog (F13), Qure.ai (F11). None says how many users are active, or how many are small clinics.
4. **The Elsevier numbers disagree with each other.** 2026 use: 42% (F20) vs 48% (F21). Earlier baseline: 12% (F18) vs 26% in 2024 (F19). Rank 2 depends on this survey.
5. **One survey counted as many.** F18–F21 and F38 all come from Elsevier, so rank 2 has really only one independent source.
6. **Accuracy claims are not independent.** HealthPlix's "97%+ accuracy" (F4) and Bain's "90% no edits" (F6) are not from independent studies in small clinics. AI X-ray screening produces many false alarms (F10, F46).
7. **Paid or sponsored content.** epikdoc (F15) is a paid press release; the O-Health story (F9) is sponsored brand content.
8. **Many findings are snippets only**, so they are weaker: F7, F8, F9, F12, F13, F14, F16, F17, F23, F24, F27, F28, F29, F30, F31, F34, F35, F36, F40, F41, F43, F44, F45, F46. Of these, F27 (12 million AI-aided consultations) and F23 matter most to this analysis.
9. **Hospital and public results could be mistaken for small-clinic results.** F2, F6, F10, F11, F25–F27 are about hospitals or public facilities. I have labelled each one above.
10. **Low use of digital records limits everything.** Bain says only about 35% of hospitals use digital records and most small and mid-sized hospitals still use paper (F22). This suggests the real reach of scribes and decision support in small clinics is small.
11. **Approval status not checked.** No tool was checked against official CDSCO lists (F43). Scan-reading AI is the most likely to need approval as a medical device.
12. **No metro vs small-town split.** Almost no source says where use is concentrated (Gaps 10).

---

## Claims most in need of fact-checking

1. **Elsevier's India AI-use figures (F18–F21).** Is 2026 use 42% or 48%? Was the earlier figure 12% or 26%? Is "54% rely on general tools" in the original report? Rank 2 rests on this.
2. **Eka Care's user numbers (F1, F3).** "More than 1,000 private-practice doctors," "33K+ clinics/hospitals" and "90K+ doctors onboarded," "1Mn+ EkaScribe sessions." Are these active users? How many are small clinics? This is the main support for rank 1.
3. **epikdoc's dental figures (F15).** "More than 100" clinics, "1.8 million" AI X-ray reads, "up to 30 percent" revenue growth, all from a paid press release with no clinics named. This is the only small-private-clinic evidence for rank 3.

Runner-up: HealthPlix's "97%+ accuracy" for HALO prescriptions (F4), which is a vendor accuracy claim with no independent study.
