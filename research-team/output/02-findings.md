# Findings: How Small Clinics in India Use AI Today

**Researcher:** web-researcher
**Date of research:** 2026-11-29
**Plan followed:** `output/01-plan.md`

## How to read this file

- Each finding has an ID (F1, F2, ...) so the analyst and fact-checker can refer to it.
- **Read directly = Yes** means I opened the page and read it.
- **Read directly = No (snippet)** means the page blocked access or would not load, so the finding comes only from a search-result summary. Treat these as weaker. They need checking.
- All numbers are given exactly as the source states them.
- Some page headers showed dates that did not match the article. Where that happened, I note it.
- **Main caution:** Very few sources talk about *small clinics* specifically. Many findings are about public facilities, hospitals or "clinicians in India" in general. I flag this on every finding where it applies.

---

## Sub-question 1 & 2: Which AI tools are used, and what job does each do?

### A. AI scribes / voice-to-prescription (notes and prescriptions)

**F1. Eka Care says more than 1,000 private-practice doctors use its AI scribe, EkaScribe.**
- Source: "NHA selects EkaCare for AI voice scribe in public health facilities", https://analyticsindiamag.com/ai-news/nha-selects-ekacare-for-ai-voice-scribe-in-public-health-facilities
- Publisher / date: Analytics India Magazine (AIM), 11 November 2026
- Type: News (the figure itself is from the company)
- Numbers: "more than 1,000 doctors in private practice" (EkaScribe)
- Read directly: Yes
- Note: This is the only user count I found that is clearly about *private practice*. It is the company's own figure. It does not say whether these are active users or sign-ups.

