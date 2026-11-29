# Findings: How Small Clinics in India Use AI Today

**Researcher:** web-researcher
**Date of research:** 2026-11-29
**Plan followed:** `01-plan.md`
**Total findings:** 38 (F1 to F38)

## How to read this file

- Each finding has: the claim, the source (title and URL), the publisher and date, the source type, and any numbers exactly as the source states them.
- **Verification label** on each finding:
  - **Opened**: I opened and read the page myself.
  - **Snippet only**: I could not open the page (blocked, PDF unreadable, or verification wall). The claim comes from search-result text. Treat it as **unverified** until someone opens the page.
- **Vendor claim**: the number comes only from the company that sells the product, and I found no independent second source.
- **Big-hospital / not small-clinic**: kept separate, as the plan asks. These are not proof of small-clinic use.
- Sources dated before late 2024 are only used as background and are marked **older**.

---

## Sub-question 1: AI tools marketed to small Indian clinics

### Use case A: AI scribes and voice-to-prescription inside clinic software (EMR)

**F1. HealthPlix (an EMR used by private doctors) runs a voice tool called HALO that turns spoken consultations into structured prescriptions.**
- Source: "How HealthPlix turns doctor consultations into medical records with Sarvam", https://www.sarvam.ai/stories/healthplix
- Publisher / date: Sarvam AI (the speech-AI vendor that supplies HealthPlix), 4 June 2026
- Type: vendor/marketing (case study by the supplier)
- Numbers: "more than 14,000 doctors"; "1.5 lakh outpatient consultations every day"; "97%+ accuracy on prescriptions generated through HALO"; "Approximately 5 minutes saved per consultation"
- Notes: **Vendor claim.** It does not say how many of the 14,000 doctors use HALO (as opposed to the basic EMR). It does not mention small clinics. Older company profiles found in search give "over 10,000 doctors" and "370+ cities" (CB Insights, undated, snippet only). No independent check of accuracy.
- Verification: Opened

**F2. Eka Care sells an AI scribe (EkaScribe) to doctors in private practice. It supports Hindi, Tamil, Kannada, Gujarati and other Indian languages.**
- Source: "NHA selects EkaCare for AI Voice Scribe in public health facilities", https://analyticsindiamag.com/ai-news/nha-selects-ekacare-for-ai-voice-scribe-in-public-health-facilities
- Publisher / date: Analytics India Magazine (AIM), 11 November 2026
- Type: news (trade tech news, appears to be based on a company announcement)
- Numbers: "More than 1,000 doctors use EkaCare's existing product, EkaScribe, in private practice"; "more than 15 Indian languages"; benchmark on "6,550 real Indian consultations"
- Notes: **Vendor claim** for the 1,000-doctor figure. A search snippet from a November 2025 YourStory article (page blocked, **unverified**) gave EkaScribe pricing as "$20–$25 per month" and a company goal of "one lakh paid doctors".
- Verification: Opened (AIM). YourStory: snippet only.

**F3. The National Health Authority (NHA) picked Eka Care to build an ambient AI "Voice Scribe" for doctors in public health facilities. It is not yet confirmed as live.**
- Source: same as F2, https://analyticsindiamag.com/ai-news/nha-selects-ekacare-for-ai-voice-scribe-in-public-health-facilities
- Publisher / date: Analytics India Magazine, 11 November 2026
- Type: news
- Numbers: No facility count. Selected through an Expression of Interest process.
- Notes: The article describes the scribe as something it "will" do. No go-live date and no deployment count. Treat it as **announced, not rolled out**.
- Verification: Opened

**F4. Big Indian hospital groups already use ambient scribing at scale, and Bain counts it among the largest sources of realised value from AI.**
- Source: "AI in Indian Healthcare Delivery", https://www.bain.com/insights/ai-in-indian-healthcare-delivery/
- Publisher / date: Bain & Company with HealthQuad (a healthcare investor), 17 September 2026
- Type: industry report (co-authored with an investor, so possible bias toward the startups it backs)
- Numbers: one quaternary group, ambient scribing across "more than 100,000 prescriptions"; prescriptions drafted in under a minute with "roughly 90% requiring no edits"
- Notes: **Big-hospital / not small-clinic.** Keep separate. It is useful only as a sign that the technology works in Indian settings.
- Verification: Opened

**F5. An IIM Bangalore article lists Augnito as an Indian AI clinical speech and scribe tool, next to US tools (Suki, Abridge). It says the doctor reviews the AI note before it goes into the record.**
- Source: Prof. Shankar Venkatagiri article (PDF), https://www.iimb.ac.in/sites/default/files/2025-09/Prof-Shankar-Venkatagiri-HE-article.pdf
- Publisher / date: IIM Bangalore, September 2025 (from the file path)
- Type: blog/opinion (academic commentary)
- Numbers: none
- Verification: Snippet only (**unverified**)

### Use case B: AI reading of X-rays and scans (radiology) for clinics and diagnostic centres

