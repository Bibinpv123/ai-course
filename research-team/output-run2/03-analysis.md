# Analysis: Top 5 Ways Small Clinics in India Use AI Today

**Analyst:** data-analyst
**Date:** 2026-11-29
**Inputs:** `01-plan.md` (the plan) and `02-findings.md` (findings F1 to F38)
**Rules I followed:** I used only the findings I was given. I added no new facts and did no web search. Where a number is my own arithmetic, I say so.

---

## The short answer

| Rank | Use of AI | Score (out of 50) | Confidence | Who the evidence is about |
|---|---|---|---|---|
| 1 | AI "second opinion" in government telemedicine (eSanjeevani CDSS) | 47 | High | Public primary health centres |
| 2 | AI TB screening (AI chest X-ray and AI cough apps) | 38 | High | Public programmes (camps, PHCs, mobile vans) |
| 3 | Doctors using general AI chatbots (ChatGPT and similar) | 35 | Medium | Clinicians in general (not split by clinic size) |
| 4 | AI scribes: voice to prescription inside clinic software | 34 | Low | Small private clinics (vendor claims only) |
| 5 | AI eye screening with portable fundus cameras | 30 | Medium | Mostly public health centres; private eye clinics only by vendor claim |

**The most important warning:** the three uses with the strongest proof (ranks 1, 2 and 5) are mostly in **public** facilities such as Primary Health Centres (PHCs). The plan counts PHCs as small clinics, so they qualify. But for **small private clinics**, every adoption number in the findings is a **vendor claim**, and there is **no named small private clinic case study** (F33). Please read the list with that in mind.

---

## Step 1: How I grouped the findings into themes

I sorted all 38 findings into themes and merged ones that describe the same use.

| Theme | Findings used | Setting |
|---|---|---|
| A. eSanjeevani AI decision support (CDSS) | F18, F19 | Public |
| B. AI TB screening (X-ray AI and cough AI) | F20, F21, F22, F23, F24, F25, F26, F27 | Public |
| C. General AI chatbots used by doctors | F13, F14, F15, F16, F34 | Clinicians in general |
| D. AI scribes and voice-to-prescription | F1, F2, F3, F5 (F4 kept separate: big hospitals) | Private (F3 is public but only announced) |
| E. AI X-ray reading for private clinics and diagnostic centres | F6, F7 | Private |
| F. AI eye screening (fundus cameras) | F8, F26 (MadhuNetrAI), F28, F29 | Mostly public, some private |
| G. WhatsApp and appointment chatbots | F9 | Private |
| H. Dental AI | F10 | Private |
| I. Billing, claims and coding AI | F11, F12 | Big hospitals and the government payer, not clinics |
| J. Other state AI pilots (anaemia, cataract, TB in Andhra Pradesh) | F30 | Public pilot |

**Merges I made:**
- The government TB X-ray work (F20 to F24, F27) and the cough app (F25, F26) are merged into one theme (B), because they serve the same purpose (TB screening) in the same public programme.
- I kept **private AI X-ray reading (E)** separate from **public TB X-ray screening (B)**. The technology is similar, but the plan says to keep public and private evidence apart.
- I merged the government diabetic eye tool MadhuNetrAI (F26) into the eye screening theme (F).

**Things I did not score because they are not "a clinic using AI":**
- ABDM digital health IDs (F32): this is digital records, not AI. The source itself says AI is only a future direction.
- PM-JAY fraud checks (F12): the government insurer uses this AI on hospital claims. The clinic does not use it.
- SAHI and BODH (F31), CDSCO software rules (F37), DPDP data rules (F38): these are rules and policies. I used them only as background on barriers.
- Big hospital scribing (F4) and billing AI (F11): evidence is about big hospital groups. Kept separate as the plan asks.

---

## Step 2: How I scored each theme

The plan gives four criteria "in order of weight". I turned that into simple weights:

| Criterion | Weight | What a high score means |
|---|---|---|
| 1. Real adoption evidence | x4 | Independent numbers or surveys show wide use |
| 2. Relevance to small clinics | x3 | Fits small budgets and small staff |
| 3. Breadth | x2 | Used across many regions or clinic types |
| 4. Recency | x1 | Evidence from 2025 to 2026 |

Each criterion is scored 1 (weak) to 5 (strong). Maximum total = 50.