**F2. The National Health Authority (NHA) picked EkaCare to supply an ambient AI voice scribe for public health facilities. A doctor must review and approve every note.**
- Source: same AIM article as F1
- Publisher / date: AIM, 11 November 2026
- Type: News
- Numbers: "more than 15 Indian languages", including speakers switching between languages; speech model benchmarked on "6,550 real Indian consultations" (EkaCare's claim); notes are linked to the patient's ABHA (health ID) and saved as FHIR records.
- Read directly: Yes
- Note: This is for **public** facilities, not small private clinics. The article gives no count of facilities covered. A separate result says it was demonstrated at an NHA meeting in Kolkata on 5–6 November 2026, so it is very new.

**F3. Eka Care's homepage claims large numbers of clinics and doctors onboarded, plus scribe and patient-chat use.**
- Source: Eka Care homepage, https://www.eka.care
- Publisher / date: Orbi Health Pvt Ltd (Eka Care); undated figures, page copyright "© 2026"
- Type: Vendor / marketing
- Numbers: "33K+" clinics/hospitals onboarded; "90K+" doctors onboarded; "20Mn+" ABHA created; "140Mn+" records managed; "8Mn+" MedAssist Agent Bot conversations; "1Mn+" EkaScribe sessions; scribe claimed to save "12+ hours a week"; scribe supports "15+ Indian languages"
- Read directly: Yes
- Note: "Onboarded" is not the same as active use. It also mixes clinics and hospitals. Testimonials mention sending prescriptions, follow-ups and reminders on WhatsApp.

**F4. HealthPlix (an EMR for doctors) built a voice tool called HALO with Sarvam AI. It turns the consultation into a structured prescription.**
- Source: "How HealthPlix turns doctor consultations into medical records with Sarvam", https://www.sarvam.ai/stories/healthplix
- Publisher / date: Sarvam AI (customer story), 4 June 2026
- Type: Vendor / marketing case study
- Numbers: "more than 14,000 doctors" use HealthPlix; "1.5 lakh outpatient consultations every day"; "More than 50,000 consultations" completed on HALO; "97%+ accuracy on prescriptions generated through HALO"; "Approximately 5 minutes saved per consultation"
- Read directly: Yes
- Note: The page does not say how many of the 14,000 doctors use HALO (only 50,000 HALO consultations so far, which is small next to 1.5 lakh per day). It does not say whether users are small clinics. The accuracy figure is not from an independent study.

**F5. Bain says the main value of AI in Indian healthcare right now is in ambient scribing, claims and back-office work, and targeted diagnostic reading. Chatbots and symptom checkers add little.**
- Source: "AI in Indian Healthcare Delivery", https://www.bain.com/insights/ai-in-indian-healthcare-delivery/
- Publisher / date: Bain & Company with HealthQuad, 17 September 2026
- Type: Industry report
- Numbers: none for this claim
- Read directly: Yes
- Note: Bain also lists "chatbot-led scheduling, AI-driven preclinical triage, claims and billing, back-end functions, and OPD/clinical consults" as areas that can scale soon. The report is mostly about hospitals, not small clinics.

**F6. Bain gives a case study where an ambient scribe handled over 100,000 prescriptions and about 90% needed no edits.**
- Source: same Bain report as F5
- Publisher / date: Bain & Company, 17 September 2026
- Type: Industry report (the case study is probably from a hospital)
- Numbers: "more than 100,000 prescriptions"; "roughly 90% of prescriptions requiring no edits"; nurse handovers cut "from roughly 30 minutes to under five minutes"
- Read directly: Yes
- Note: The summary did not name the provider. The nurse-handover detail suggests a hospital, not a small clinic.

**F7. TatvaCare markets "TatvaPractice", an AI cloud EMR for clinics where doctors can dictate prescriptions in Hindi, English or regional languages ("VoiceRx").**
- Source: TatvaPractice product page, https://tatvacare.in/products/tatvapractice
- Publisher / date: TatvaCare; undated
- Type: Vendor / marketing
- Numbers: none
- Read directly: No (snippet)
- Note: Shows the product is offered to clinics. It is not evidence of use.

**F8. Augnito (Mumbai medical speech recognition) gives conflicting, mostly old doctor counts.**
- Sources: Analytics India Magazine startup story, https://analyticsindiamag.com/indias-first-speech-recognition-system-for-healthcare-industry-the-startup-story-of-augnito/ ; CXO Today interview, https://cxotoday.com/corner-office/changing-the-healthcare-landscape-in-india-with-augnito/
- Publisher / date: various; mostly 2022 or undated
- Type: News / interview (company figures)
- Numbers: "4000+ doctors" (undated); "7000+ doctors across 150+ hospitals" (2022); "240+ hospitals" (2022); "over 8000 doctors" (undated)
- Read directly: No (snippet)
- Note: Pre-2025 and inconsistent. Background only. Its named users are big hospital chains (Apollo, Max, Medanta), not small clinics.

**F9. Other voice-AI tools are named, but none shows proven small-clinic use: O-Health (voice-first clinical AI, "50,000+ consultations") and Plenome's "Ashwin AI" (used at AIIMS New Delhi; Hindi, Tamil, Telugu, Gujarati).**
- Sources: YourStory, https://yourstory.com/2026/02/startup-showing-voice-first-ai-scale-clinical-care-root-cause-analysis (February 2026, sponsored brand content); Digital Health News, https://www.digitalhealthnews.com/iit-madras-backed-startup-plenome-deploys-ai-based-prescription-tools-at-aiims-new-delhi (date not confirmed)
- Type: Vendor-sourced news / brand content
- Read directly: No (snippet)
- Note: AIIMS is a large public hospital, so that example is out of scope.

### B. AI reading of images and tests (diagnosis support)

**F10. In Delhi, AI (Qure.ai) read chest X-rays at 3,566 community camps between July 2025 and March 2026. Some screening sites were private healthcare facilities.**
- Source: "AI-assisted X-rays flag 18,377 people for TB testing in Delhi slums, 877 confirmed: study", https://theprint.in/india/ai-assisted-x-rays-flag-18377-people-for-tb-testing-in-delhi-slums-877-confirmed-study/3064481/
- Publisher / date: ThePrint (PTI feed), 7 October 2026; the study was published in the *Indian Journal of Tuberculosis*, 23 August 2026
- Type: News reporting a government-linked study (Delhi State Health Mission, The Union, Delhi TB programme)
- Numbers: "1,68,568" screened; "18,377" flagged by AI ("10.9%"); "16,866" completed molecular testing ("91.7%" of flagged); "877" confirmed TB; "520" confirmed cases per 100,000 screened
- Read directly: Yes
- Note: This is a **public programme** run in camps. The AI only flagged people for testing; it did not diagnose. There was no comparison group. Private facilities were used only as venues.

**F11. Qure.ai's own report says AI chest X-ray screening across public and private facilities in Maharashtra helped raise TB detection by about 35%.**
- Source: "Qure.ai unveils AI in Action report at India AI Impact Summit", https://www.qure.ai/news-press-coverages/qureai-unveils-aiin-action-report-at-india-ai-impact-summit-mapping-ais-ole-across-indias-public-healthcare-system
- Publisher / date: Qure.ai, 16 February 2026
- Type: Vendor / marketing (cites government health technology assessments)
- Numbers: "an estimated 35% increase in TB detection" (Maharashtra); Karnataka "over 6,400 TB cases and high-risk lung nodules"; Goa "over one lakh" X-rays, "20 confirmed lung cancer diagnoses"; cost saving "about ₹10,000 per TB case detected"
- Read directly: Yes
- Note: Vendor-published. It does not name small clinics or labs. It mostly covers the public health system.

**F12. Earlier private-sector TB work used AI X-ray reading in private X-ray labs (Nagpur), and DeepTek says about 50 imaging centres and hospitals use its TB model.**
- Sources: PATH CDSS/TB report, https://media.path.org/documents/CDSS_report_final.pdf ; NVIDIA blog on DeepTek, https://blogs.nvidia.com/blog/deeptek-ai-tuberculosis-detection-xrays/
- Publisher / date: PATH (older, pre-2025); NVIDIA (date unclear)
- Type: NGO report; vendor blog
- Numbers: "eight private CXR laboratories" (PATH, Nagpur); "around 50 imaging centers and hospitals in India" (DeepTek)
- Read directly: No (snippet)
- Note: Background only. Old or undated.

**F13. Tricog (AI ECG reading) says about 12,000 hospitals in India use its ECG analysis. Partner Omron planned to expand to clinics in fiscal 2026, with "Tricog CardioCheck" rolling out at health centres from April 2026.**
- Sources: Singapore EDB, https://www.edb.gov.sg/en/business-insights/insights/omron-to-push-ai-powered-remote-ecg-diagnosis-in-india-with-singapore-firm.html ; IndiaAI case study, https://indiaai.gov.in/case-study/ai-for-diagnosing-cardiovascular-conditions
- Publisher / date: Singapore Economic Development Board (updated 2026); IndiaAI (undated)
- Type: Government (foreign) news; government portal case study
- Numbers: "about 12,000 hospitals" (EDB); older figure "2,000 ECG diagnosis points at clinics, hospitals, and diagnostic centres" (IndiaAI, undated)
- Read directly: No (snippet)
- Note: Tricog says it works in PHCs, diagnostic clinics and smaller hospitals without cardiologists. This makes it a possible fit for small clinics, but I found **no 2025–2026 count of clinics**. The 12,000 and 2,000 figures do not agree.

**F14. AI diabetic eye screening in India is mostly studies and public-sector pilots run by optometrists, not routine small-clinic use.**
- Sources: JMIR Medical Informatics 2025 (Punjab study), https://medinform.jmir.org/2025/1/e67529/PDF ; SMART DROP trial protocol, https://pmc.ncbi.nlm.nih.gov/articles/PMC12419978/ ; Wadhwani AI blog, https://www.wadhwaniai.org/beyond-the-blind-spots-using-ai-to-prevent-blindness-in-diabetics/
- Publisher / date: JMIR (2025, but the deployment ran February–June 2022); SMART DROP protocol (May 2025); Wadhwani AI (date not confirmed)
- Type: Peer-reviewed study; study protocol; nonprofit blog
- Numbers: Punjab: images from "250 people with diabetes" checked, then used at one community health centre in Moga. SMART DROP: LV Prasad Eye Institute plus "four IDEA ... Clinics" in Hyderabad.
- Read directly: No (snippet)
- Note: The Punjab study found some vendors performed poorly (one dropped for low specificity). SMART DROP is a planned study in diabetes clinics, which is the closest thing to a small-clinic setting. Results were not found.

**F15. A dental AI platform, epikdoc, says it connects 100+ dental clinics and has done 1.8 million AI X-ray reads.**
- Source: "epikdoc Pro launches with Patient LLM and XRAY AI to redefine trust in dentistry", https://www.tribuneindia.com/news/business/epikdoc-pro-launches-with-patient-llm-and-xray-ai-to-redefine-trust-in-dentistry
- Publisher / date: The Tribune (NewsVoir press release), 10 November 2025
- Type: Press release (paid/sponsored)
- Numbers: "more than 100" clinics connected; "640+" doctors; "over 13,000" second opinions; "more than 1.8 million" AI X-ray reads; clinic revenue growth "up to 30 percent"; doctor time saved "5-7 hours weekly"
- Read directly: Yes
- Note: All numbers are the company's own. No clinics are named. It also offers voice-to-notes ("EpikVoice"). Another dental AI firm, Muskan.AI, was mentioned in May 2025 trade press (snippet only, https://www.clinicalleader.com/doc/smarter-dentistry-starts-here-muskan-ai-enhances-diagnostics-imaging-patient-care-0001).

**F16. SigTuple's AI100 (AI microscope for blood and urine slides) was reported in "over 180 labs and hospitals" in July 2024.**
- Source: YourStory, https://yourstory.com/2024/07/combatting-misdiagnosis-sigtuple-is-automating-examination-of-medical-images-to-create-better-outcomes-for-patients
- Publisher / date: YourStory, July 2024
- Type: News (company figure)
- Numbers: "over 180 labs and hospitals"
- Read directly: No (snippet)
- Note: Pre-2025, so background only. Named customers are big chains (HCG, Manipal, SRL). I found no 2025–2026 count.

### C. Claims and billing

**F17. AI in health insurance claims is growing, but it runs on the insurer's side, not inside small clinics.**
- Sources: Digital Health News on Star Health, https://www.digitalhealthnews.com/star-health-targets-ai-driven-settlement-for-majority-of-cashless-claims ; Indian Pharma Post on Medi Assist, https://www.indianpharmapost.com/healthcare/medi-assist-unveils-ai-powered-platforms-to-accelerate-cashless-health-insurance-claims-21252
- Publisher / date: 2026 (Medi Assist launch August 2026)
- Type: News (company figures)
- Numbers: Star Health: "Around 20% of claims are processed straight through using AI without human intervention", aiming for "over 50% in two years". Medi Assist: "more than 50% of cashless pre-authorisation requests are now processed in under five minutes"
- Read directly: No (snippet)
- Note: Small clinics may benefit from faster approvals, but they are not the ones using the AI. I found nothing on nursing homes. A vendor piece mentions CareFi targeting small and mid-sized hospitals (vendor source).

---

## Sub-question 3: Is there any survey or count of how many clinics use AI?

**F18. Elsevier's "Clinician of the Future 2025" survey found that over 40% of Indian clinicians used AI for work, up from 12% the year before.**
- Source: "40% of Indian clinicians use AI; adoption triples since last year: Report", https://www.ibef.org/news/40-of-indian-clinicians-use-artificial-intelligence-ai-adoption-triples-since-last-year-report
- Publisher / date: IBEF (reporting Elsevier), 1 October 2025
- Type: Industry survey (reported by a government-linked trade body)
- Numbers: India sample "275" clinicians (of 2,200 in 109 countries); "over 40%" use AI, up from "12%"; global average "48%"; China "71%"; "52%" of Indian clinicians expect most patients to self-diagnose with AI soon
- Read directly: Yes
- Note: All clinicians, not small clinics. The India sample is small.

**F19. An Elsevier press release in March 2026 said "nearly 41%" of Indian clinicians had used an AI tool for work, up from 26% in 2024.**
- Source: "How India can move towards responsible AI in health", https://www.elsevier.com/about/press-releases/how-india-can-move-towards-responsible-ai-in-health
- Publisher / date: Elsevier, 19 March 2026
- Type: Industry survey (press release)
- Numbers: "Nearly 41%"; up from "26% in 2024"; "79%" of Indian clinicians are seeing more patients than two years ago
- Read directly: Yes
- Note: **Conflicts with F18.** F18 says the earlier figure was 12%; this says 26% in 2024. No sample size given.

**F20. Elsevier's "Clinician of the Future 2026" (July 2026) put AI use at 42% in India versus 49% globally. Indian clinicians reported more trust and training than the global average.**
- Source: "Indian clinicians trust AI more than global peers, but adoption still lags, reveals report", https://analyticsindiamag.com/ai-news/indian-clinicians-trust-ai-more-than-global-peers-but-adoption-still-lags-reveals-report
- Publisher / date: Analytics India Magazine, 21 July 2026
- Type: News reporting an industry survey
- Numbers: AI use "42%" India vs "49%" global; trust "43%" vs "37%"; adequate AI training "44%" vs "32%"; good AI governance "53%" vs "40%"; global sample "2,757 clinicians (2,065 doctors and 692 nurses) across 118 countries"; India sample not stated
- Read directly: Yes
- Note: See F21 for a conflicting figure from the same report.

**F21. Another write-up of the same 2026 Elsevier report says 48% of Indian doctors use AI, and most of them rely on general tools like ChatGPT rather than medical AI tools.**
- Source: "Clinical AI tools vs generic chatbots: India", https://www.omnicuris.com/medshots/daily_updates/clinical-ai-tools-vs-generic-chatbots-india_21-Jul-26_16-22
- Publisher / date: Omnicuris (medical education company), about 21 July 2026 (date taken from URL)
- Type: Blog / news summary by a company that sells clinical education
- Numbers: "48%" of Indian doctors use AI at work; of these, "54%" frequently or always rely on general-purpose tools; "26%" regularly use clinical-specific platforms. Nurses: "71%" use general tools, "46%" specialised. General tools are used for research, education, drug information, and some patient education, documentation and basic decision support.
- Read directly: Yes
- Note: **48% here vs 42% in F20 for the same report.** The fact-checker should check the original Elsevier report. Elsevier's own July 2026 press release (https://www.elsevier.com/en-gb/about/press-releases/elsevier-survey-finds-indian-clinicians-embracing-ai-and-trusted-clinical-tools, read directly) gave **no numbers**. It only said clinicians "are turning to general-purpose AI tools that may not be designed or validated for healthcare environments." **Important for "top 5":** using ChatGPT-style tools for reference and drug information may be one of the most common real uses, even though it is not a clinic "product".

**F22. Bain says EMR use in Indian hospitals is about 35%, and most small and mid-sized hospitals still keep records on paper.**
- Source: Bain report (as F5), https://www.bain.com/insights/ai-in-indian-healthcare-delivery/
- Publisher / date: Bain & Company, 17 September 2026
- Type: Industry report
- Numbers: EMR use "from 18% in 2018 to about 35% today"; US/UK "above 90%"; "most small- and mid-sized hospitals still document on paper"
- Read directly: Yes
- Note: This strongly suggests that AI tools built on top of EMRs (scribes, decision support) reach only a small share of small facilities.

**F23. In a 2025 survey of informal (unqualified) rural health providers, most believed AI could help diagnose TB, but fewer were willing to try it.**
- Source: "Understanding Providers' Attitude Toward AI in India's Informal Health Care Sector: Survey Study", https://formative.jmir.org/2025/1/e54156 (listing: https://www.isb.edu/faculty-and-research/research-directory/most-believe-in-artificial-intelligence-but-many-do-not-want-to-try-providers-attitude-towards-artificial-intelligence-in-indias-informal-healthcare-sector-a-case-of-tb-diagnosis)
- Publisher / date: JMIR Formative Research (Kumar et al., Indian School of Business), February 2025
- Type: Peer-reviewed study
- Numbers: "406" providers surveyed in Jharkhand and Gujarat; "93.7% (270/288)" believed AI could improve TB diagnosis; "69.4% (200/288)" willing to try AI; Gujarat "73.4% (155/211)", Jharkhand "58.4% (45/77)"
- Read directly: No (snippet). The full text would not load; the ISB listing page loaded but gave only the title, authors and date.
- Note: Informal providers are not "small clinics" as the plan defines them, but they are the closest peer-reviewed survey of small, rural practitioners I found. This measures attitudes, not real use.

**F24. A vendor page says fewer than 8% of chatbot or digital appointment systems in Indian clinics offered any Hindi support.**
- Source: Innovative AIS case study, https://innovativeais.com/case-studies/ai-multilingual-clinic-chatbot.php
- Publisher / date: Innovative AI Solutions (Delhi vendor); undated
- Type: Vendor / marketing
- Numbers: "fewer than 8%"
- Read directly: No (snippet)
- Note: I could not trace the original survey. Do not use without checking.

**No survey counting how many small clinics use AI (by tool type) was found.** See Gaps.

---

## Sub-question 4: What role do government programmes play?

**F25. eSanjeevani, the government's telemedicine service, has an AI clinical decision support system (CDSS) that suggests possible diagnoses to doctors during teleconsultations.**
- Source: Wadhwani AI CDSS impact page, https://www.wadhwaniai.org/impact/healthcare-solutions/cdss/
- Publisher / date: Wadhwani AI (nonprofit developer); figures "as of September 2026"; operating since April 2023
- Type: Nonprofit / developer report
- Numbers: "319 million" teleconsultations; "222 million" patients; 28 states and 8 UTs; "62%" of users said consultations were shorter; "85.7%" intend to keep using it; "89.7%" found symptom questions relevant; "92.5%" rated summaries "clear or clear but improvable"; English plus 12 Indian languages
- Read directly: Yes
- Note: This is **public sector** (Ayushman Arogya Mandir health centres and hub doctors), not private small clinics. No accuracy figure is given. "Teleconsultations" is the whole platform; not all used the AI.

**F26. All India Radio reported that eSanjeevani passed 50 crore teleconsultations and that its AI-CDSS won a Gold Award at the National Awards for e-Governance 2026.**
- Source: "eSanjeevani achieves milestone of 50 cr teleconsultations from across the country", https://newsonair.gov.in/esanjeevani-achieves-milestone-of-50-cr-teleconsultations-from-across-the-country/
- Publisher / date: All India Radio News (government broadcaster), 6 October 2026
- Type: Government news
- Numbers: "over 50 crore" teleconsultations; "more than 1.42 lakh" Ayushman Arogya Mandir spokes; "over 19,000" hubs; "over two lakh" registered providers; "2.5 to 3 lakh" consultations a day; "15" languages
- Read directly: Yes
- Note: Does not mention private clinics.

**F27. A March 2025 Health Ministry press release said 12 million eSanjeevani consultations had been aided by AI-recommended diagnoses.**
- Source: MoHFW press release, https://mohfw.gov.in/press-info/8561
- Publisher / date: Ministry of Health and Family Welfare, March 2025
- Type: Government
- Numbers: "196 million eSanjeevani consultations benefitted from standardized data capture"; "12 million consultations have been aided by AI-recommended diagnoses"
- Read directly: No (snippet; the page returned "403 Forbidden")
- Note: Useful because it separates AI-aided consultations (12 million) from all consultations. The ratio in F25 may be similar, but I could not check.

**F28. A 2025 preprint on eSanjeevani's AI says the symptom library grew to 300 symptoms in 2025, and a July 2025 provider survey found high acceptance.**
- Source: "AI Clinical Decision Support System (CDSS) for Teleconsultations in eSanjeevani...: A Prospective Implementation Study", https://www.medrxiv.org/content/10.1101/2025.11.22.25340800.full.pdf ; follow-up preprint, https://sciety.org/articles/activity/10.64898/2026.10.12.26365316
- Publisher / date: medRxiv preprint (AIIMS Rishikesh with Wadhwani AI), November 2025; second preprint October 2026
- Type: Study (preprint, **not peer reviewed**)
- Numbers: "300 symptoms (2025)"
- Read directly: No (snippet; medRxiv returned "403 Forbidden")

**F29. ABDM (the national digital health mission) had far fewer private facilities connected than government ones. Small clinics are paid digital-health incentives indirectly, through their software companies.**
- Sources: PIB release, https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/jan/doc2025120487301.pdf ; DHIS corrigendum, https://abdm.gov.in:8081/uploads/Corrigendum_to_Digital_Health_Incentive_Scheme_vf_e4f1ca0b19.pdf ; Lok Sabha reply, https://eparlib.sansad.in/bitstream/123456789/3010991/1/AU5606_q8oGLz.pdf
- Publisher / date: PIB (December 2024 data); NHA (DHIS documents); Parliament (2 April 2025 data)
- Type: Government
- Numbers: "1,52,544 healthcare facilities are using an ABDM enabled software including 1,31,065 government and 21,479 private facilities" (December 2024); "289 digital health IT systems are integrated with ABDM, out of which 66 are public while the remaining 223 are private as of 2 April 2025"; DHIS example: facility earns "Rs 20 per token" above the first 100, software company "Rs 5"; for "Clinics/small hospitals", incentive goes to "Digital Solution Companies"
- Read directly: No (snippet)
- Note: ABDM is not AI. But it matters: AI scribes like EkaScribe (F1–F3) advertise ABDM compliance and ABHA linking, so ABDM shapes which AI tools clinics pick. A later MoHFW figure ("more than 17,000 private facilities") conflicts with 21,479.

**F30. The Health Ministry released a national Strategy for AI in Healthcare (SAHI) and a testing system for health AI (BODH) at the India AI Impact Summit in February 2026.**
- Source: PIB backgrounder, https://pib.gov.in/PressReleasePage.aspx?PRID=2235388
- Publisher / date: Press Information Bureau, February 2026
- Type: Government
- Numbers: none found
- Read directly: No (snippet; the page returned "403 Forbidden")
- Note: This is policy, not use. No clinic-level detail found.

**F31. ICMR's main AI guidance is still its 2023 "Ethical Guidelines for Application of AI in Biomedical Research and Healthcare" (10 patient-centred principles). I found no 2025–2026 revision.**
- Source: https://www.icmr.gov.in/icmrobject/custom_data/pdf/Ethical-guidelines/Ethical_Guidelines_AI_Healthcare_2023.pdf
- Publisher / date: ICMR, 2023
- Type: Government
- Read directly: No (snippet)
- Note: Background only (pre-2025).

**F32. The NHA used Sarvam's AI voice agents to phone citizens about a health scheme, reaching 1.4 million people in 5 Indian languages. This was by phone call, not WhatsApp, and did not involve clinics.**
- Source: "NHA reached 1.4 million citizens to drive scheme awareness using Sarvam's voice agents", https://www.sarvam.ai/stories/nha
- Publisher / date: Sarvam AI, 11 February 2026
- Type: Vendor case study
- Numbers: "1.4 million" citizens reached; "2.57 million" attempts; "53%" connectivity; "410,000" interested; enrolments in target states up "42%" (8,700 to 12,400 a day); languages: Hindi, Kannada, Marathi, Odia, Punjabi
- Read directly: Yes
- Note: Shows that voice AI in Indian languages works at scale on basic phones. It is government outreach, not clinic use. The page itself says the enrolment rise shows correlation, not proof of cause.

---

## Sub-question 5: What are clinics using on WhatsApp or in Indian languages?

**F33. A busy paediatric clinic in Coimbatore (a tier-2 city) runs patient contact mainly through WhatsApp, including voice notes and videos from parents. But the sorting is done by a trained human assistant, not AI.**
- Source: "From Texts to Triage: The WhatsApp Clinic Experience", https://blogs.bmj.com/bmjgh/ (post ID 40028)
- Publisher / date: BMJ Global Health blog (authors from ISB's Max Institute and Dr Saranya Manickaraj of Saranya Clinic), 14 January 2025
- Type: Blog by researchers and a practising doctor (a named small clinic)
- Numbers: WhatsApp connects the doctor to "over 12,000 patients a year"; "100 to 150 messages" a day; end-of-day review takes "over an hour"
- Read directly: Yes
- Note: **The article does not mention AI or chatbots at all.** This is good evidence that WhatsApp is central to small-clinic work, and that there is a clear gap AI could fill. It is not evidence that AI is already used.

**F34. Many Indian vendors sell WhatsApp AI chatbots to clinics for booking, reminders and FAQs, often in several Indian languages.**
- Sources: AiSensy patient-queries agent, https://aisensy.com/whatsapp-ai-agent-library/patient-queries ; AiSensy clinic guide, https://m.aisensy.com/blog/whatsapp-for-clinics-and-medical-centers/ ; Edesy WhatsApp voice AI, https://edesy.in/whatsapp-voice-ai/use-cases/healthcare ; CallMissed guide, https://www.callmissed.com/blog/whatsapp-appointment-reminders-clinics-india-guide
- Publisher / date: various vendors; 2026 or undated
- Type: Vendor / marketing
- Numbers: one vendor plan "₹3,500 a month"; claims of "20+ Indian languages" and "22+ Indian languages" (voice)
- Read directly: No (snippet)
- Note: These show the products exist and their price. They give no independent user counts. One vendor says its bot hands clinical questions to staff and never triages emergencies alone.

**F35. Sarvam's "Samvaad" AI voice and chat agents launched on WhatsApp in 11 Indian languages.**
- Source: "Sarvam's Samvaad Voice, Chat AI Agents Hit WhatsApp in 11 Indian Languages", https://analyticsindiamag.com/ai-news-updates/sarvams-samvaad-voice-chat-ai-agents-hit-whatsapp-in-11-indian-languages
- Publisher / date: Analytics India Magazine; 2026 (exact date not confirmed)
- Type: News
- Numbers: "11 Indian languages"
- Read directly: No (snippet)
- Note: General platform, not health-specific. No clinic users named.

**F36. A Microsoft Research study tested "CataractBot", an AI WhatsApp bot that answers cataract patients' questions, with doctors checking its answers.**
- Source: "CataractBot: An LLM-Powered Expert-in-the-Loop Chatbot for Cataract Patients", https://arxiv.org/html/2402.04620v5
- Publisher / date: arXiv preprint (Microsoft Research and Sankara Eye Foundation); first version 2024, revised later
- Type: Study (preprint)
- Numbers: "49 cataract surgery patients/attendants, four doctors, and two patient coordinators"
- Read directly: No (snippet)
- Note: Tertiary eye hospital, not a small clinic. Patients trusted it because doctors checked the answers. A similar bot, ASHABot, serves community health workers (Microsoft Research).

**F37. A BCG survey (July–August 2026) found 61% of Indians would rather get instant AI or online health answers than wait for a doctor.**
- Source: "Six in 10 Indians would rather get instant health advice from AI chatbots than wait for a doctor, survey finds", https://thesouthfirst.com/health/six-in-10-indians-would-rather-get-instant-health-advice-from-ai-chatbots-than-wait-for-a-doctor-survey-finds/
- Publisher / date: The South First, 15 November 2026 (reporting a BCG report)
- Type: News reporting an industry survey
- Numbers: "61%" prefer instant AI or online answers; "60%" trust AI/online information as much as professional advice; total sample "9,914 consumers across 10 countries"; India score "66/100" on BCG's consumerisation index
- Read directly: Yes
- Note: About **patients**, not clinics. It measured preference, not use. It covered "AI or online" sources together. It may explain why clinics face pressure to offer instant WhatsApp replies.

---

## Sub-question 6: What do doctors themselves say?

**F38. Indian doctors say they would trust AI tools more if they were easy to use, checked by medical experts, and showed their sources.**
- Source: Omnicuris summary of Elsevier Clinician of the Future 2026 (as F21), https://www.omnicuris.com/medshots/daily_updates/clinical-ai-tools-vs-generic-chatbots-india_21-Jul-26_16-22
- Publisher / date: Omnicuris, about 21 July 2026
- Type: Blog summarising an industry survey
- Numbers: "68%" want ease of use; "67%" value independent clinical validation; "64%" want the tool to cite references
- Read directly: Yes

**F39. The Coimbatore paediatrician said she worries about having no legal protection when advising patients over WhatsApp.**
- Source: BMJ Global Health blog (as F33)
- Publisher / date: 14 January 2025
- Type: Blog by researchers and a named doctor
- Quote: "I want to be there for my patients, but I also know I don't have the legal cover on WhatsApp."
- Read directly: Yes

**F40. The IMA's national president, Dr R V Asokan, has said AI "cannot replace doctors" but can assist them. I found no formal IMA survey or position paper on AI for 2025–2026.**
- Sources: Digital Health News, https://www.digitalhealthnews.com/ima-chief-reassures-ai-cannot-replace-doctors ; Medical Dialogues, https://medicaldialogues.in/news/health/doctors/nobody-can-replace-a-doctor-human-touch-needed-in-healthcare-ima-chief-dr-asokan-128012
- Publisher / date: date not confirmed
- Type: News
- Read directly: No (snippet)
- Note: IMA Surat's new president listed promoting AI in medicine as a priority (Outlook Business, year unclear). The NMC chair said at HealthAIcon 2026 that the main challenge is safe, responsible use. A "National AI Doctors Mission" was launched at Health AI Con on 17 May 2026 (Medical Dialogues, https://medicaldialogues.in/amp/health-ai-con/national-ai-doctors-mission-naidm-empowering-every-doctor-with-ai-for-viksit-bharat-168713). All of these are snippet-only.

**F41. In a small 2024 study, Indian health professionals said they value ChatGPT for learning and early clinical questions, but worry about reliability and privacy.**
- Source: "AI as a Medical Ally: Evaluating ChatGPT's Usage and Impact in Indian Healthcare", https://arxiv.org/abs/2401.15605
- Publisher / date: arXiv preprint (IIIT Delhi), January 2024
- Type: Study (preprint)
- Numbers: "46 survey responses and 6 in-depth interviews"
- Read directly: No (snippet)
- Note: Pre-2025 and small. Background only, but it matches F21 (heavy use of general tools).

---

## Sub-question 7: What holds adoption back?

**F42. Bain lists the main barriers as poor data quality, fitting AI into daily work, clinician trust, legal liability, unclear rules, many languages, and patchy internet in smaller towns.**
- Source: Bain report (as F5), https://www.bain.com/insights/ai-in-indian-healthcare-delivery/
- Publisher / date: Bain & Company, 17 September 2026
- Type: Industry report
- Numbers: none for barriers
- Read directly: Yes
- Note: Bain says connectivity is "often unreliable in Tier 2 and Tier 3 settings" and recommends offline-first design. It says hospital IT heads cite data governance as a top barrier.

**F43. The drug regulator (CDSCO) issued draft guidance on medical device software, including AI, on 21 October 2025. Sources say a final version followed in July 2026, but the date is uncertain.**
- Sources: CDSCO draft, https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2018/UploadPublic_NoticesFiles/Draft%20guidance%20document%20on%20Medical%20Device%20Software%2021%2010%202025.pdf ; National Law Review, https://natlawreview.com/article/code-compliance-decoding-indias-medical-device-software-guidance ; Cyril Amarchand blog, https://corporate.cyrilamarchandblogs.com/2026/01/medical-device-as-software-has-cdsco-guidance-changed-the-rules/
- Publisher / date: CDSCO (21 October 2025); law-firm commentary (January 2026 onward)
- Type: Government; legal commentary
- Numbers: final guidance number reported as "CDSCO/MD/GD/MDSW/01/2026"; final date given as 21 July 2026 by one source and 27 July 2026 by another
- Read directly: No (snippet)
- Note: Bain (September 2026) still says the rules do not clearly cover adaptive AI. AI that diagnoses (X-ray, ECG) is more likely to count as a medical device than a scribe. **I did not check any tool against CDSCO's approved lists.**

**F44. The DPDP Rules (data privacy) were notified in November 2025, with full compliance due by about May 2027. Clinics and labs count as "data fiduciaries" and remain responsible for their software vendors.**
- Sources: KPMG India, https://kpmg.com/in/en/insights/2025/12/the-privacy-prescription-impact-of-dpdp-act-and-rules-in-healthcare-and-life-sciences-sector.html ; Deloitte India, https://www.deloitte.com/in/en/Industries/life-sciences-health-care/strengthening-indias-healthcare-ecosystem-unlocking-data-governance-in-alignment-with-the-digital-personal-data-protection-dpdp-act-2023-and-the-dpdp-rules-2025.html ; PIB, https://static.pib.gov.in/WriteReadData/specificdocs/documents/2025/nov/doc20251117695301.pdf
- Publisher / date: KPMG (December 2025); Deloitte (2025/2026); PIB (November 2025)
- Type: Industry reports; government
- Numbers: notified "14 November 2025" (one source says 13 November); compliance by "13 May 2027"
- Read directly: No (snippet)
- Note: This matters for AI scribes that record consultations and for WhatsApp bots. Clinics need clear patient consent. One source says the deadline is tight for a sector with limited digital adoption.

**F45. India's Telemedicine Practice Guidelines require a registered doctor for any consultation, so WhatsApp bots can book and answer questions but cannot consult.**
- Source: CallMissed guide (as F34), https://www.callmissed.com/blog/whatsapp-appointment-reminders-clinics-india-guide
- Publisher / date: vendor blog; undated
- Type: Vendor blog
- Read directly: No (snippet)
- Note: This should be confirmed against the official guidelines (MoHFW/NMC, 2020).

**F46. AI X-ray screening for TB flags many people who turn out not to have TB. In Mumbai, only about 26% of AI-flagged patients were confirmed.**
- Source: Business Standard, https://www.business-standard.com/health/ai-boosts-early-tuberculosis-diagnosis-wadhwani-ai-quer-ai-lead-the-race-124071400114_1.html
- Publisher / date: Business Standard, July 2024 (header shows a 2026 date, but the URL code suggests 2024)
- Type: News
- Numbers: "around 26 per cent"
- Read directly: No (snippet)
- Note: Pre-2025. Matches F10 (only 877 of 18,377 flagged were confirmed, though not all were tested). Relevant to the plan's warning about accuracy claims.

---

## Sub-question 8: Real named examples of small clinics using AI, with results

**F47. I found no named small clinic in India with measured results from using AI.**
- What I found instead:
  - The named Coimbatore clinic (F33) uses WhatsApp heavily, but with **no AI**.
  - epikdoc (F15) claims 100+ dental clinics and "up to 30 percent" revenue growth, but **names no clinics**, and it is a paid press release.
  - HealthPlix (F4) gives results ("~5 minutes saved per consultation") but **no clinic names** or clinic sizes.
  - "Hamari Health", described in a research listing as an AI tool for small clinics with a multilingual scribe, gave **no results** (snippet only, https://synapsesocial.com/papers/W7154322076).
  - A Daily Pioneer opinion piece (2026) describes a scribe from startup Nutrolis, with no clinic named and no results (https://dailypioneer.com/news/can-ai-give-doctors-back-the-one-thing-they-are-running-out-of-time).
- Type: (summary of a gap)

---

## Summary of the main use cases that came up

| Use case | Evidence strength | Small-clinic fit | Main sources |
|---|---|---|---|
| AI scribe / voice-to-prescription (incl. Indian languages) | Medium. Several vendors with user numbers, Bain names it the top value area, NHA backing. All user counts come from vendors. | Good (phone/tablet, private practice) | F1–F6, F22 |
| General AI chatbots (ChatGPT etc.) for reference, drug info, patient education | Medium. Elsevier surveys show 40–48% of clinicians use AI, most with general tools. Not specific to small clinics. | Very good (free, on phone) | F18–F21, F41 |
| AI reading of X-rays and ECGs (TB, chest, ECG, dental) | Medium-strong for public programmes; weak for private small clinics | Mixed (needs X-ray/ECG machine; suits labs and diagnostic centres) | F10–F13, F15, F16 |
| WhatsApp / multilingual patient chatbots (booking, reminders, FAQs) | Weak. Mostly vendor pages. A named clinic shows WhatsApp is central, but uses humans, not AI. | Very good in principle | F3, F33–F35 |
| AI decision support (diagnosis suggestions) | Strong in public sector (eSanjeevani); weak in private clinics (one vendor feature) | Unclear for private clinics | F3, F25–F28 |
| Claims / billing AI | Exists, but on the insurer/TPA side | Indirect only | F17 |

## Gaps

1. **No survey of small clinics.** No source counts how many small clinics in India use any type of AI. The surveys found cover "clinicians in India" in general (Elsevier) or informal rural providers (JMIR).
2. **No named small clinic with AI results.** See F47.
3. **Elsevier figures conflict.** The 2026 report is given as 42% (AIM) and 48% (Omnicuris). The baseline is given as 12% (F18) and 26% for 2024 (F19). The original report should be checked.
4. **Vendor numbers are unverified.** EkaCare (33K+ clinics/hospitals, 90K+ doctors), HealthPlix (14,000 doctors), epikdoc (100+ clinics), Tricog (12,000 hospitals). None says how many are active users or small clinics.
5. **WhatsApp AI in clinics.** Many products, but no independent evidence of how many clinics use them or how well they work in Indian languages.
6. **Billing/claims AI inside small clinics.** Nothing found. AI claims work is on the insurer side.
7. **Diagnostic labs and pathology.** Little 2025–2026 data (SigTuple's last count is from 2024).
8. **IMA position.** No formal IMA survey or statement on AI for 2025–2026; only informal remarks.
9. **CDSCO approval status.** I did not check whether any named tool is approved or listed by CDSCO. The final guidance date is also unclear.
10. **Metro vs small-town split.** Almost no source says whether use is concentrated in metro cities. Bain says EMR growth is in large urban chains, and Tier 2/3 internet is unreliable.

## Pages that blocked access (findings came from snippets only)

Deccan Herald (Elsevier 2025 story), MoHFW press release 8561, medRxiv eSanjeevani preprint, PIB backgrounder on SAHI, YourStory Eka Care article (November 2025), JMIR Formative full text. The fact-checker may need to open these by hand.