**F6. 5C Network built AI that runs inside BPL X-ray machines (BPL Cortex). It flags chest X-rays as normal or abnormal on the machine, with no internet needed. This is aimed at clinics without a radiologist.**
- Source: "X-ray machines that think: how embedded AI cuts the wait for diagnosis", https://thesouthfirst.com/health/x-ray-machines-that-think-how-embedded-ai-cuts-the-wait-for-diagnosis/
- Publisher / date: The South First, 15 February 2026
- Type: news
- Numbers: "about 20,000 radiologists for 1.4 billion people" (about 22 per million); 5C's platform processes "10,000 scans daily from 2,000 clinics" (a later section of the same article says 6,000 X-rays daily, so the article contradicts itself); accuracy "99.8% when calling a scan normal" (company-reported); cuts radiologist workload "roughly 20%"
- Notes: Accuracy figures are **company-reported** with no independent validation. No regulatory approval is mentioned. The "2,000 clinics" figure is a **vendor claim**.
- Verification: Opened

**F7. 5C Network sells pay-per-scan AI-assisted remote radiology reporting, with no retainer or minimum volume. This pricing suits small diagnostic centres.**
- Source: 5C Network website, https://www.5cnetwork.com/teleradiology-services
- Publisher / date: 5C Network, undated
- Type: vendor/marketing
- Numbers: "2,000+ hospitals and diagnostic centers", "400+ specialist radiologists", "20,000+ scans reported daily", "30-minute average turnaround"
- Notes: **Vendor claim**, undated. These numbers differ from F6.
- Verification: Snippet only (**unverified**)

### Use case C: AI eye screening (fundus cameras) run by optometrists or technicians

**F8. CDSCO approved Remidio's glaucoma AI and AMD (age-related macular degeneration) AI tools. They run offline on its portable FOP NM-10 fundus camera, which also checks for diabetic retinopathy.**
- Source: "Remidio's AI tools for glaucoma, AMD get CDSCO approval", https://analyticsindiamag.com/ai-news-updates/remidios-ai-tools-for-glaucoma-amd-get-cdsco-approval
- Publisher / date: Analytics India Magazine, 5 June 2025
- Type: news (based on a company announcement)
- Numbers: the earlier diabetic retinopathy AI "screened 2,50,000 patients in the past year"
- Notes: The 2,50,000 figure is a **vendor claim**. Aimed at the "primary care level" and "eye clinics". A search snippet (BioSpectrum, **unverified**) says the approval came through the Karnataka State FDA.
- Verification: Opened

### Use case D: Front-desk WhatsApp and appointment chatbots

**F9. Many Indian vendors market WhatsApp AI bots and "AI receptionists" to clinics for booking, reminders, report-status questions and patient queries. I found no independent evidence of how many clinics use them.**
- Sources (all vendor):
  - AiSensy, "WhatsApp for Clinics and Medical Centers ... 2026", https://m.aisensy.com/blog/whatsapp-for-clinics-and-medical-centers/
  - TeleCRM, "WhatsApp Chatbot for Hospitals", https://telecrm.in/blog/whatsapp-chatbot-hospital/
  - CodingClave, "WhatsApp Automation for Doctors + Clinics India 2026", https://codingclave.com/blog/whatsapp-automation-for-doctors-clinics-india-2026
- Publisher / date: various vendors, 2025–2026 (some undated)
- Type: vendor/marketing
- Numbers: CodingClave claims a "22 percent average no-show rate at Indian clinics without automated reminders" vs "7 percent" with WhatsApp reminders, **with no source given**. Treat it as **unverified vendor claim**.
- Notes: Many of these bots are rule-based menus, not machine learning. Whether they count as "AI" under the plan's definition is unclear. A vendor page also notes that India's Telemedicine Practice Guidelines need a registered doctor for any consultation, so bots are pitched for logistics, not diagnosis.
- Verification: Snippet only (**unverified**)

### Use case E: AI in dental clinics

**F10. An Indian vendor, epikdoc, launched dental X-ray AI and a "patient LLM" (a chatbot for patients) for dental clinics.**
- Source: "epikdoc Pro launches with Patient LLM and XRAY AI to redefine trust in dentistry", https://www.biospectrumindia.com/news/16/26889/epikdoc-pro-launches-with-patient-llm-and-xray-ai-to-redefine-trust-in-dentistry.html
- Publisher / date: BioSpectrum India (carrying a company press release), November 2025
- Type: vendor/marketing (press release)
- Numbers: "more than 100 clinics", "over 13,000 second opinions", "640+ doctors", "more than 1.8 million AI-powered X-ray reads"
- Notes: **Vendor claim.** I found no independent data on how many Indian dentists use X-ray AI.
- Verification: Snippet only (**unverified**)

### Use case F: Billing, claims and insurance AI