How I treated weak evidence (from the plan's self-check section):
- A **vendor claim** with no second source cannot score above 2 on adoption.
- A **snippet only / unverified** finding counts less than an opened one.
- **Big-hospital** evidence does not count as adoption by small clinics.

### Theme A: eSanjeevani AI decision support (CDSS) - total 47

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 5 | Government reply to Parliament (F19, opened via IANS) says 282 million consultations benefited from the CDSS (April 2023 to November 2025). |
| Relevance | 4 | Community Health Officers at primary centres type in symptoms (F18), so it suits small public facilities with few staff. It is public, not private. |
| Breadth | 5 | 28 states and 8 union territories, English plus 12 Indian languages (F18, developer figures). |
| Recency | 5 | Government figure from December 2025 (F19); developer figure from September 2026 (F18). |

Weighted: 20 + 12 + 10 + 5 = **47**

### Theme B: AI TB screening (X-ray AI and cough AI) - total 38

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 4 | Several independent sources: a peer-reviewed Delhi study with 1,68,568 people screened (F23), a government cost study (F24), a government list of deployed tools (F26). Not 5 because no source says how many of the 12.97 crore people screened were read by AI (F21). |
| Relevance | 3 | Used near PHCs (F20) and inside PHCs in one district (F27, vendor claim), but mostly in camps and mobile vans, not inside clinics. Cheaper than a radiologist per case (F24). |
| Breadth | 4 | National 100-day campaign (F21), Uttar Pradesh (F20, F27), Delhi (F23), Rajasthan (F27), Chennai and Maharashtra (F24). Cough app in 21 states (F25, developer). |
| Recency | 5 | All 2025 to 2026. |

Weighted: 16 + 9 + 8 + 5 = **38**

### Theme C: General AI chatbots used by doctors - total 35

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 3 | Surveys show 41% (2025) and 42% or 48% (2026) of Indian clinicians use AI at work, and most doctors who use AI use general chatbots (F13, F14, F15). Not higher because the survey maker sells clinical AI, the sources conflict, and an earlier peer-reviewed survey found only 9.5% (F16). |
| Relevance | 4 | General chatbots are cheap or free, so they fit small budgets. But no survey separates small clinics from hospitals. |
| Breadth | 3 | National surveys, but no breakdown by region or clinic type. |
| Recency | 5 | July 2026 (F14, F15). |

Weighted: 12 + 12 + 6 + 5 = **35**

### Theme D: AI scribes and voice-to-prescription - total 34

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 2 | Only vendor claims: HealthPlix "more than 14,000 doctors" (F1) and EkaScribe "more than 1,000 doctors" in private practice (F2). No independent count. The government scribe (F3) is announced, not live. |
| Relevance | 5 | Built for private-practice doctors, low monthly price (about $20 to $25, unverified, F2), and works in many Indian languages (F2). |
| Breadth | 3 | Many languages (F2); "370+ cities" for HealthPlix is from an older, unverified snippet (F1). |
| Recency | 5 | June 2026 (F1) and November 2026 (F2, F3). |

Weighted: 8 + 15 + 6 + 5 = **34**

### Theme E: AI X-ray reading for private clinics and diagnostic centres - total 28

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 2 | Only vendor numbers, and they conflict (F6, F7). |
| Relevance | 4 | Pay-per-scan with no minimum (F7, unverified) and works offline on the X-ray machine for clinics with no radiologist (F6). |
| Breadth | 2 | No information on regions or clinic types. |
| Recency | 4 | February 2026 (F6); F7 is undated. |

Weighted: 8 + 12 + 4 + 4 = **28**

### Theme F: AI eye screening (fundus cameras) - total 30

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 2 | The one independent number is small: the government's MadhuNetrAI tool is in 38 facilities with 7,100 patients (F26). Remidio's 2,50,000 patients is a vendor claim (F8). Kerala gives no numbers (F28). |
| Relevance | 4 | Portable, works offline, run by optometrists or technicians at primary level and in eye clinics (F8, F28). Regulator approval reported (F8). |
| Breadth | 3 | MadhuNetrAI in 11 states (F26), Kerala state programme (F28), Punjab study (F29, older). |
| Recency | 4 | 2025 evidence (F8, F26, F28); the Punjab fieldwork is from 2022 (F29). |

Weighted: 8 + 12 + 6 + 4 = **30**

### Theme G: WhatsApp and appointment chatbots - total 22

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 1 | Vendor marketing only, snippet only, no clinic counts (F9). |
| Relevance | 4 | Cheap and made for clinic front desks. But many are menu bots, which may not count as AI (F9). |
| Breadth | 1 | No information. |
| Recency | 4 | 2025 to 2026, some undated. |

Weighted: 4 + 12 + 2 + 4 = **22**

### Theme H: Dental AI - total 22

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 1 | One vendor press release, snippet only: "more than 100 clinics" (F10). |
| Relevance | 4 | Made for dental clinics, which are usually small. |
| Breadth | 1 | No information. |
| Recency | 4 | November 2025. |

Weighted: 4 + 12 + 2 + 4 = **22**

### Theme J: Other state AI pilots (Andhra Pradesh) - total 20

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 1 | Pilot only: about 40 devices in 18 facilities, not yet evaluated (F30). |
| Relevance | 3 | Aimed at primary level, including at least one PHC. |
| Breadth | 1 | One state. |
| Recency | 5 | March 2026. |

Weighted: 4 + 9 + 2 + 5 = **20**

### Theme I: Billing, claims and coding AI - total 16

| Criterion | Score | Reason |
|---|---|---|
| Adoption | 1 | No evidence of small clinics using it (F11). The PM-JAY AI is the payer's tool, not the clinic's (F12). |
| Relevance | 1 | Evidence is about big hospital groups. |
| Breadth | 2 | National payer use (F12), but that is not clinic use. |
| Recency | 5 | September 2026 (F11). |

Weighted: 4 + 3 + 4 + 5 = **16**

---

## Step 3: The ranked top 5 in detail

### 1. AI "second opinion" in government telemedicine (eSanjeevani CDSS)

- **What it is:** When a patient visits a government primary health centre, the health worker types their symptoms into eSanjeevani, the national telemedicine app. The AI suggests possible diagnoses to the doctor on the video call.
- **Setting:** **Public.** Primary health centres, run by Community Health Officers. Both rural and urban.
- **Real examples:** eSanjeevani's Clinical Decision Support System, built by Wadhwani AI with the government (F18).
- **Strongest numbers:**
  - 282 million eSanjeevani consultations "benefited" from the CDSS, April 2023 to November 2025. Government reply to Parliament, reported by IANS (F19).
  - 222 million patients and 319 million teleconsultations, 28 states and 8 union territories, as of September 2026. Developer's own figures (F18).
  - An earlier March 2025 government figure: 12 million consultations "aided by AI-recommended diagnoses" (F19, **snippet only**).
- **Confidence: High** that it is widely in use, because a government source and the developer agree on the direction. **But** "benefited" does not mean the doctor used the AI suggestion. The 12 million "AI-aided" figure (snippet only) is much smaller than 282 million, and the two figures cover different time periods. I report both and do not pick one.

### 2. AI TB screening (AI chest X-ray and AI cough apps)

- **What it is:** AI reads chest X-rays, or listens to a recorded cough on a phone, and flags people who may have TB so they get a proper test.
- **Setting:** **Public.** Government TB campaigns, mostly in screening camps and mobile vans parked near primary health centres. Rural villages and urban slums.
- **Real examples:** Qure.ai qXR (F23, F24, F27), DeepTek Genki (F24), AI-enabled handheld X-ray machines (F20), Wadhwani AI "Cough Against TB" (F25, F26).
- **Strongest numbers:**
  - Delhi peer-reviewed study: 1,68,568 people screened in 3,566 camps; 18,377 (10.9%) flagged by AI; 877 TB cases confirmed (F23).
  - Government cost study: cost per case INR 100 (radiologist) vs INR 30 (qXR) vs INR 22 (Genki) (F24, peer-reviewed).
  - National 100-day campaign: 12.97 crore people screened, but this covers **all** methods, not only AI (F21).
  - About 500 handheld X-ray machines deployed, 1,500 more planned. The source does **not** say these have AI (F22).
  - Cough Against TB: **1.62 lakh** screened (government, to November 2025, F26) **vs 4.2 lakh** (developer, September 2026, F25). These conflict; I report both.
- **Confidence: High** that AI TB screening is real and in active public use, because there are peer-reviewed and government sources. **Medium** on scale, because no source counts how many screenings were actually AI-read. It is also mostly camp-based rather than inside a clinic.

### 3. Doctors using general AI chatbots (ChatGPT and similar)

- **What it is:** Doctors use free or cheap general chatbots to look up drug information, read about medical topics, and sometimes to write notes or explain things to patients.
- **Setting:** **Clinicians in general.** No survey separates small clinics from hospitals, or private from public.
- **Real examples:** ChatGPT was the most preferred tool among paediatricians (F16). Other named general tools are not given in the findings.
- **Strongest numbers:**
  - Elsevier 2025: 41% of Indian clinicians used AI at work, up from 12% in 2024 (F13). The India sample size is reported as **292** (Digital Health News) **or 275** (IBEF). Conflict reported, not resolved.
  - Elsevier 2026: **42%** (Analytics India Magazine) **or 48%** (MedBound Times) of Indian clinicians use AI (F14). Conflict reported, not resolved.
  - Among Indian doctors who use AI, 54% "frequently or always rely on general-purpose tools" and 26% use clinical-specific tools (F15).
  - My own arithmetic, only if the 48% doctor figure (F15) is right: 54% of 48% is about 26% of Indian doctors relying often on general chatbots. Treat this as a rough guide only.
  - Peer-reviewed paediatrician survey (early 2024): only 9.5% (11 of 116) used any AI (F16). This is older and much lower than the Elsevier numbers.
- **Confidence: Medium.** Two years of surveys point the same way (general chatbots are the most common AI doctors use). But the survey maker sells clinical AI tools, the 2026 figures conflict, the India sample size for 2026 is unknown, there is no breakdown by task, and nothing is specific to small clinics.

### 4. AI scribes: voice to prescription inside clinic software

- **What it is:** The doctor speaks during the consultation, in English or an Indian language, and the clinic software turns it into a typed prescription or note. The doctor checks it before saving.
- **Setting:** **Small private clinics** (mostly urban, based on the vendors' customers). A public version for government facilities has been **announced but is not live** (F3).
- **Real examples:** HealthPlix HALO, using Sarvam AI speech (F1); EkaScribe by Eka Care (F2); Augnito (F5, unverified).
- **Strongest numbers:**
  - HealthPlix: "more than 14,000 doctors", "1.5 lakh outpatient consultations every day", "about 5 minutes saved per consultation" (F1). **Vendor claim.** It does not say how many of the 14,000 use the AI voice tool rather than the basic software.
  - EkaScribe: "more than 1,000 doctors" in private practice, "more than 15 Indian languages" (F2). **Vendor claim.**
  - Price about $20 to $25 a month (F2, **snippet only, unverified**).
  - Big hospital proof that the technology works in India: one big group used scribing on more than 100,000 prescriptions, about 90% needing no edits (F4). **Big hospital only, not small-clinic evidence.**
- **Confidence: Low.** This looks like the most likely private-clinic AI use, and it is very recent. But every adoption number comes from the companies selling it, with no independent check.

### 5. AI eye screening with portable fundus cameras

- **What it is:** An optometrist or technician photographs the back of the eye with a portable camera. AI checks the photo for diabetic eye damage, glaucoma, or age-related macular degeneration, even without internet.
- **Setting:** **Mostly public** (government health centres in Kerala, and 38 government facilities for MadhuNetrAI). Use in private eye clinics and primary care is stated only by the vendor (F8).
- **Real examples:** Remidio FOP NM-10 camera with AI (F8, F28); MadhuNetrAI (government tool, F26); Kerala's Nayanamritham 2.0 programme (F28).
- **Strongest numbers:**
  - MadhuNetrAI: 38 facilities in 11 states, more than 14,000 retinal images, 7,100 patients (F26, government via IANS).
  - Remidio diabetic eye AI "screened 2,50,000 patients in the past year" (F8). **Vendor claim.**
  - Regulator approval of Remidio's glaucoma and AMD AI reported in June 2025 (F8). A snippet says this came via the Karnataka State FDA (unverified).
  - Kerala programme: launched February 2025, **no screening numbers published** (F28).
  - Punjab health centre study: 343 patients, but fieldwork was in **2022** (F29, older, snippet only).
- **Confidence: Medium** that it is in real use (government source and regulatory approval). **Low** on scale, since the only independent number is small (38 facilities).

---

## If you only count small private clinics

The question says "small clinics", and the plan includes public PHCs. If a reader wants **private clinics only**, the order from my scores would be:

1. General AI chatbots (35, clinicians in general, Medium)
2. AI scribes (34, vendor claims, Low)
3. AI X-ray reading for clinics and diagnostic centres (28, vendor claims, Low)
4. WhatsApp and appointment bots (22, vendor claims, may not be real AI, Low)
5. Dental AI (22, one vendor press release, Low)

Every item on this private-only list is weakly supported. The only number specific to small providers is "about 22% of healthcare SMEs have started trying AI tools" (F17), and that is a second-hand quote of a Nasscom report that the researcher could not find. **Unverified.**

---

## Step 4: What just missed the cut

| Theme | Score | Why it missed |
|---|---|---|
| AI X-ray reading for private clinics and diagnostic centres (5C Network, BPL Cortex) | 28 | Good fit for small centres, but only vendor numbers, and they conflict with each other (F6, F7). |
| WhatsApp and appointment chatbots (AiSensy, TeleCRM, CodingClave) | 22 | Only vendor marketing, snippet only, no usage numbers, and many are menu bots rather than AI (F9). The "22% vs 7% no-show" figure has no source. |
| Dental AI (epikdoc) | 22 | One vendor press release, snippet only (F10). |
| Andhra Pradesh AI pilots (TB, anaemia, cataract) | 20 | Pilot only, not yet evaluated (F30). |
| Billing and claims AI (RapidClaims, Vitraya) | 16 | Evidence is about big hospitals and the government payer, not small clinics (F11, F12). |

---

## Step 5: Weak spots in the evidence

1. **No independent count of small private clinics using AI.** Every private number is a vendor claim (F1, F2, F6, F7, F10). There is no named small private clinic case study (F33).
2. **Public and private are very different.** The strong evidence is from government programmes. Bain says AI and digital records are concentrated in large urban hospital chains, and most small and mid-sized hospitals still use paper (F35). A Bihar study found AI features in only 34.8% of public facilities surveyed, mostly urban tertiary hospitals (F36, small sample, peer review not confirmed).
3. **"Benefited" is not "used".** eSanjeevani's 282 million (F19) may overstate actual AI use. The 12 million "AI-aided" figure is snippet only.
4. **Campaign totals are not AI totals.** The 12.97 crore TB screening figure covers all methods (F21). The 2,000 handheld X-ray machines are not all confirmed to have AI (F22).
5. **Survey problems.** The Elsevier surveys are made by a company that sells clinical AI (F13). They do not separate small clinics. There is no India breakdown of what doctors use chatbots for (F34). The global "97% use generalist tools" figure is not India data (F34).
6. **Accuracy numbers are mostly company-reported.** For example 5C's "99.8%" (F6) and HealthPlix's "97%+" (F1). The exception is the government cost study, which gives independent sensitivity and specificity for qXR and Genki (F24), tested at high-volume public sites, not small private clinics.
7. **Conflicting numbers (reported, not resolved):**
   - Elsevier 2026 India AI use: 42% vs 48% (F14)
   - Elsevier 2025 India sample size: 292 vs 275 (F13)
   - Cough Against TB screened: 1.62 lakh (government, Nov 2025) vs 4.2 lakh (developer, Sep 2026) (F25, F26)
   - 5C Network: 10,000 vs 6,000 scans a day in the same article, and 20,000+ on the vendor site; 2,000 clinics vs 2,000+ hospitals and diagnostic centres (F6, F7)
   - Paediatricians 9.5% using AI in early 2024 (F16) vs 41% of clinicians in 2025 (F13): different groups, years and methods, so they cannot be compared directly.
8. **Announced is not live.** The NHA public Voice Scribe (F3) and Andhra Pradesh pilots (F30) are not proof of current use. Kerala's eye programme has no published numbers (F28).
9. **Pages not opened.** Several claims are snippet only (F5, F7, F9, F10, F12, F29, part of F19, the YourStory price in F2, the final CDSCO rules in F37, and the DPDP deadline in F38). These should be treated as unverified.
10. **Rules may change who uses what.** AI diagnostic tools (X-ray, eye) are likely under medical device rules, while scribes and bots are probably not (F37). Most data protection duties for clinics start around May 2027 (F38, date from snippets). This may matter for scribes that record consultations.
