"""General Education Part 1 (`curYil=3146`): `CRP 101`, `DOU 101`, `ENG 201`, and `ENG 400`.

Each general-education course has 2 DAG-chained units (per Section 3.1) with zero cross-course
prerequisite edges (per Section 3.3):
  - CRP 101 Career Planning (Sem 1, 2 ECTS)
  - DOU 101 Understanding University and Critical Thinking (Sem 1, 1 ECTS)
  - ENG 201 Critical Reading and Writing in English (Sem 1, 4 ECTS)
  - ENG 400 Business English (Sem 2, 4 ECTS)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- CRP 101: Career Planning (Semester 1, 1151..1152) ---
    {
        "slug": "crp101-self-assessment-swot",
        "name": "CRP 101: Competency Discovery, Personal SWOT Analysis & Exchange Mobility",
        "description": (
            "Career planning stages, hard vs transferable competencies, Holland `RIASEC` interest "
            "profiles, internal vs external personal `SWOT` matrices, SMART career goals, and "
            "Erasmus+ international mobility learning agreements."
        ),
        "display_order": 1151,
        "prereqs": [],
    },
    {
        "slug": "crp101-cv-communication-sectors",
        "name": "CRP 101: ATS-Ready CVs, Cover Letters, STAR Interviews & Sector Exploration",
        "description": (
            "Reverse-chronological engineering CV and tailored cover-letter structure, Applicant "
            "Tracking System (`ATS`) parsability, behavioral `STAR` (`Situation, Task, Action, Result`) "
            "interview storytelling, R&D/product/consulting sectors, and entrepreneurship basics."
        ),
        "display_order": 1152,
        "prereqs": ["crp101-self-assessment-swot"],
    },
    # --- DOU 101: Understanding University and Critical Thinking (Semester 1, 1161..1162) ---
    {
        "slug": "dou101-university-orientation",
        "name": "DOU 101: Bologna ECTS Credits, Academic Regulations, Integrity & Research Literacy",
        "description": (
            "Bologna Process `ECTS` workload calculation and weighted `GPA`/`CGPA` rules, university "
            "academic/administrative units, peer-reviewed database search (`Boolean` operators), and "
            "scientific research ethics vs plagiarism, fabrication, falsification, and salami slicing."
        ),
        "display_order": 1161,
        "prereqs": [],
    },
    {
        "slug": "dou101-critical-thinking",
        "name": "DOU 101: Deductive/Inductive Reasoning, Cognitive Biases & Logical Fallacies",
        "description": (
            "Deductive validity/soundness vs inductive strength, confirmation/anchoring/survivorship "
            "cognitive biases, formal fallacies (affirming the consequent, denying the antecedent), "
            "and informal fallacies (`ad hominem`, `straw man`, `false dilemma`, `post hoc`)."
        ),
        "display_order": 1162,
        "prereqs": ["dou101-university-orientation"],
    },
    # --- ENG 201: Critical Reading and Writing in English (Semester 1, 1171..1172) ---
    {
        "slug": "eng201-academic-reading",
        "name": "ENG 201: Skimming/Scanning, Rhetorical Analysis & Source Credibility in English",
        "description": (
            "Skimming for macro-thesis vs scanning for specific data, author tone and rhetorical "
            "appeals (`ethos`, `pathos`, `logos`), distinguishing empirical claims from assumptions, "
            "contextual academic vocabulary (`AWL`), and `CRAAP` source evaluation."
        ),
        "display_order": 1171,
        "prereqs": [],
    },
    {
        "slug": "eng201-essay-argumentation",
        "name": "ENG 201: Thesis Statements, Paragraph Cohesion, Paraphrasing & APA Citation",
        "description": (
            "Debatable thesis statements, `PEEL`/`MEAL` body-paragraph unity, logical discourse "
            "markers (`nevertheless`, `consequently`, `conversely`), syntactic paraphrasing vs "
            "patchwriting, APA/IEEE in-text citations, and counterargument refutation."
        ),
        "display_order": 1172,
        "prereqs": ["eng201-academic-reading"],
    },
    # --- ENG 400: Business English (Semester 2, 1251..1252) ---
    {
        "slug": "eng400-business-correspondence",
        "name": "ENG 400: Formal Register, Workplace Emails, Memos & Executive Reports",
        "description": (
            "Formal vs semi-formal register in professional correspondence, action-oriented email "
            "subject lines, polite modal hedging, memos and executive incident/status reports, and "
            "past-simple/present-perfect/past-perfect timeline accuracy."
        ),
        "display_order": 1251,
        "prereqs": [],
    },
    {
        "slug": "eng400-meetings-presentations",
        "name": "ENG 400: Chairing Meetings, Data-Driven Presentations & Workplace Negotiation",
        "description": (
            "Agenda setting, turn-taking, and action-item minutes in meetings, signposting and "
            "describing KPI trend charts (`surge`, `plateau`, `dip`) in presentations, and conditional "
            "`if`/`unless`/`provided that` bargaining in professional negotiations."
        ),
        "display_order": 1252,
        "prereqs": ["eng400-business-correspondence"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- CRP 101 Unit 1: crp101-self-assessment-swot (5 EN + 2 TR) ---
    {
        "topic_slug": "crp101-self-assessment-swot",
        "title": "How to Conduct a Personal SWOT Analysis (Strengths, Weaknesses, Opportunities, Threats)",
        "description": (
            "Step-by-step walkthrough separating controllable internal factors (`S`/`W`) from "
            "external market and industry trends (`O`/`T`)."
        ),
        "external_url": "https://www.youtube.com/watch?v=1tCcUsncXpE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "title": "MIT Career Advising & Professional Development (`CAPD`): Career Exploration Guide",
        "description": (
            "University career framework covering values/skills self-assessment, informational "
            "interviews, and early-semester career roadmaps."
        ),
        "external_url": "https://capd.mit.edu/channels/explore-careers/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "title": "European Commission Erasmus+ Guide: Studying Abroad, Learning Agreements & ECTS Recognition",
        "description": (
            "Official student guide to Erasmus+ exchange eligibility, Online Learning Agreements, "
            "and full home-university credit recognition."
        ),
        "external_url": "https://erasmus-plus.ec.europa.eu/opportunities/opportunities-for-individuals/students/studying-abroad",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "title": "SWOT & TOWS Strategic Matching Matrix Reference",
        "description": (
            "Explains how `SO`, `WO`, `ST`, and `WT` strategies convert raw SWOT lists into "
            "concrete skill-development plans."
        ),
        "external_url": "https://en.wikipedia.org/wiki/SWOT_analysis",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "title": "O*NET OnLine Interactive Abilities & Engineering Role Explorer",
        "description": (
            "Interactive occupational database matching cognitive/technical abilities (`RIASEC` "
            "interests and competencies) to real software and engineering roles."
        ),
        "external_url": "https://www.onetonline.org/find/descriptor/browse/1.A",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "title": "Yetkin Gençler (YetGen): Bireysel SWOT Analizi Nasıl Yapılır?",
        "description": (
            "Üniversite öğrencileri için güçlü/gelişime açık yönler ile dış fırsat/tehditlerin "
            "analizini anlatan Türkçe kariyer eğitimi."
        ),
        "external_url": "https://www.youtube.com/watch?v=npvPHi0pMoo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "title": "Kariyer Planlama Dersi: Yetkinlik Keşfi ve Kariyer Yönetimi Temel Kavramları",
        "description": (
            "Üniversite Kariyer Planlama müfredatına paralel olarak yetenek, ilgi ve hedef "
            "belirleme aşamalarını işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=0FKCQgf5Ilk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- CRP 101 Unit 2: crp101-cv-communication-sectors (5 EN + 2 TR) ---
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "title": "Harvard Business Review: Using the `STAR` Method in Behavioral Job Interviews",
        "description": (
            "Concise breakdown structuring interview answers into `Situation`, `Task`, `Action`, "
            "and measurable `Result`."
        ),
        "external_url": "https://www.youtube.com/watch?v=XhLwK62-KZo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "title": "Harvard Mignone Center for Career Success: Creating Effective Resumes, CVs & Cover Letters",
        "description": (
            "University templates, action-verb bullet formulas, and tailored cover-letter "
            "structures for technical undergraduates."
        ),
        "external_url": "https://careerservices.fas.harvard.edu/channels/create-a-resume-cv-or-cover-letter/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "title": "Tech Interview Handbook: Software Engineering Resume & ATS Optimization Guide",
        "description": (
            "Practical engineering guide on single-column `ATS` parsability, quantified impact "
            "metrics (`X-Y-Z` formula), and project descriptions."
        ),
        "external_url": "https://www.techinterviewhandbook.org/resume/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "title": "MIT CAPD: Mastering the `STAR` Method for Competency-Based Interviews",
        "description": (
            "Provides concrete engineering/teamwork `STAR` examples and common pitfalls (vague `'we'` "
            "statements vs individual contribution)."
        ),
        "external_url": "https://capd.mit.edu/resources/the-star-method-for-behavioral-interviews/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "title": "Tech Interview Handbook: Interactive Behavioral Interview Question Bank & Self-Drills",
        "description": (
            "Structured self-practice prompts and evaluation rubrics covering conflict resolution, "
            "ownership, deadlines, and technical trade-offs."
        ),
        "external_url": "https://www.techinterviewhandbook.org/behavioral-interview/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "title": "Mühendisler İçin Profesyonel ve ATS Uyumlu CV Hazırlama Rehberi",
        "description": (
            "Mühendislik öğrencileri için proje, staj ve teknik yetkinlik odaklı özgeçmiş "
            "tasarımını anlatan Türkçe rehber video."
        ),
        "external_url": "https://www.youtube.com/watch?v=QyhIqa6ZB8w",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "title": "Sertaç Yay: ATS (Aday Takip Sistemi) Uyumlu CV Hazırlama İlkeleri",
        "description": (
            "İşe alım yazılımlarının özgeçmişleri nasıl taradığını ve kaçınılması gereken biçim "
            "hatalarını açıklayan Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=Xbs9pXr4hi4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    # --- DOU 101 Unit 1: dou101-university-orientation (5 EN + 2 TR) ---
    {
        "topic_slug": "dou101-university-orientation",
        "title": "The Open University: Academic Integrity & Understanding Plagiarism",
        "description": (
            "Clear introduction to attribution, common knowledge, self-plagiarism, and ethical "
            "university scholarship."
        ),
        "external_url": "https://www.youtube.com/watch?v=bH2MLTMVbxg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "title": "European Commission: European Credit Transfer and Accumulation System (`ECTS`) Guide",
        "description": (
            "Official Bologna Process reference explaining `60 ECTS` annual student workload "
            "(`25–30 hours` per `1 ECTS`), transcripts, and Diploma Supplements."
        ),
        "external_url": "https://education.ec.europa.eu/education-levels/higher-education/inclusive-and-connected-higher-education/european-credit-transfer-and-accumulation-system",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "title": "MIT Academic Integrity Handbook: Plagiarism, Collaboration & Code Reuse Boundaries",
        "description": (
            "Concrete university handbook distinguishing authorized study discussion from "
            "unauthorized code/text copying and mosaic patchwriting."
        ),
        "external_url": "https://integrity.mit.edu/handbook/what-plagiarism",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "title": "Purdue OWL: Avoiding Plagiarism — Research Notes, Attribution & Common Knowledge",
        "description": (
            "Detailed academic guide on when citations are required and how to document sources "
            "cleanly during research."
        ),
        "external_url": "https://owl.purdue.edu/owl/avoiding_plagiarism/index.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "title": "BBC Learning English — Go The Distance: Interactive University Study Skills Course",
        "description": (
            "Self-paced university orientation activities covering lectures, time management, "
            "academic integrity, and critical seminars."
        ),
        "external_url": "https://www.bbc.co.uk/learningenglish/english/course/go-the-distance",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "title": "DEÜ Edebiyat Fakültesi: Akademik Dürüstlük, Bilimsel Etik ve İntihal",
        "description": (
            "Üniversite yaşamında bilimsel araştırma etiği, kaynak gösterme zorunluluğu ve intihal "
            "türlerini açıklayan Türkçe akademik seminer."
        ),
        "external_url": "https://www.youtube.com/watch?v=PRk3TfY8sC8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 28,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "title": "Bilimsel Araştırma ve Yayın Etiği: İntihal, Uydurma, Çarpıtma ve Dilimleme",
        "description": (
            "YÖK bilimsel araştırma ve yayın etiği ilkeleri çerçevesinde etik ihlal türlerini "
            "örneklerle inceleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=WzhJDqBmZL8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- DOU 101 Unit 2: dou101-critical-thinking (5 EN + 2 TR) ---
    {
        "topic_slug": "dou101-critical-thinking",
        "title": "Crash Course Scientific Thinking: Introduction to Cognitive Biases & Heuristics",
        "description": (
            "Explains System 1 vs System 2 thinking, confirmation bias, availability heuristic, "
            "and structured debiasing habits."
        ),
        "external_url": "https://www.youtube.com/watch?v=d2r7Bk1NlgU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 13,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "title": "Wireless Philosophy (`Wi-Phi`): Critical Thinking — Anchoring & Evidence Evaluation",
        "description": (
            "University philosophy short lecture analyzing how initial numerical anchors distort "
            "subsequent estimation."
        ),
        "external_url": "https://www.youtube.com/watch?v=NFiDdbquWJY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 9,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "title": "Stanford Encyclopedia of Philosophy: Fallacies (Formal & Informal Taxonomy)",
        "description": (
            "Comprehensive academic reference analyzing fallacies of relevance, presumption, "
            "ambiguity, and formal conditional errors."
        ),
        "external_url": "https://plato.stanford.edu/entries/fallacies/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "title": "Purdue OWL: Logic in Argumentative Writing & Detecting Logical Fallacies",
        "description": (
            "Concise guide with worked examples of `straw man`, `slippery slope`, `begging the "
            "question`, `hasty generalization`, and `ad hominem`."
        ),
        "external_url": "https://owl.purdue.edu/owl/general_writing/academic_writing/logic_in_argumentative_writing/fallacies.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "title": "Your Logical Fallacy Is: Interactive 24-Fallacy Case Explorer & Spot-the-Flaw Cards",
        "description": (
            "Interactive critical-thinking card deck practicing rapid identification of 24 common "
            "everyday and academic reasoning fallacies."
        ),
        "external_url": "https://yourlogicalfallacyis.com/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "title": "Khan Academy Türkçe: Biçimsel ve Serbest Safsatalar (Eleştirel Düşünme)",
        "description": (
            "Geçerli ve geçersiz çıkarım biçimlerini, biçimsel (`formal`) ve içeriksel (`informal`) "
            "safsataları anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=mCRrDDcgAvg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 11,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "title": "Khan Academy Türkçe: Sonucu Doğrulama (`Affirming the Consequent`) Safsatası",
        "description": (
            "`P ise Q; Q doğrudur; o halde P` biçimindeki koşullu mantık hatasını somut örneklerle "
            "açıklayan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=G32MOwicFH8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 9,
    },
    # --- ENG 201 Unit 1: eng201-academic-reading (5 EN + 2 TR) ---
    {
        "topic_slug": "eng201-academic-reading",
        "title": "Academic Reading Strategies: Skimming for Main Ideas vs. Scanning for Detail",
        "description": (
            "Demonstrates how to survey headings, topic sentences, and abstracts (`skimming`) "
            "before locating figures, dates, and definitions (`scanning`)."
        ),
        "external_url": "https://www.youtube.com/watch?v=RtcXr0_201A",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "title": "Teaching & Practicing Critical Reading Skills: Inference, Tone & Assumption Analysis",
        "description": (
            "Breaks down how critical readers evaluate author bias, unstated premises, and "
            "evidential sufficiency in academic articles."
        ),
        "external_url": "https://www.youtube.com/watch?v=epS3HRj0d4w",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "title": "Purdue OWL: The Rhetorical Situation — Text, Author, Audience, Purpose & Setting",
        "description": (
            "Academic reading framework analyzing how audience, exigence, and `ethos`/`pathos`/`logos` "
            "shape scholarly texts."
        ),
        "external_url": "https://owl.purdue.edu/owl/general_writing/academic_writing/rhetorical_situation/index.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "title": "Purdue OWL: Quoting, Paraphrasing, and Summarizing Academic Texts",
        "description": (
            "Compares direct quotation, close paraphrase, and executive summary when synthesizing "
            "research readings."
        ),
        "external_url": "https://owl.purdue.edu/owl/research_and_citation/using_research/quoting_paraphrasing_and_summarizing/index.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "title": "Cambridge English: Interactive B2–C1 Academic Reading Comprehension Activities",
        "description": (
            "Self-graded reading comprehension passages testing inference, vocabulary in context, "
            "and discourse structure."
        ),
        "external_url": "https://www.cambridgeenglish.org/learning-english/activities-for-learners/?skill=reading",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "title": "Akademik İngilizce Okuma Teknikleri: `Skimming` ve `Scanning` Uygulaması",
        "description": (
            "Uzun İngilizce akademik metinlerde ana fikir bulma (`skimming`) ve anahtar bilgi "
            "tarama (`scanning`) stratejilerini anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=RUYu-FQaPr4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "title": "İngilizce Akademik Okuma Parçalarında Bağlam, Çıkarım ve Soru Çözüm Taktikleri",
        "description": (
            "Paragraf bütünlüğü, bağlaç ipuçları ve yazar tutumu sorularını örnek metinler üzerinde "
            "inceleyen Türkçe eğitim videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=ZcDvQqC6Fss",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- ENG 201 Unit 2: eng201-essay-argumentation (5 EN + 2 TR) ---
    {
        "topic_slug": "eng201-essay-argumentation",
        "title": "Scribbr: How to Write a Strong, Debatable Academic Thesis Statement",
        "description": (
            "Step-by-step examples turning vague announcements or plain facts into focused, "
            "arguable thesis claims."
        ),
        "external_url": "https://www.youtube.com/watch?v=DFp1uGTXo4Q",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "title": "Purdue OWL: Establishing Arguments, Claims, Warrants & Counterarguments",
        "description": (
            "Explains Toulmin argumentation (`claim`, `grounds`, `warrant`, `rebuttal`) and "
            "fair-minded refutation of opposing evidence."
        ),
        "external_url": "https://owl.purdue.edu/owl/general_writing/academic_writing/establishing_arguments/index.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "title": "Purdue OWL: APA 7th Edition In-Text Citations — Narrative vs. Parenthetical",
        "description": (
            "Covers `(Author, Year, p. X)` formatting, `et al.` rules for `3+` authors, and "
            "integrating synthesized citations."
        ),
        "external_url": "https://owl.purdue.edu/owl/research_and_citation/apa_style/apa_formatting_and_style_guide/in_text_citations_the_basics.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "title": "Purdue OWL: Transitional Devices & Discourse Cohesion Across Academic Paragraphs",
        "description": (
            "Categorized reference of contrastive, causal, concessive, and additive transitions "
            "with punctuation rules."
        ),
        "external_url": "https://owl.purdue.edu/owl/general_writing/mechanics/transitions_and_transitional_devices/index.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "title": "Purdue OWL Exercises: Academic Sentence Structure, Clause Combining & Punctuation",
        "description": (
            "Interactive exercises fixing comma splices, fragments, dangling modifiers, and "
            "faulty parallelism in academic prose."
        ),
        "external_url": "https://owl.purdue.edu/owl_exercises/sentence_structure/index.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "title": "Hüseyin Demirtaş: İngilizce Akademik `Thesis Statement` Nasıl Yazılır?",
        "description": (
            "İngilizce makale (`essay`) giriş paragraflarında güçlü tez cümlesi kurma adımlarını "
            "örneklerle anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=Oa1BBC-pK5E",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "title": "Adım Adım Akademik İngilizce `Essay` ve Paragraf Organizasyonu",
        "description": (
            "`Topic sentence`, destekleyici kanıtlar ve sonuç cümlesiyle tutarlı akademik paragraf "
            "kurgusunu gösteren Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=oCzjjcnjsWw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- ENG 400 Unit 1: eng400-business-correspondence (5 EN + 2 TR) ---
    {
        "topic_slug": "eng400-business-correspondence",
        "title": "British Council: English for Emails — Formal vs. Informal Register at Work",
        "description": (
            "Contrasts casual phrasing against concise, polite professional openings, requests, "
            "attachments, and sign-offs."
        ),
        "external_url": "https://www.youtube.com/watch?v=3-QoPcJHQws",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "title": "Harvard Business Review: 8 Email Etiquette Principles for Clear Workplace Writing",
        "description": (
            "Covers `BLUF` (*Bottom Line Up Front*) openings, specific subject lines, CC/BCC "
            "discipline, and clear calls to action."
        ),
        "external_url": "https://www.youtube.com/watch?v=1XctnF7C74s",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 11,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "title": "Purdue OWL: Effective Workplace Writing — Tone, Audience & Conciseness",
        "description": (
            "Professional technical writing guide on reader-centered structure, active clarity, "
            "and courteous tone."
        ),
        "external_url": "https://owl.purdue.edu/owl/subject_specific_writing/professional_technical_writing/effective_workplace_writing/index.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "title": "Purdue OWL: Professional Memos — Header Block, Executive Opening & Action Items",
        "description": (
            "Details standard `TO / FROM / DATE / SUBJECT` memo architecture and objective "
            "status/incident reporting."
        ),
        "external_url": "https://owl.purdue.edu/owl/subject_specific_writing/professional_technical_writing/memos/index.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "title": "Cambridge English: Interactive Workplace & Formal Writing Practice Activities",
        "description": (
            "Browser exercises practicing register shifts, formal requests, apology/complaint "
            "responses, and report summaries."
        ),
        "external_url": "https://www.cambridgeenglish.org/learning-english/activities-for-learners/?skill=writing",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "title": "İş İngilizcesi: Kurumsal E-Posta Yazışmalarında Temel Kalıplar ve Resmi Üslup",
        "description": (
            "Uluslararası iş ortamında resmi e-posta açılış, talep, ek dosya bildirme ve kapanış "
            "ifadelerini anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=Tm-ObSEaXA8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "title": "İşin İngilizcesi: Profesyonel Kurumsal Yazışma ve Raporlama Yapıları",
        "description": (
            "İş hayatında sık yapılan doğrudan çeviri hatalarını ve kibar dolaylı (`polite indirect`) "
            "İngilizce yapılarını inceleyen Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=gyoIcr6YGV4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 12,
    },
    # --- ENG 400 Unit 2: eng400-meetings-presentations (5 EN + 2 TR) ---
    {
        "topic_slug": "eng400-meetings-presentations",
        "title": "ABC Australia — Business of English: Proposal & Negotiation Language in Meetings",
        "description": (
            "Authentic workplace dialogues demonstrating conditional proposals, diplomatic "
            "disagreement, and consensus building."
        ),
        "external_url": "https://www.youtube.com/watch?v=05uFs8qVCcI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 11,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "title": "Business English Negotiations: Practical Stakeholder & Contract Dialogues",
        "description": (
            "Models trade-off phrasing (`Provided that you can..., we would be willing to...`), "
            "clarifying questions, and closing summaries."
        ),
        "external_url": "https://www.youtube.com/watch?v=lQJKmRD1gYg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "title": "Harvard Business Review Communication Hub: Executive Presentations & Meetings",
        "description": (
            "Curated articles on structuring technical briefings, handling Q&A pushback, and "
            "running focused meetings."
        ),
        "external_url": "https://hbr.org/topic/subject/communication",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "title": "BBC Learning English — English at Work: Office Meetings, Calls & Presentations",
        "description": (
            "60+ episodic workplace scenarios with transcripts covering chairing meetings, "
            "interrupting politely, and pitching ideas."
        ),
        "external_url": "https://www.bbc.co.uk/learningenglish/english/features/english-at-work",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "title": "Cambridge English: Interactive B2–C1 Workplace Speaking & Presentation Exercises",
        "description": (
            "Interactive exercises practicing signposting transitions, polite disagreement, and "
            "oral discourse fluency."
        ),
        "external_url": "https://www.cambridgeenglish.org/learning-english/activities-for-learners/?skill=speaking",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "title": "Deniz Akademi (Çilem Akar): Toplantı İngilizcesi — Gündem, Söz Alma ve Özetleme",
        "description": (
            "Uluslararası iş toplantılarında gündem açma, fikir sorma, kibarca araya girme ve "
            "aksiyon maddelerini bağlama kalıplarını anlatan Türkçe eğitim."
        ),
        "external_url": "https://www.youtube.com/watch?v=O7yhH45LtJs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "title": "İş İngilizcesi: Sunum Geçiş Kalıpları (`Signposting`) ve Grafik Yorumlama",
        "description": (
            "İngilizce iş sunumlarında bölüm geçişleri, tablo/grafik eğilimleri ve soru-cevap "
            "yönetimi ifadelerini kapsayan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=FCojNV1CSgI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- CRP 101 Unit 1: crp101-self-assessment-swot (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "crp101-self-assessment-swot",
        "question_text": (
            "In a personal `SWOT` analysis conducted by a 2nd-year Computer Engineering student, "
            "how are the four quadrants partitioned by **origin**?"
        ),
        "code_snippet": (
            "SWOT Matrix:\n"
            "  [ S: Strengths ]    [ W: Weaknesses ]\n"
            "  [ O: Opportunities ][ T: Threats    ]"
        ),
        "option_a": "`Strengths` and `Weaknesses` are internal/controllable personal factors; `Opportunities` and `Threats` are external market/environment factors",
        "option_b": "`Strengths` and `Opportunities` are internal; `Weaknesses` and `Threats` are external",
        "option_c": "All four quadrants describe external macroeconomic conditions only",
        "option_d": "`Opportunities` list completed past courses, while `Strengths` list future industry trends",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In `SWOT`, the top row (`Strengths`, `Weaknesses`) audits internal attributes you "
            "directly control (e.g., strong Java/SQL lab skills vs limited public speaking), while "
            "the bottom row (`Opportunities`, `Threats`) captures external trends (e.g., Erasmus+ "
            "mobility grants or shifting entry-level hiring requirements)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "question_text": (
            "Which career objective below satisfies all five criteria of a **SMART** goal "
            "(*Specific, Measurable, Achievable, Relevant, Time-bound*)?"
        ),
        "code_snippet": None,
        "option_a": "'Get much better at backend programming sometime before graduation.'",
        "option_b": (
            "'Build and deploy 1 tested FastAPI + PostgreSQL REST project on GitHub with >= 80% "
            "pytest coverage by May 15 to support summer backend internship applications.'"
        ),
        "option_c": "'Apply to every technology company in Europe next week.'",
        "option_d": "'Learn artificial intelligence and cybersecurity eventually.'",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Option B names a concrete deliverable (`1 FastAPI + PostgreSQL project`), measurable "
            "verification (`>= 80% pytest coverage`), clear career relevance (backend internships), "
            "and an exact deadline (`May 15`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "question_text": (
            "A student notes: (1) *'I have not yet practiced technical interviews in English'* and "
            "(2) *'Doğuş University's partner universities open 15 new Erasmus+ CS seats for Fall'*. "
            "In which `SWOT` quadrants do (1) and (2) belong?"
        ),
        "code_snippet": None,
        "option_a": "(1) `Threat`, (2) `Strength`",
        "option_b": "(1) `Weakness`, (2) `Strength`",
        "option_c": "(1) `Weakness` (internal skill gap), (2) `Opportunity` (external institutional opening)",
        "option_d": "(1) `Opportunity`, (2) `Threat`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Lack of English interview practice is an internal, addressable `Weakness`, while newly "
            "opened partner-university exchange seats are an external `Opportunity` the student can act on."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "question_text": (
            "Under Erasmus+ student study mobility rules, which tri-party document MUST be approved "
            "**before departure** by the student, home university, and host university to guarantee "
            "`ECTS` credit recognition upon return?"
        ),
        "code_snippet": None,
        "option_a": "The Europass Cover Letter",
        "option_b": "A unilateral verbal course plan",
        "option_c": "The **Online Learning Agreement (`OLA`)** mapping host-university courses/ECTS to home-curriculum equivalents",
        "option_d": "The Graduation Diploma Supplement (issued only after completing the degree)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Under the Erasmus Charter for Higher Education, the signed Learning Agreement (`OLA`) "
            "binds the sending and receiving institutions to recognize completed `ECTS` credits "
            "without requiring the student to retake equivalent courses."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "question_text": (
            "In a `TOWS` strategic career action matrix, a student pairs an internal `Weakness` "
            "(*limited cloud deployment experience*) with an external `Opportunity` (*free student "
            "cloud credits + university capstone project*) to upskill. Which `TOWS` strategy type is this?"
        ),
        "code_snippet": (
            "TOWS Strategies:\n"
            "  SO (Maxi-Maxi) | WO (Mini-Maxi)\n"
            "  ST (Maxi-Mini) | WT (Mini-Mini)"
        ),
        "option_a": "**`WO` (Mini-Maxi developmental strategy)**: leveraging an external `Opportunity` to overcome an internal `Weakness`",
        "option_b": "`SO` (Maxi-Maxi): using existing `Strengths` to capture an `Opportunity`",
        "option_c": "`ST` (Maxi-Mini): using internal `Strengths` to buffer an external `Threat`",
        "option_d": "`WT` (Mini-Mini): defensive risk minimization",
        "correct_option": AnswerOption.A,
        "explanation": (
            "A `WO` (*Mini-Maxi*) strategy deliberately uses external resources/opportunities "
            "(student cloud credits and project coursework) to close an identified internal skill gap."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "crp101-self-assessment-swot",
        "question_text": (
            "In John Holland's `RIASEC` career-interest taxonomy (`Realistic, Investigative, "
            "Artistic, Social, Enterprising, Conventional`), which two-letter code combination most "
            "characteristically aligns with research-oriented software/algorithm engineering vs "
            "technical product/startup leadership?"
        ),
        "code_snippet": "RIASEC: R | I | A | S | E | C",
        "option_a": "`S-A` for algorithm research; `C-R` for startup leadership",
        "option_b": "`E-S` for algorithm research; `I-R` for startup leadership",
        "option_c": "`C-C` for both roles",
        "option_d": (
            "`I-R` / `I-C` (*Investigative* analytical problem-solving + *Realistic/Conventional* "
            "systems rigor) for core engineering vs `E-I` (*Enterprising* initiative/persuasion + *Investigative*) for technical product/startup leadership"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "In `O*NET` / Holland `RIASEC` occupational profiles, software and systems R&D score "
            "highest on *Investigative (`I`)*, whereas product management and tech entrepreneurship "
            "pair *Enterprising (`E`)* leadership with *Investigative (`I`)* domain understanding."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- CRP 101 Unit 2: crp101-cv-communication-sectors (6 questions: A:1, B:2, C:1, D:2 -> total CRP 101 = A:3, B:3, C:3, D:3) ---
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "question_text": (
            "What do the four letters of the **`STAR`** framework stand for when answering "
            "behavioral interview prompts such as *'Tell me about a time you resolved a team conflict'*?"
        ),
        "code_snippet": None,
        "option_a": "`Skills, Theory, Attitude, References`",
        "option_b": "`Situation, Task, Action, Result`",
        "option_c": "`Summary, Timeline, Architecture, Review`",
        "option_d": "`Strengths, Targets, Achievements, Rewards`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`STAR` structures evidence-based competency stories chronologically: brief context "
            "(`Situation` + `Task`), specific steps *you* took (`Action`), and quantified outcome (`Result`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "question_text": (
            "In what chronological order should education and internship/work entries appear inside "
            "each section of a standard engineering CV?"
        ),
        "code_snippet": None,
        "option_a": "**Reverse-chronological order** (most recent experience/degree first, moving backward)",
        "option_b": "Oldest high-school activities first, ending with current university degree",
        "option_c": "Alphabetical order by company or institution name",
        "option_d": "Grouped randomly without dates",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Recruiters spend seconds scanning top-down for a candidate's most recent, highest-level "
            "engineering work and current degree, making reverse-chronological ordering the global standard."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "question_text": (
            "Which CV layout practice frequently causes **Applicant Tracking Systems (`ATS`)** to "
            "scramble or drop technical skill keywords during automated parsing?"
        ),
        "code_snippet": None,
        "option_a": "Using standard section headings (`Education`, `Experience`, `Projects`, `Skills`) in a selectable text PDF",
        "option_b": "Listing programming languages explicitly (`Java, C++, Python, PostgreSQL`)",
        "option_c": (
            "Encoding skills as graphical progress bars/icons (`4/5 stars`) or placing key text "
            "inside multi-column floating text boxes and image-only scans"
        ),
        "option_d": "Starting bullet points with past-tense action verbs (`Implemented`, `Reduced`, `Automated`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`ATS` text extractors cannot interpret unlabeled skill-meter graphics (`80% bar`) and "
            "often merge multi-column floating boxes out of reading order; clean single-column "
            "selectable text parses reliably."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "question_text": (
            "Compare the four internship CV bullets below. Which bullet best applies the "
            "engineering impact formula (*Action Verb + Technical Method + Quantified Result*)?"
        ),
        "code_snippet": None,
        "option_a": "'Responsible for backend database queries during summer internship.'",
        "option_b": "'Worked hard with the team on many FastAPI endpoints and learned a lot about SQL.'",
        "option_c": "'Database optimization and API development using Python.'",
        "option_d": (
            "'Optimized 6 slow PostgreSQL reporting endpoints by adding composite B-tree indexes "
            "and `selectinload` batching, cutting p95 API latency from `620 ms` to `85 ms`.'"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Option D replaces vague duty statements ('Responsible for...') with a concrete action "
            "verb (`Optimized`), exact engineering mechanism (`composite B-tree indexes`, `selectinload`), "
            "and verifiable metric (`620 ms -> 85 ms`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "question_text": (
            "What is the primary purpose of a **cover letter** accompanying an engineering CV, as "
            "opposed to repeating the CV verbatim in paragraph form?"
        ),
        "code_snippet": None,
        "option_a": "Listing every university course code and grade already shown on the transcript",
        "option_b": (
            "Connecting 1–2 high-impact projects/experiences directly to the target company's "
            "specific domain/role challenges and explaining why you are motivated to join *that* team"
        ),
        "option_c": "Stating salary demands and vacation preferences in the opening paragraph",
        "option_d": "Sending an identical `Dear Sir/Madam` generic template to 100 companies unchanged",
        "correct_option": AnswerOption.B,
        "explanation": (
            "While the CV inventories past accomplishments, an effective cover letter bridges your "
            "strongest relevant evidence to the specific organization's product, tech stack, and mission."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "crp101-cv-communication-sectors",
        "question_text": (
            "In a `STAR` behavioral answer about a group capstone project, what is the most common "
            "mistake candidates make in the **`Action`** section?"
        ),
        "code_snippet": None,
        "option_a": "Spending `60%` of the answer describing specific technical decisions they personally owned",
        "option_b": "Mentioning what they learned and how they verified the fix",
        "option_c": "Keeping the `Situation` and `Task` setup concise (`~20%` of total time)",
        "option_d": (
            "Using only `'we'` throughout (`'We redesigned the API...'`) so the interviewer cannot "
            "tell what the candidate **personally** diagnosed, built, or decided versus teammates"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Acknowledging teammates is great context, but interviewers score the candidate's own "
            "competencies — `Action` must clearly articulate `'My specific responsibility was X, so I implemented Y...'`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- DOU 101 Unit 1: dou101-university-orientation (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "dou101-university-orientation",
        "question_text": (
            "Under the Bologna Process **European Credit Transfer and Accumulation System (`ECTS`)**, "
            "what does a course's `ECTS` value (`e.g., 6 ECTS`, out of `30 ECTS` per semester / "
            "`240 ECTS` for a 4-year bachelor's degree) measure?"
        ),
        "code_snippet": "1 Semester = 30 ECTS,   1 Academic Year = 60 ECTS",
        "option_a": (
            "**Total student workload** (`~25–30 hours` per `1 ECTS`), including lectures, labs, "
            "assignments, independent study, projects, and exam preparation"
        ),
        "option_b": "Weekly classroom lecture contact hours only (ignoring labs and self-study)",
        "option_c": "The minimum passing exam score divided by `10`",
        "option_d": "Tuition fee weight unrelated to study hours",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Unlike local contact-hour credits (`T+A+L`), `ECTS` quantifies total student time "
            "investment needed to achieve learning outcomes (`1,500–1,800` hours per `60-ECTS` year)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "question_text": (
            "Which practice constitutes **mosaic plagiarism (`patchwriting`)** in a university "
            "research assignment?"
        ),
        "code_snippet": None,
        "option_a": "Placing an exact sentence in quotation marks with an immediate `(Author, Year, p. 14)` citation",
        "option_b": (
            "Copying a source paragraph's sentence structure and swapping a few words with "
            "thesaurus synonyms without quotation marks or proper attribution"
        ),
        "option_c": "Stating widely undisputed common facts (e.g., `HTTP uses TCP port 80 by default`)",
        "option_d": "Restating a finding completely in your own syntax and citing `(Author, Year)`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Replacing isolated words with synonyms while retaining the original author's syntax "
            "and clause skeleton (*patchwriting*) is plagiarism even when unintended; genuine "
            "paraphrase restructures both wording and syntax *and* cites the source."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "question_text": (
            "A student completes three courses in a semester: Course A (`6 ECTS`, grade `4.0`), "
            "Course B (`5 ECTS`, grade `3.0`), and Course C (`4 ECTS`, grade `2.0`). What is the "
            "`ECTS`-weighted semester **GPA**?"
        ),
        "code_snippet": (
            "Weighted points = (6 * 4.0) + (5 * 3.0) + (4 * 2.0)\n"
            "Total ECTS      = 6 + 5 + 4 = 15"
        ),
        "option_a": "`3.00` (unweighted arithmetic mean)",
        "option_b": "`2.90`",
        "option_c": "`3.13` (`47.0 / 15 ≈ 3.133`)",
        "option_d": "`3.40`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Total quality points = `24.0 + 15.0 + 8.0 = 47.0`; dividing by `15 ECTS` gives "
            "`47 / 15 = 3.133...` (`3.13`), higher than `3.00` because the `4.0` was earned in the "
            "highest-credit (`6 ECTS`) course."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "question_text": (
            "When searching academic databases (`IEEE Xplore`, `Scopus`, `Web of Science`), which "
            "Boolean query retrieves papers about **recommender systems** in **higher education** "
            "while **excluding** e-commerce retail papers?"
        ),
        "code_snippet": None,
        "option_a": "`recommender OR education OR ecommerce`",
        "option_b": "`\"recommender system\" NOT \"higher education\" AND ecommerce`",
        "option_c": "`(\"recommender system\" OR \"recommendation system\") AND \"higher education\" NOT ecommerce`",
        "option_d": "`recommender AND system OR NOT ecommerce`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Parentheses group synonyms with `OR` (widening recall), `AND` intersects required "
            "concepts (`\"higher education\"`), quotation marks enforce exact phrases, and `NOT` "
            "filters out unwanted domains."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "question_text": (
            "In research ethics guidelines (YÖK / COPE), what is the exact distinction between "
            "**fabrication (`uydurma`)** and **falsification (`çarpıtma`)**?"
        ),
        "code_snippet": None,
        "option_a": (
            "**Fabrication** invents non-existent data/experiments out of thin air, whereas "
            "**falsification** manipulates equipment, processes, or real observations (such as "
            "selectively deleting inconvenient data points) to distort results"
        ),
        "option_b": "Fabrication copies another author's text; falsification submits one paper to two journals",
        "option_c": "Both terms mean omitting a co-author from acknowledgments",
        "option_d": "Falsification is allowed whenever outliers exceed `2` standard deviations without disclosure",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The three core `FFP` misconduct categories are distinct: *Fabrication* makes up data "
            "that were never collected, *Falsification* alters/omits real experimental records "
            "misleadingly, and *Plagiarism* appropriates others' ideas/words without credit."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "dou101-university-orientation",
        "question_text": (
            "A student submits the exact same term paper they wrote last year for Course X as an "
            "original assignment in Course Y without disclosure or instructor permission. How do "
            "university academic integrity codes classify this?"
        ),
        "code_snippet": None,
        "option_a": "Acceptable reuse because a person cannot plagiarize their own work",
        "option_b": "Open-access archiving",
        "option_c": "Data slicing (`dilimleme`) permitted for undergraduate coursework",
        "option_d": (
            "**Self-plagiarism / unauthorized multiple submission**: presenting previously "
            "credited work as new scholarship without disclosure and prior approval violates academic integrity"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Each credited course assignment certifies new academic work for that course; recycling "
            "prior submissions without explicit instructor permission and self-citation is classified "
            "as self-plagiarism / duplicate submission."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- DOU 101 Unit 2: dou101-critical-thinking (6 questions: A:1, B:2, C:1, D:2 -> total DOU 101 = A:3, B:3, C:3, D:3) ---
    {
        "topic_slug": "dou101-critical-thinking",
        "question_text": (
            "Speaker A says: *'We should add bicycle lanes near campus to improve student safety.'* "
            "Speaker B replies: *'Speaker A wants to ban all cars and force professors to walk in "
            "winter storms!'* Which informal fallacy did Speaker B commit?"
        ),
        "code_snippet": None,
        "option_a": "`Appeal to authority` (`ad verecundiam`)",
        "option_b": "**`Straw man` fallacy** (distorting an opponent's moderate proposal into an extreme caricature to attack it easily)",
        "option_c": "`Circular reasoning` (`petitio principii`)",
        "option_d": "`Gambler's fallacy`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Replacing Speaker A's actual claim ('add bicycle lanes') with an exaggerated, "
            "fabricated position ('ban all cars') is the classic *straw man* fallacy."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "question_text": (
            "What makes a deductive argument both **valid** AND **sound**?"
        ),
        "code_snippet": (
            "Premise 1: All mammals have wings.   (False)\n"
            "Premise 2: All whales are mammals.   (True)\n"
            "Conclusion: Therefore, all whales have wings."
        ),
        "option_a": (
            "An argument is **valid** when its conclusion must follow *if* its premises were true "
            "(like the whale syllogism above), and **sound** only when it is valid **AND** all its premises are actually true"
        ),
        "option_b": "The whale argument above is invalid because its conclusion is false",
        "option_c": "Soundness depends only on emotional persuasiveness, not truth of premises",
        "option_d": "Every valid argument has true premises",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Validity is purely structural (`All M are W; All H are M |- All H are W` is *valid*!), "
            "whereas **soundness** requires `valid structure + all actually true premises`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "question_text": (
            "Examine the conditional argument below. Which **formal fallacy** does it commit?"
        ),
        "code_snippet": (
            "Premise 1: If the database server crashes (P), the API returns HTTP 502 (Q).\n"
            "Premise 2: The API returned HTTP 502 (Q).\n"
            "Conclusion: Therefore, the database server crashed (P)."
        ),
        "option_a": "`Modus Ponens` (valid)",
        "option_b": "`Modus Tollens` (valid)",
        "option_c": "**Affirming the Consequent** (`P -> Q, Q |- P` — invalid because another cause like a reverse-proxy timeout could produce `Q`)",
        "option_d": "Denying the Antecedent (`P -> Q, ~P |- ~Q`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "From `P -> Q` and `Q`, concluding `P` ignores alternative sufficient causes for `Q` "
            "(e.g., Nginx misconfiguration); only `P -> Q, P |- Q` (*Modus Ponens*) and "
            "`P -> Q, ~Q |- ~P` (*Modus Tollens*) are deductively valid."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "question_text": (
            "Studying ONLY companies that became billion-dollar unicorns after their founders "
            "dropped out of university — while ignoring thousands of dropouts whose startups failed "
            "— illustrates which cognitive/statistical bias?"
        ),
        "code_snippet": None,
        "option_a": "Sunk-cost fallacy",
        "option_b": "Anchoring effect",
        "option_c": "Bandwagon effect",
        "option_d": "**Survivorship bias** (conditioning only on visible winners `S = 1` and ignoring the silent denominator of failures)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Like Abraham Wald's WWII aircraft armor analysis, survivorship bias draws false causal "
            "conclusions by inspecting `P(trait | success)` instead of `P(success | trait)` across "
            "all attempts."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "question_text": (
            "City data show a strong positive correlation (`r = +0.84`) between monthly ice-cream "
            "sales and swimming-pool rescues. Concluding that *'eating ice cream causes drowning'* "
            "commits which causal error?"
        ),
        "code_snippet": "Summer temperature (Z) ---> Ice-cream sales (X)\nSummer temperature (Z) ---> Pool attendance & rescues (Y)",
        "option_a": "Ecological fallacy of composition",
        "option_b": (
            "**Confounding / common-cause (`lurking variable`) error**: ignoring third variable `Z` "
            "(hot summer weather) that independently drives both `X` and `Y`"
        ),
        "option_c": "Reverse causation (`Y` causes `X`)",
        "option_d": "Deductive contradiction",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Observational correlation `Corr(X, Y) > 0` does not establish `X -> Y`; here ambient "
            "summer temperature `Z` is a classic confounding fork (`X <- Z -> Y`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "dou101-critical-thinking",
        "question_text": (
            "In scholarly debate, what does the **Principle of Charity (`Steelmanning`)** require "
            "before critiquing an author's argument?"
        ),
        "code_snippet": None,
        "option_a": "Agreeing with every conclusion the author reaches to avoid conflict",
        "option_b": "Focusing exclusively on minor typographical mistakes in the author's paper",
        "option_c": "Dismissing the argument if the author had a prior disagreement (`ad hominem`)",
        "option_d": (
            "Reconstructing the opponent's argument in its **strongest, most rational, evidence-"
            "consistent form** before evaluating whether its premises or inferences still fail"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "The direct opposite of *straw-manning*, the Principle of Charity (*steelmanning*) "
            "ensures your critique addresses the genuine intellectual core of a position rather "
            "than an easily fixed phrasing slip."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- ENG 201 Unit 1: eng201-academic-reading (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "eng201-academic-reading",
        "question_text": (
            "You have 90 seconds to check whether a 20-page IEEE journal article reports the exact "
            "`NDCG@5` score on the `MovieLens-1M` dataset. Should you **skim** or **scan**, and how?"
        ),
        "code_snippet": None,
        "option_a": (
            "**Scan**: move rapidly to the Results/Experiments tables and search visually for the "
            "specific tokens `MovieLens-1M` and `NDCG@5`"
        ),
        "option_b": "**Skim**: read every word from the introduction through the bibliography sequentially",
        "option_c": "Translate every paragraph into Turkish before checking the tables",
        "option_d": "Read only the author biographies on page 1",
        "correct_option": AnswerOption.A,
        "explanation": (
            "*Skimming* surveys headings, abstract, and topic sentences for overall gist, whereas "
            "*scanning* targets a known specific term, metric, or date rapidly."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "question_text": (
            "Read the two sentences below. Which option accurately distinguishes **empirical fact** "
            "from **evaluative claim**?"
        ),
        "code_snippet": (
            "S1: Between 2020 and 2025, campus solar panels generated 1.4 GWh of electricity.\n"
            "S2: Investing university funds in solar panels is the wisest priority for every campus."
        ),
        "option_a": "Both `S1` and `S2` are objective empirical facts",
        "option_b": "`S1` is a verifiable empirical statement; `S2` is a normative/evaluative claim (`'wisest priority'`) requiring reasoned justification",
        "option_c": "`S1` is an opinion and `S2` is an empirical measurement",
        "option_d": "Neither sentence can be supported with evidence in an academic essay",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`S1` reports a falsifiable physical measurement (`1.4 GWh`), while `S2` makes a value "
            "judgment (`wisest priority`) that an academic writer must defend with comparative criteria."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "question_text": (
            "In the academic excerpt below, what does the word **`mitigate`** mean from context?"
        ),
        "code_snippet": (
            '"Although rate-limiting cannot eliminate distributed denial-of-service traffic entirely, '
            'edge caching and token buckets substantially mitigate server CPU exhaustion."'
        ),
        "option_a": "Accelerate and worsen",
        "option_b": "Measure with high precision",
        "option_c": "Lessen the severity or harmful impact of",
        "option_d": "Guarantee permanent 100% removal of",
        "correct_option": AnswerOption.C,
        "explanation": (
            "The concessive contrast `'Although ... cannot eliminate ... entirely'` signals that "
            "`mitigate` means reducing or moderating harmful severity rather than total elimination."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "question_text": (
            "When evaluating sources using the academic **`CRAAP`** rubric (*Currency, Relevance, "
            "Authority, Accuracy, Purpose*), which source is strongest for citing algorithm latency "
            "benchmarks in a university research report?"
        ),
        "code_snippet": None,
        "option_a": "An anonymous, undated blog post containing affiliate links to a paid cloud vendor",
        "option_b": "A 1998 introductory magazine column on dial-up modems",
        "option_c": (
            "A recent peer-reviewed conference/journal paper with reproducible methodology, open "
            "benchmark code, institutional author affiliations, and independent citations"
        ),
        "option_d": "A social-media thread with high like counts but no experimental dataset",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Peer review, verifiable institutional authority, recent publication (`Currency`), "
            "reproducible data (`Accuracy`), and scholarly `Purpose` satisfy all five `CRAAP` dimensions."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "question_text": (
            "What rhetorical function does the modal **hedging** (`may suggest`, `tends to`, "
            "`under the tested cohort conditions`) serve in the research conclusion below?"
        ),
        "code_snippet": (
            '"Under the tested 48-learner cohort conditions, hybrid filtering tends to improve '
            'warm-start ranking quality over single-paradigm baselines."'
        ),
        "option_a": (
            "Calibrating epistemic precision: scoping the claim honestly to what the evidence "
            "supports without overgeneralizing beyond tested conditions"
        ),
        "option_b": "Showing that the authors did not run any statistical tests",
        "option_c": "Appealing emotionally (`pathos`) to persuade skeptical readers",
        "option_d": "Contradicting the experimental table",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In academic English, epistemic hedging is a hallmark of scientific rigor — it aligns "
            "claim strength precisely with sample scope and uncertainty rather than making sweeping absolutes."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eng201-academic-reading",
        "question_text": (
            "Identify the **unstated assumption (warrant)** required for the argument below to hold:"
        ),
        "code_snippet": (
            '"Course X replaced its single 3-hour final exam with four biweekly lab quizzes; '
            'therefore, students in Course X will retain core concepts longer after the semester."'
        ),
        "option_a": "Final exams are graded faster than biweekly quizzes",
        "option_b": "Course X is an elective rather than a compulsory course",
        "option_c": "Students dislike studying in libraries",
        "option_d": (
            "Spaced retrieval across multiple low-stakes assessments produces stronger long-term "
            "memory retention than massed cramming for a single high-stakes exam"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "The premise states a schedule change (spaced quizzes) and the conclusion claims "
            "improved retention; the bridging warrant linking premise to conclusion is the "
            "spaced-retrieval learning principle."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- ENG 201 Unit 2: eng201-essay-argumentation (6 questions: A:1, B:2, C:1, D:2 -> total ENG 201 = A:3, B:3, C:3, D:3) ---
    {
        "topic_slug": "eng201-essay-argumentation",
        "question_text": (
            "Which sentence is an effective, **debatable academic thesis statement** rather than a "
            "topic announcement or indisputable fact?"
        ),
        "code_snippet": None,
        "option_a": "'In this essay, I will discuss open-source software in universities.'",
        "option_b": (
            "'Mandating open-source toolchains in core engineering labs strengthens reproducibility "
            "and equity across student hardware budgets without sacrificing industry readiness.'"
        ),
        "option_c": "'Linux was first released by Linus Torvalds in 1991.'",
        "option_d": "'Open-source software has both advantages and disadvantages.'",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Option A is a meta-announcement, Option C is a bare historical fact, and Option D is "
            "vague fence-sitting; Option B stakes a specific, arguable claim with clear reasoning."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "question_text": (
            "Choose the transition and punctuation that grammatically join two **independent "
            "clauses** expressing concession/contrast:"
        ),
        "code_snippet": "Automated linters catch syntax defects instantly___ they cannot verify domain requirements.",
        "option_a": "`; however,`",
        "option_b": "`, however,` (comma splice)",
        "option_c": "`; therefore,`",
        "option_d": "`, furthermore,`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Conjunctive adverbs (`however`, `nevertheless`, `consequently`) joining two independent "
            "clauses require a semicolon before and a comma after (`; however,`); `, however,` "
            "creates a grammatical comma splice."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "question_text": (
            "Under **APA 7th edition** in-text citation rules, how should a paraphrase of a 2024 "
            "study written by **four authors** (`Yılmaz, Kaya, Demir, & Çelik`) be cited on its "
            "**very first** mention?"
        ),
        "code_snippet": None,
        "option_a": "`(Yılmaz, Kaya, Demir, & Çelik, 2024)` on first mention, `et al.` only later",
        "option_b": "`[1]` only, with no author surname allowed",
        "option_c": "`(Yılmaz et al., 2024)` from the very first citation onward (APA 7 rule for `3+` authors)",
        "option_d": "`(Yılmaz, 2024)`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "APA 7th edition simplified the old APA 6 rule: works with **three or more authors** "
            "use `(FirstAuthor et al., Year)` immediately from the first citation (unless disambiguating)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "question_text": (
            "Source text (Chen, 2023): *'Prerequisite gating prevents novice learners from "
            "attempting advanced modules before mastering foundational concepts, reducing dropout "
            "rates by 18%.'* Which student sentence is a **legitimate academic paraphrase**?"
        ),
        "code_snippet": None,
        "option_a": "Prerequisite gating stops beginner students from trying advanced units prior to mastering basic ideas, cutting dropout levels by 18%.",
        "option_b": "Prerequisite gating prevents novice learners from attempting advanced modules without any citation.",
        "option_c": "According to Chen (2023), prerequisite gating completely eliminates all student dropouts in every university course.",
        "option_d": (
            "Requiring demonstrated mastery of core topics before unlocking higher-tier units lowered "
            "learner attrition by nearly one-fifth in novice cohorts (Chen, 2023)."
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Option A is uncited word-for-word clause patchwriting and Option C distorts the "
            "empirical finding; Option D restructures syntax and vocabulary accurately while citing `(Chen, 2023)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "question_text": (
            "Which revision fixes the **dangling modifier** in: *'Having analyzed 500 server logs, "
            "the memory leak was traced to an unclosed socket.'*?"
        ),
        "code_snippet": 'Faulty: "Having analyzed 500 server logs, the memory leak was traced to an unclosed socket."',
        "option_a": "'Having analyzed 500 server logs, an unclosed socket caused the memory leak.'",
        "option_b": (
            "'Having analyzed 500 server logs, **the engineering team** traced the memory leak to "
            "an unclosed socket.'"
        ),
        "option_c": "'Analyzing 500 server logs, the memory leak disappeared.'",
        "option_d": "The original sentence has no modifier error because passive voice is used",
        "correct_option": AnswerOption.B,
        "explanation": (
            "An introductory participial phrase (`Having analyzed 500 server logs`) grammatically "
            "attaches to the subject of the main clause — `the memory leak` did not analyze logs! "
            "Making `the engineering team` the grammatical subject resolves the dangling modifier."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eng201-essay-argumentation",
        "question_text": (
            "Why does an effective academic argumentative essay explicitly include a **counterargument "
            "and refutation/concession paragraph** instead of presenting only one-sided points?"
        ),
        "code_snippet": None,
        "option_a": "To contradict its own thesis statement in the conclusion",
        "option_b": "To reach minimum word-count requirements without adding new sources",
        "option_c": "Because APA style forbids taking a clear stance",
        "option_d": (
            "Anticipating the strongest scholarly objection (`concession`) and demonstrating why "
            "your thesis still holds or under what boundary conditions (`rebuttal`) strengthens `ethos` and analytical rigor"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Ignoring obvious counter-evidence weakens credibility (`ethos`); engaging strong "
            "objections fairly and refuting or bounding them makes an academic argument resilient."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- ENG 400 Unit 1: eng400-business-correspondence (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "eng400-business-correspondence",
        "question_text": (
            "Which email **Subject line** follows executive `BLUF` (*Bottom Line Up Front*) "
            "best practices when requesting approval for a staging deployment?"
        ),
        "code_snippet": None,
        "option_a": "`[Action Required by Fri 16:00] Sign-off for v2.4 Staging Deployment`",
        "option_b": "`Quick question!!!`",
        "option_c": "`Hello from the backend team`",
        "option_d": "`Update`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "An effective workplace subject line states the action category, exact topic (`v2.4 "
            "Staging Deployment`), and deadline (`Fri 16:00`) so recipients can triage immediately."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "question_text": (
            "In formal British/International Business English correspondence, which salutation–"
            "complimentary close pair is standard when writing to **`Dear Ms. Lindqvist,`** (named "
            "recipient) versus **`Dear Sir or Madam,`** (unknown recipient)?"
        ),
        "code_snippet": None,
        "option_a": "`Dear Ms. Lindqvist -> Yours faithfully`; `Dear Sir or Madam -> Yours sincerely`",
        "option_b": "`Dear Ms. Lindqvist -> Yours sincerely`; `Dear Sir or Madam -> Yours faithfully`",
        "option_c": "`Cheers` for both recipients in formal audit letters",
        "option_d": "`Dear Ms. Lindqvist -> Best wishes Mate`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "In formal correspondence conventions, a named salutation (`Dear Ms. Lindqvist`) pairs "
            "with `Yours sincerely` (or `Kind regards` in modern email), while an unnamed `Dear "
            "Sir or Madam` pairs with `Yours faithfully`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "question_text": (
            "Rewrite the blunt demand *'Send me the updated API specification today'* into "
            "concise, courteous **Business English**:"
        ),
        "code_snippet": None,
        "option_a": "'You must immediately transmit the API file or else.'",
        "option_b": "'I humbly beg your majesty to maybe send the file if you ever feel like it.'",
        "option_c": "'Could you please share the updated API specification by 17:00 today so we can finalize integration tests?'",
        "option_d": "'Why haven't you sent the API spec yet??'",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Option C balances polite modal hedging (`Could you please share...`), a clear concrete "
            "time (`by 17:00 today`), and collaborative context (`so we can finalize integration tests`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "question_text": (
            "Choose the correct **Past Perfect** + **Past Simple** sequence for an incident post-mortem "
            "report: *'By the time the on-call engineer ___ the alert at 03:12, the replica ___ "
            "already ___ traffic automatically.'*"
        ),
        "code_snippet": "Timeline: 03:09 automatic failover completed  --->  03:12 engineer opened alert",
        "option_a": "`opened` / `has ... taken over`",
        "option_b": "`had opened` / `took over`",
        "option_c": "`opened` (later past event) / `had ... taken over` (earlier completed past event)",
        "option_d": "`opens` / `will take over`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "When relating two past events where one completed *before* the other (`03:09` before "
            "`03:12`), Past Perfect (`had already taken over`) marks the earlier event and Past "
            "Simple (`opened`) marks the reference point."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "question_text": (
            "When emailing an external announcement to `80` independent client contacts who do not "
            "know one another, why MUST their addresses be placed in **`BCC`** rather than `CC`?"
        ),
        "code_snippet": "To: announcements@company.example\nBCC: [80 external client addresses]",
        "option_a": (
            "Placing external clients in `CC` exposes all `80` personal/corporate email addresses "
            "to every recipient (a `KVKK`/`GDPR` data-privacy breach) and risks `Reply-All` storms; `BCC` conceals peer addresses"
        ),
        "option_b": "`CC` blocks file attachments larger than `1 MB`",
        "option_c": "`BCC` encrypts the message body end-to-end with PGP",
        "option_d": "`CC` delivers emails faster than `BCC`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`CC` (*Carbon Copy*) makes the full recipient list visible to everyone, leaking "
            "external contact PII under `GDPR`/`KVKK` and enabling accidental `Reply-All` floods."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eng400-business-correspondence",
        "question_text": (
            "In concise executive writing, replacing heavy **nominalizations** (*'We conducted an "
            "investigation into the latency issue and made a recommendation for index creation'*) "
            "improves clarity how?"
        ),
        "code_snippet": 'Wordy: "conducted an investigation into ... and made a recommendation for ..."',
        "option_a": "By adding more passive prepositional phrases (`it was investigated by...`)",
        "option_b": "By removing all verbs and writing only noun headers",
        "option_c": "By replacing technical terms with informal slang",
        "option_d": (
            "By restoring strong **action verbs** (*'We investigated the latency issue and "
            "recommended adding an index'*), cutting word bloat while clarifying agency"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Smothered verbs (`conduct an investigation`, `make a recommendation`, `perform an "
            "assessment`) inflate word count and obscure action; strong verbs (`investigated`, "
            "`recommended`, `assessed`) produce crisp executive prose."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- ENG 400 Unit 2: eng400-meetings-presentations (6 questions: A:1, B:2, C:1, D:2 -> total ENG 400 = A:3, B:3, C:3, D:3) ---
    {
        "topic_slug": "eng400-meetings-presentations",
        "question_text": (
            "In a formal project meeting agenda, what does the closing item **`AOB`** stand for, "
            "and what belongs in **meeting minutes**?"
        ),
        "code_snippet": (
            "Agenda:\n"
            "  1. Sprint velocity review\n"
            "  2. Q3 security audit scope\n"
            "  3. AOB"
        ),
        "option_a": "`Annual Operating Budget`; verbatim word-for-word transcript of every joke",
        "option_b": (
            "`Any Other Business`; concise record of key decisions plus **action items with named "
            "owners and deadlines**"
        ),
        "option_c": "`Approved Only By`; personal opinions of the note-taker",
        "option_d": "`All Offline Backups`; attendance sheet only with no decisions",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`AOB` (*Any Other Business*) reserves brief time at the end of an agenda for "
            "unscheduled items, and actionable minutes record decisions + `[Owner + Deliverable + Due Date]`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "question_text": (
            "When describing a quarterly KPI chart in an English presentation, which verb–preposition "
            "pair accurately describes an metric rising from `12%` to `19%` (**by `7` percentage points**)?"
        ),
        "code_snippet": "Q1 Conversion: 12%   --->   Q2 Conversion: 19%",
        "option_a": (
            "'Conversion **increased from** `12%` **to** `19%` (an **increase of** `7` percentage "
            "points / **increased by** `7` percentage points).'"
        ),
        "option_b": "'Conversion increased **by** `19%` **to** `7%`.'",
        "option_c": "'Conversion plummeted to a peak of `19%`.'",
        "option_d": "'Conversion remained flat between `12%` and `19%`.'",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In data-presentation English, `increase from X to Y` names start and end levels, while "
            "`increase by (Y - X)` or `an increase of (Y - X)` states the delta."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "question_text": (
            "During a technical roadmap meeting, a colleague goes off on a 10-minute tangent "
            "unrelated to the agenda. Which chairing phrase redirects the discussion **firmly yet politely**?"
        ),
        "code_snippet": None,
        "option_a": "'Stop talking immediately; that is irrelevant.'",
        "option_b": "Say nothing and let the meeting run 40 minutes overtime",
        "option_c": (
            "'That's an important point on logging — let's park that for a separate follow-up after "
            "this call so we can finalize Item 2 in our remaining 10 minutes.'"
        ),
        "option_d": "'You clearly didn't read the agenda.'",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Acknowledging value (`That's an important point...`), parking the off-scope topic "
            "for follow-up, and referencing shared time constraints keeps meetings on track "
            "while preserving psychological safety."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "question_text": (
            "Which **conditional negotiation sentence** accurately offers a price concession "
            "**only on the condition** that the client signs a 24-month commitment?"
        ),
        "code_snippet": None,
        "option_a": "'Unless you sign a 24-month contract, we will grant a 15% discount.'",
        "option_b": "'Regardless of contract length, we had granted a 15% discount.'",
        "option_c": "'Despite signing a 24-month contract, we would offer a 15% discount.'",
        "option_d": "'Provided that you commit to a 24-month term, we can offer a 15% volume discount.'",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`Provided that` / `On condition that` / `As long as` express a strict bargaining "
            "precondition (`if and only if`); note Option A (`Unless` = `If ... not`) states the "
            "exact opposite of what the negotiator intends!"
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "question_text": (
            "In a presentation, what rhetorical purpose do **signposting expressions** (*'Having "
            "examined our Q2 latency bottleneck, let's turn now to the caching architecture'*) serve?"
        ),
        "code_snippet": None,
        "option_a": "Filling silence when the speaker forgets the next slide",
        "option_b": (
            "Guiding listeners' cognitive map in real time — explicitly closing the completed "
            "section and previewing the logical link to the next section"
        ),
        "option_c": "Replacing visual charts with dense paragraphs of slide text",
        "option_d": "Apologizing for technical details",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Unlike readers (who can scan headings visually), live listeners rely on verbal "
            "*signposting* transitions to track structural boundaries and causal progression."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eng400-meetings-presentations",
        "question_text": (
            "During executive Q&A after a presentation, a stakeholder asks for an exact regional "
            "cost figure that you do not have verified in your deck. Which response demonstrates "
            "the highest professional credibility?"
        ),
        "code_snippet": None,
        "option_a": "Guess an approximate number confidently and hope nobody checks",
        "option_b": "Change the subject without answering the question",
        "option_c": "'That is not my department's problem.'",
        "option_d": (
            "'I want to give you the exact audited EMEA figure rather than an estimate — I will "
            "confirm it with Finance right after this session and email everyone by 15:00 today.'"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Never fabricate numbers under Q&A pressure: stating transparently that you will verify "
            "the exact figure and committing to a concrete follow-up time builds executive trust."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