**F11. Bain says claims and billing AI is "ready to scale now" in India. It names RapidClaims and Vitraya, which automate claim checking and medical coding.**
- Source: Bain & HealthQuad, https://www.bain.com/insights/ai-in-indian-healthcare-delivery/
- Publisher / date: Bain & Company, 17 September 2026
- Type: industry report (investor co-author)
- Numbers: one group identifies insurance risks "in less than a minute"; discharge turnaround cut by "six to seven hours"
- Notes: **Big-hospital / not small-clinic.** I found no evidence of small outpatient clinics using billing AI.
- Verification: Opened

**F12. The government insurance scheme (AB PM-JAY) uses AI and machine learning to check hospital claims for fraud. This affects small empanelled hospitals, but it is the payer's AI, not the clinic's.**
- Source: Rajya Sabha reply and related reporting, e.g. "Government detects Rs 562.4 crore fake AB-PMJAY claims, implements AI-based monitoring", https://www.ibtimes.co.in/government-detects-rs-562-4-crore-fake-ab-pmjay-claims-implements-ai-based-monitoring-curb-fraud-879401 ; also https://rsdebate.nic.in/bitstream/123456789/758902/1/PQ_267_11022025_U926_p424_p426.pdf
- Publisher / date: Ministry of Health reply to Parliament, 11 February 2025 (as reported)
- Type: government (via news)
- Numbers: "out of 6.66 crore claims processed by NAFU, 2.7 lakh claims of private hospitals worth Rs. 562.4 crore were found to be non admissible"; an August 2025 reply reported "de-empanelment of 1114 hospitals"
- Notes: This is not a clinic-side use. Include it only as context.
- Verification: Snippet only (**unverified**)

---

## Sub-question 2: Survey data on how many Indian doctors or clinics use AI

**F13. Elsevier's "Clinician of the Future 2025" survey found AI use among Indian clinicians jumped from 12% to about 41% in one year.**
- Source: "AI Adoption Among Indian Clinicians Triples in a Year", https://www.digitalhealthnews.com/ai-adoption-among-indian-clinicians-triples-in-a-year
- Publisher / date: Digital Health News, 1 October 2025 (reporting Elsevier's survey)
- Type: industry report (Elsevier, a publisher that sells clinical AI tools such as ClinicalKey AI, so it has an interest)
- Numbers: "41% of clinicians in India have used AI in their work this year, up from just 12% in 2024"; India sample "292 respondents (257 doctors, 35 nurses)" out of 2,206 worldwide; 52% of Indian clinicians expect most patients to self-diagnose with AI (global 38%)
- Notes: The survey does not separate small clinics from hospitals. IBEF reported the India sample as "275", which conflicts with Digital Health News's 292 (https://www.ibef.org/news/40-of-indian-clinicians-use-artificial-intelligence-ai-adoption-triples-since-last-year-report, 1 October 2025, opened).
- Verification: Opened

**F14. Elsevier's "Clinician of the Future 2026" survey put AI use at work among Indian clinicians at 42% (Analytics India Magazine) or 48% (MedBound Times and others). The sources disagree.**
- Sources:
  - "Indian clinicians trust AI more than global peers but adoption still lags", https://analyticsindiamag.com/ai-news/indian-clinicians-trust-ai-more-than-global-peers-but-adoption-still-lags-reveals-report (AIM, 21 July 2026)
  - "Indian clinicians AI adoption: Elsevier survey", https://www.medboundtimes.com/medicine/indian-clinicians-ai-adoption-elsevier-survey (MedBound Times, 24 July 2026)
- Type: news reporting an industry survey
- Numbers: AIM: "42% of Indian clinicians currently use AI" (global 49%); trust 43% (global 37%); adequate AI training 44%. MedBound: "48% of Indian clinicians currently use AI in their professional practice"; training: "Only 18% of doctors reported sufficient training, compared with 46% of nurses". Global sample: 2,757 clinicians in 118 countries.
- Notes: **Conflict:** 42% vs 48%. One possible reason is that 48% is for doctors only (see F15) and 42% is for all clinicians, but I could not confirm this. There is no India sample size in either article. Elsevier's own press release (https://www.elsevier.com/en-in/about/press-releases/elsevier-survey-finds-indian-clinicians-embracing-ai-and-trusted-clinical-tools, 21 July 2026, opened) gives no percentages.
- Verification: Opened (both)

**F15. Most Indian doctors who use AI rely on general chatbots rather than medical-specific AI tools.**
- Source: "Clinical AI tools vs generic chatbots: India", https://www.omnicuris.com/medshots/daily_updates/clinical-ai-tools-vs-generic-chatbots-india_21-Jul-26_16-22
- Publisher / date: Omnicuris MedShots (a medical education site), 21 July 2026, citing Elsevier 2026 and ETHealthworld
- Type: news/blog
- Numbers: Indian doctors: "48 percent use AI at work"; among them "54 percent frequently or always rely on general-purpose tools" and "26 percent regularly use clinical-specific platforms". Nurses: 71% use general tools, 46% use specialised systems.
- Verification: Opened

**F16. A national survey of Indian paediatricians (run in 2024) found only 9.5% were using any AI tool. ChatGPT was the most preferred tool.**
- Source: "Knowledge, attitudes and practices toward artificial intelligence among pediatricians in India: a cross-sectional web-based nationwide survey", https://pmc.ncbi.nlm.nih.gov/articles/PMC12700364/
- Publisher / date: PLOS ONE, published 12 December 2025. Survey ran 23 March to 1 April 2024.
- Type: study (peer-reviewed)
- Numbers: 116 respondents; response rate "6.7%"; "9.5% (11 of 116)" currently use AI; private practice 26.7% of respondents; "99.1% (115) had no formal AI training"; "48.3%" said their workplace was not equipped for AI
- Notes: Small, self-selected sample. The survey data is from early 2024, so it is **slightly older** than the plan's window. Sharp contrast with the 41–48% in the Elsevier surveys.
- Verification: Opened

**F17. A Nasscom report is quoted as saying only about 22% of healthcare SMEs (small and medium businesses) in India have started trying AI tools.**
- Source: "Empowering healthcare SMEs with AI: A game-changer for India's medical industry", https://www.theweek.in/news/health/2025/12/02/empowering-healthcare-sm-es-with-ai-a-game-changer-for-india-s-medical-industry.html
- Publisher / date: The Week, 2 December 2025 (author: Navratan Katariya)
- Type: news (promotional tone, no named clinics)
- Numbers: "Only about 22 per cent of healthcare SMEs have started trying AI tools" (citing Nasscom); SMEs provide "nearly 80 per cent of outpatient care"
- Notes: This is a **secondary quote.** I did not find the original Nasscom report, so the 22% is **unverified** at its source. Even so, it is the only number I found that is specific to small providers.
- Verification: Opened (The Week)

---

## Sub-question 3: Government programmes

### eSanjeevani telemedicine with an AI decision-support tool (CDSS)

**F18. eSanjeevani, the national telemedicine platform, has an AI Clinical Decision Support System (CDSS). It suggests possible diagnoses to the doctor. Community Health Officers at primary centres enter the patient's symptoms.**
- Source: "Clinical Decision Support System", https://www.wadhwaniai.org/impact/healthcare-solutions/cdss/
- Publisher / date: Wadhwani AI (non-profit that built it with the government), figures "as of September 2026"
- Type: vendor/marketing (developer's own page, but a non-profit and a government partner)
- Numbers: "222 M patients served"; "319 M teleconsultations"; "28 states and 8 union territories"; patient input in "English and 12 Indian languages"; operational since April 2023
- Notes: Figures are from the developer. They are higher than but consistent in direction with F19 (later date).
- Verification: Opened

**F19. A government reply to Parliament (December 2025) said 282 million eSanjeevani consultations benefited from the CDSS between April 2023 and November 2025.**
- Source: "AI-based diagnostic tools boosting TB, diabetes care: Govt", https://ianslive.in/ai-based-diagnostic-tools-boosting-tb-diabetes-care-govt--20251206115409 ; primary: Lok Sabha Unstarred Q.1118, https://eparlib.sansad.in/bitstream/123456789/3019458/1/AU1118_OsPw24.pdf
- Publisher / date: IANS news, 6 December 2025, reporting the Ministry of Health's Lok Sabha answer of 5 December 2025
- Type: government (via news)
- Numbers: "282 million eSanjeevani consultations" (April 2023 to November 2025). An earlier March 2025 reply (MoHFW press release, https://mohfw.gov.in/press-info/8561, snippet only) said "196 million" consultations benefited from standardised data capture and "12 million aided by AI-recommended diagnoses".
- Notes: "Benefited" is not the same as "the doctor used the AI suggestion". The 12 million figure from March 2025 may be the better measure of real AI use, but it is **snippet only**. I could not open the Parliament PDF (connection refused).
- Verification: Opened (IANS). MoHFW and Lok Sabha PDF: snippet only.

### AI TB screening (chest X-ray AI and cough-sound AI)

**F20. In the government's 100-day TB campaign (from 7 December 2024), AI-enabled handheld X-ray machines were taken to villages and parked near Ayushman Arogya Mandirs (primary health centres).**
- Source: "AI-enabled handheld X-ray machines helping in early TB detection: Experts", https://theprint.in/india/ai-enabled-handheld-x-ray-machines-helping-in-early-tb-detection-experts/2540098
- Publisher / date: ThePrint (PTI wire), 8 March 2025, Gorakhpur, Uttar Pradesh
- Type: news
- Numbers: "Around 100 patients can be screened using these machines in a day"; UP campaign totals since December 2024: "about 3.5 crore people screened and 1.7 lakh detected"
- Notes: Rural, public. Uttar Pradesh example (Siddharth Nagar district).
- Verification: Opened

**F21. The 100-day campaign screened 12.97 crore people nationally. AI-assisted handheld X-rays were part of the method.**
- Source: "India integrates AI into TB diagnosis to push early detection, treatment", https://analyticsindiamag.com/ai-features/india-integrates-ai-into-tb-diagnosis-to-push-early-detection-treatment
- Publisher / date: Analytics India Magazine, 31 March 2025
- Type: news
- Numbers: "over 12.97 crore people were screened"; "7.19 lakh TB patients" detected, "approximately 2.85 lakh asymptomatic"
- Notes: The screening totals include all methods, not only AI. There is no count of how many were AI-read.
- Verification: Opened

**F22. The Health Ministry planned to buy 1,500 more handheld X-ray machines on top of about 500 already in use.**
- Source: "Centre to procure 1,500 more handheld X-rays to upscale fight against TB", https://theprint.in/india/centre-to-procure-1500-more-handheld-x-rays-to-upscale-fight-against-tb/2684674
- Publisher / date: ThePrint (PTI), 9 July 2025
- Type: news
- Numbers: "1,500 more handheld X-ray machines"; "Around 500 such portable X-ray machines are already deployed at screening centres"
- Notes: This article does **not** mention AI. Other sources (F20) say the handheld units are AI-enabled. Do not assume all 2,000 have AI.
- Verification: Opened

**F23. A peer-reviewed Delhi study (2025–26) used Qure.ai chest X-ray AI in community camps to screen 1,68,568 slum residents. 877 TB cases were confirmed.**
- Source: "AI-assisted X-rays flag 18,377 people for TB testing in Delhi slums, 877 confirmed: study", https://theprint.in/india/ai-assisted-x-rays-flag-18377-people-for-tb-testing-in-delhi-slums-877-confirmed-study/3064481/
- Publisher / date: ThePrint (PTI), 7 October 2026. Study in the *Indian Journal of Tuberculosis*, 23 August 2026.
- Type: study (reported by news)
- Numbers: screening July 2025 to March 2026; "3,566 community screening camps"; "1,68,568" screened; "18,377 (10.9%)" flagged by AI; "16,866" tested; "877" confirmed TB
- Notes: Run by the Delhi State Health Mission and The Union. Sites were Anganwadis, schools, community halls and some private facilities, so it is camp-based rather than clinic-based. Urban poor setting.
- Verification: Opened

**F24. A government health technology assessment found AI chest X-ray reading (qXR and DeepTek's Genki) cheaper than radiologist reading for TB screening in Indian public facilities.**
- Source: "Cost-effectiveness analysis of AI-assisted chest X-ray interpretation tools for TB screening: a rapid HTA", https://www.frontiersin.org/journals/digital-health/articles/10.3389/fdgth.2025.1629127/full
- Publisher / date: *Frontiers in Digital Health*, 5 December 2025. Authors from IIPH Gandhinagar and the Department of Health Research (HTAIn).
- Type: study (peer-reviewed)
- Numbers: cost per case: radiologist "INR 100", qXR "INR 30", Genki "INR 22"; qXR ICER "INR −9,865" (cost-saving); sensitivity/specificity: qXR "90.22% / 68.21%", Genki "90.41% / 66.38%", radiologist "88.72% / 49.61%"
- Notes: Tested on Indian public NTEP facilities (Chennai for Genki, Maharashtra for qXR). These are high-volume public sites, not small private clinics.
- Verification: Opened

**F25. Wadhwani AI's "Cough Against TB" app lets health workers screen for TB by recording a cough on a phone. It is used in 21 states.**
- Source: "Cough Against TB", https://www.wadhwaniai.org/impact/healthcare-solutions/cough-against-tb/
- Publisher / date: Wadhwani AI, figures "as of September 2026"
- Type: vendor/marketing (non-profit developer, built with the Central TB Division)
- Numbers: "420K" screened; "21" states; "54K" flagged as presumptive TB; "13%" of those screened flagged; "90% sensitivity, 69% specificity"
- Notes: The government figure (F26) is much lower and older. The two do not match; the dates and counting methods differ.
- Verification: Opened

**F26. The government's December 2025 Parliament reply listed Cough Against TB and an AI diabetic retinopathy tool (MadhuNetrAI) among its deployed AI tools.**
- Source: IANS, https://ianslive.in/ai-based-diagnostic-tools-boosting-tb-diabetes-care-govt--20251206115409
- Publisher / date: IANS, 6 December 2025 (Lok Sabha reply of 5 December 2025)
- Type: government (via news)
- Numbers: Cough Against TB: "more than 1.62 lakh individuals" screened from March 2023 to 30 November 2025, with "12-16 per cent" additional TB yield. MadhuNetrAI: "38 facilities" in "11 states", "more than 14,000 retinal images", "7,100 patients"
- Notes: Shows that government AI tools are real but **still small in scale** (for example, 38 facilities for diabetic retinopathy AI). Also names three AI Centres of Excellence: AIIMS Delhi, PGIMER Chandigarh and AIIMS Rishikesh.
- Verification: Opened

**F27. NITI Aayog's Frontier Tech portal says Qure.ai's qXR is built into primary health centres in Sonbhadra (Uttar Pradesh) and used in mobile camps in Baran (Rajasthan).**
- Source: "AI That Reads X-Rays In Seconds And Brings Expert Diagnosis Anywhere", https://frontiertech.niti.gov.in/story/smart-scans-bring-early-diagnosis-to-millions/
- Publisher / date: NITI Aayog Frontier Tech Hub, **undated** (image uploaded July 2025)
- Type: government portal, but the content is submitted by the company and the page says it is not endorsed by NITI Aayog
- Numbers: "9+ million scans"; "1,000+ sites"; "15M patients yearly" (not clear if India-only); "30% improvement" in TB detection in Mumbai
- Notes: Treat as a **vendor claim** on a government website. No screening count is given for the PHCs.
- Verification: Opened

### Diabetic retinopathy and eye screening

**F28. Kerala launched Nayanamritham 2.0 in February 2025. Optometrists in government health centres use Remidio's AI fundus cameras to screen for diabetic retinopathy, glaucoma and AMD.**
- Source: "Kerala government announces first AI-powered screening programme for chronic eye diseases", https://www.biospectrumindia.com/public/news/90/25690/kerala-government-announces-first-ai-powered-screening-programme-for-chronic-eye-diseases.html
- Publisher / date: BioSpectrum India, 18 February 2025
- Type: news (launch coverage, partly company-sourced)
- Numbers: none on facilities, cameras or patients
- Notes: Version 1.0 ran at Family Health Centres. Version 2.0 extends to Community Health Centres, Taluk and District Hospitals. I found **no data on screening volumes or results**.
- Verification: Opened

**F29. Peer-reviewed Indian studies show AI diabetic retinopathy screening run by an optometrist at a community health centre in Punjab, though the deployment itself was in 2022.**
- Source: JMIR Medical Informatics, https://medinform.jmir.org/2025/1/e67529
- Publisher / date: JMIR Medical Informatics, published September 2025 (fieldwork February–June 2022)
- Type: study (peer-reviewed)
- Numbers: "343 patients" imaged at a CHC in Moga district, Punjab; five AI companies evaluated (four Indian)
- Notes: **Older fieldwork** (2022). It proves feasibility, not current use.
- Verification: Snippet only (**unverified**)

### Other state AI projects

**F30. Andhra Pradesh is piloting about 40 AI devices (cough-based TB, smartphone anaemia and cataract checks) in 18 government facilities, including at least one PHC.**
- Source: "Andhra Pradesh pilots AI tools to screen TB, anaemia, cataract at primary health level", https://thesouthfirst.com/andhrapradesh/andhra-pradesh-pilots-ai-tools-to-screen-tb-anaemia-cataract-at-primary-health-level/
- Publisher / date: The South First, 8 March 2026
- Type: news
- Numbers: "18 innovators deploying around 40 AI-enabled devices"; 18 facilities; chosen from 297 proposals
- Notes: **Pilot only.** It is awaiting evaluation and a report to the Chief Minister. Not a rollout.
- Verification: Opened

**F31. In February 2026 the government launched SAHI, a national AI-in-healthcare strategy, and BODH, a platform for testing health AI models. SAHI gives guidance; it is not a binding law.**
- Source: "SAHI, BODH initiatives launched to promote safe, transparent and accountable AI in healthcare", https://medicaldialogues.in/news/health/sahi-bodh-initiatives-launched-to-promote-safe-transparent-and-accountable-ai-in-healthcare-164936
- Publisher / date: Medical Dialogues, 18 February 2026 (launch at the India AI Impact Summit on 17 February 2026)
- Type: news (reporting a government launch)
- Numbers: none
- Notes: BODH was built by IIT Kanpur with the NHA. Search snippets (PIB, **unverified**) call SAHI "recommendatory". There is no mention of clinics or primary care.
- Verification: Opened

**F32. ABDM, India's digital health ID system, is widely adopted, but it is not AI in itself. ABDM sources describe AI only as a future direction.**
- Source: "From ABHA to AI: how Ayushman Bharat Digital Mission is building...", https://organiser.org/2026/07/13/369540/bharat/from-abha-to-ai-how-ayushman-bharat-digital-mission-is-building-one-of-the-worlds-largest-digital-health-ecosystems/
- Publisher / date: Organiser (quoting MoHFW figures), 13 July 2026
- Type: news (a publication with a political leaning; the figures are government figures)
- Numbers: "more than 2.72 lakh healthcare facilities have adopted ABDM-enabled software"; "5.33 lakh health facilities" registered. A search snippet from a PIB factsheet dated 12 August 2026 (**unverified**, page blocked) gave 5.47 lakh facilities and 96.43 crore ABHA IDs.
- Notes: ABDM matters as plumbing (scribes must export ABDM-format records), but it is **not an AI use**.
- Verification: Opened (Organiser). PIB: snippet only.

---

## Sub-question 4: Proof of real adoption (numbers and named case studies)

The strongest adoption numbers are all in **public-sector screening**, not private small clinics:
- eSanjeevani CDSS: 282 million consultations (government, F19)
- TB AI X-ray: about 1.69 lakh people in the Delhi study (peer-reviewed, F23); AI handheld X-rays used in the national campaign (F20–F22)
- Cough Against TB: 1.62 lakh (government) to 4.2 lakh (developer) screened (F25, F26)
- MadhuNetrAI: 38 facilities and 7,100 patients (government, F26)

For **private small clinics**, every adoption number I found is a **vendor claim**:
- HealthPlix: 14,000+ doctors (F1)
- EkaScribe: 1,000+ doctors (F2)
- 5C Network: 2,000 clinics/centres (F6, F7)
- epikdoc dental: 100+ clinics (F10)

**F33. I found no named small private clinic case study with dates and numbers.** The closest was an anonymous "small clinic outside Bangalore" doctor quoted in The Week (F17), which is anecdotal.

---

## Sub-question 5: Do doctors use general AI chatbots (ChatGPT, Gemini)?

**F34. Yes. Among Indian doctors who use AI, most use general chatbots, mainly for research, drug information and education, and some use them for documentation and patient education.** See F15 (54% use general tools often or always; 26% use clinical-specific tools). In the paediatrician survey (F16), ChatGPT was the most preferred tool.
- Additional source: Omnicuris (F15) lists tasks as "medical research, professional education, and drug information" with "some" using them for "patient education, clinical documentation, and basic decision support".
- Risk quote from the same source: a generic chatbot "will often hallucinate a plausible but incorrect answer with supreme confidence"; "the legal responsibility for any treatment decision remains with the clinician".
- Notes: There are **no India-specific percentages by task** (for example, "% who use ChatGPT for notes"). The often-quoted "97% use generalist tools" figure is **global**, not India (Digital Health News, F13). One blog misquotes it as India data.
- Verification: Opened

---

## Sub-question 6: Urban private vs rural/public differences

**F35. Bain says AI and digital records are concentrated in large urban hospital chains. Most small and mid-sized hospitals still use paper, and internet is often unreliable in Tier 2 and Tier 3 towns.**
- Source: Bain & HealthQuad, https://www.bain.com/insights/ai-in-indian-healthcare-delivery/
- Publisher / date: Bain & Company, 17 September 2026
- Type: industry report
- Numbers: EMR use in Indian hospitals rose "from 18% in 2018 to about 35% today" (vs above 90% in the US and UK)
- Notes: About hospitals, not clinics, but it is the clearest statement of the urban/large vs small divide.
- Verification: Opened

**F36. A Bihar public-sector study found AI features in only 34.8% of surveyed facilities, mostly in urban tertiary hospitals.**
- Source: "Beyond the Digital Divide; Integrating AI in Electronic Health Records ... Bihar's Public Healthcare System", https://zenodo.org/records/18812824
- Publisher / date: Zenodo (IIHMR University authors), 28 February 2026
- Type: study (**peer review not confirmed**; Zenodo is a repository, not a journal)
- Numbers: "only 34.8% demonstrated AI-enabled functionalities"; 78.5% used EHR systems; barriers: infrastructure 72.6%, workforce gaps 69.6%, data privacy 64.4%, interoperability 61.5%; survey n=135
- Notes: One state only, with a small sample.
- Verification: Opened

**Pattern from the findings (my summary, not a source):** In rural and public settings, AI arrives through **government screening programmes** (TB X-ray and cough, eye screening, eSanjeevani CDSS) operated by health workers and optometrists. In urban private settings, AI arrives through **paid software** (EMR scribes, teleradiology, dental AI, WhatsApp bots). I found no survey that directly compares the two groups.

---

## Sub-question 7: Barriers (cost, internet, language, rules)

**F37. Rules: CDSCO (the medical device regulator) issued draft guidance on medical device software in October 2025. It classes AI diagnostic software as moderate-to-high risk, needing central licensing. Billing and appointment software is excluded.**
- Source: "CDSCO moves to regulate medical device software in India: key takeaways", https://www.india-briefing.com/news/cdsco-draft-guidance-medical-software-40691.html
- Publisher / date: India Briefing (Dezan Shira, a consultancy), 12 November 2025 (draft dated 21 October 2025)
- Type: industry/legal summary
- Numbers: Class C example: "AI-based diagnostic software for detecting diseases"; Classes A and B are licensed by states, Classes C and D by the CDSCO central authority; adds an "Algorithm Change Protocol" for AI updates
- Notes: Search snippets (law firms Cyril Amarchand, Emergo; **unverified**) say a **final** guidance was issued around 21 July 2026 (Doc No. CDSCO/MD/GD/MDSW/01/2026). I did not open the CDSCO document. For clinics, this means AI scribes and bots are probably outside device rules, while AI X-ray and eye tools are inside them.
- Verification: Opened (draft summary). Final version: snippet only.

**F38. Rules: India's data protection rules (the DPDP Rules) were notified in November 2025. Most duties for clinics (notice, consent, security, breach reporting) apply from May 2027.**
- Sources:
  - KPMG, "The privacy prescription: impact of DPDP Act and Rules in healthcare", https://kpmg.com/in/en/insights/2025/12/the-privacy-prescription-impact-of-dpdp-act-and-rules-in-healthcare-and-life-sciences-sector.html (19 December 2025, opened)
  - Legal500 / Saga Legal, "The privacy timer starts now: analysing the DPDP Rules and its 18-month countdown", https://www.legal500.com/firms/237811-saga-legal/c-india/news-and-developments/the-privacy-timer-starts-now-analysing-the-dpdp-rules-and-its-18-month-countdown (snippet only)
- Publisher / date: KPMG India, 19 December 2025; law-firm commentary, November 2025
- Type: industry report / legal commentary
- Numbers: KPMG: "Explicit, informed consent is mandatory ... Blanket or implied consent is invalid"; breach reporting "within 72 hours". Law firms: 18-month transition to about "13 May 2027" (some say 14 May)
- Notes: The deadline date comes from **snippets** (**unverified**) and should be checked against the official gazette. Using patient data again for AI training may need separate consent (law-firm view, snippet only). This is relevant to AI scribes that record consultations.
- Verification: KPMG opened. Deadline: snippet only.

**Other barrier evidence (shorter notes):**
- **Training:** Only 18% of Indian doctors said their AI training was sufficient (F14, MedBound). 99.1% of paediatricians had no formal AI training (F16).
- **Infrastructure and internet:** "connectivity is often unreliable in Tier 2 and Tier 3 settings" (F35). Infrastructure was the top barrier in Bihar at 72.6% (F36). Offline-capable tools (Remidio F8, BPL/5C F6) are designed around this problem.
- **Language:** Doctors switch between English, Hindi and regional languages mid-sentence (F1). Vendors advertise 12–15+ Indian languages (F2, F18).
- **Willingness gap (informal providers):** A JMIR Formative Research survey (February 2025) of informal and AYUSH providers in Jharkhand and Gujarat found most believed AI could improve TB diagnosis, but fewer were willing to try it. Figures from search snippets only (**unverified**): "93.7% (270 of 288)" believed; "69.4% (200 of 288)" willing; "73.4% (155/211)" willing in the better-resourced state. Source: https://formative.jmir.org/2025/1/e54156 (page did not load; PMC copy at https://pmc.ncbi.nlm.nih.gov/articles/PMC11832356/ was blocked).
- **Cost:** EkaScribe at about $20–25 a month (F2, **unverified**). 5C pay-per-scan (F7). The ISB healthcare blog (March 2026, page blocked, **unverified**) mentions the high upfront cost of EMR and IT support for small facilities. **I found no survey that measures cost as a barrier for small clinics.**

---

## Gaps (where I found little or nothing)

1. **No independent count of small private clinics using AI.** Every private-clinic number is a vendor claim. The only small-provider figure (22% of healthcare SMEs, attributed to Nasscom) is second-hand, and I could not find the original report.
2. **No named small-clinic case study** with dates and outcome numbers.
3. **No India-specific breakdown of what doctors use ChatGPT and other chatbots for** (notes vs patient messages vs reading reports). Only global percentages or general lists exist.
4. **WhatsApp and appointment bots:** only vendor marketing. There are no independent adoption numbers, and it is unclear how many are really AI rather than menu bots.
5. **Billing and coding AI for small clinics:** nothing found. The evidence is about big hospitals (Bain) and the government payer (PM-JAY fraud checks).
6. **Dental, skin and small diagnostic-lab AI:** only vendor press releases (epikdoc), and big lab chains for pathology AI (SigTuple, not used as a finding because its customers are large chains).
7. **Urban vs rural:** no study directly compares AI use in urban private clinics with rural ones. The pattern in Sub-question 6 is my reading of the findings.
8. **Outcomes of government AI programmes:** Kerala's Nayanamritham 2.0 has no published screening volumes. The NHA Voice Scribe is announced but not confirmed live. Andhra Pradesh is still a pilot.
9. **Number conflicts that the analyst should not resolve by guessing:**
   - Elsevier 2026: 42% vs 48% (F14)
   - Elsevier 2025 India sample: 292 vs 275 (F13)
   - Cough Against TB: 1.62 lakh (government, November 2025) vs 4.2 lakh (developer, September 2026) (F25, F26)
   - 5C Network: 10,000 vs 6,000 scans a day in the same article; 2,000 clinics vs 2,000+ hospitals and centres (F6, F7)
10. **Pages I could not open** (blocked or unreadable): MoHFW press releases, PIB factsheets and backgrounders, the Lok Sabha PDF, the MoHFW 100-day campaign PDF, YourStory, the ISB blog, the JMIR and PMC informal-provider paper, and Healthcare IT News (Punjab AI screening). Claims from these are marked "snippet only / unverified".
