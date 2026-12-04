"""General Education Part 2 (`curYil=3146`): `TÜRK 103`, `EF 403`, and `TAR 203`.

Each general-education course has 2 DAG-chained units (per Section 3.1) with zero cross-course
prerequisite edges (per Section 3.3):
  - TÜRK 103 Critical Reading and Writing in Turkish (Sem 3, 4 ECTS)
  - EF 403 Ethics and Occupational Safety in Engineering (Sem 5, 1 ECTS)
  - TAR 203 Principles of Atatürk and Formation of Modern Turkey (Sem 6, 4 ECTS)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- TÜRK 103: Critical Reading and Writing in Turkish (Semester 3, 1361..1362) ---
    {
        "slug": "turk103-dil-kultur-yazim",
        "name": "TÜRK 103: Language Classification, History of Turkish & TDK Orthography/Punctuation",
        "description": (
            "Language, thought, and culture relations, genealogical (`Ural-Altaic`) and typological "
            "(`agglutinative / sondan eklemeli`) classification of world languages, historical periods "
            "of Turkish (`Orkhon`, Old Anatolian, Modern), and TDK orthography (`yazım`) and punctuation (`noktalama`) rules."
        ),
        "display_order": 1361,
        "prereqs": [],
    },
    {
        "slug": "turk103-elestirel-okuma-anlatim",
        "name": "TÜRK 103: Turkish Phonology, Expression Defects (`Anlatım Bozuklukları`) & Formal Writing",
        "description": (
            "Palatal/labial vowel harmony and consonant mutation/assimilation (`ses olayları`), "
            "semantic and syntactic expression defects (`anlatım bozuklukları`), critical text "
            "analysis, and formal petition (`dilekçe`), report, and scientific citation standards."
        ),
        "display_order": 1362,
        "prereqs": ["turk103-dil-kultur-yazim"],
    },
    # --- EF 403: Ethics and Occupational Safety in Engineering (Semester 5, 1541..1542) ---
    {
        "slug": "ef403-engineering-ethics",
        "name": "EF 403: Ethical Theories, Engineering Codes of Conduct & Classic Case Studies",
        "description": (
            "Utilitarian, Kantian deontological, and virtue ethics, IEEE/ACM/NSPE/TMMOB engineering "
            "canons (public safety paramount, competence boundaries, conflicts of interest, responsible "
            "whistleblowing), and landmark cases (`Therac-25`, `Space Shuttle Challenger`)."
        ),
        "display_order": 1541,
        "prereqs": [],
    },
    {
        "slug": "ef403-occupational-health-safety",
        "name": "EF 403: OHS Law No. `6331`, Hazard Risk Matrices & Hierarchy of Controls",
        "description": (
            "Turkish Occupational Health and Safety Law No. `6331` hazard classes and employer/worker "
            "duties, hazard vs risk (`5x5` L-matrix & Fine-Kinney scoring), NIOSH Hierarchy of "
            "Controls (`Elimination -> Substitution -> Engineering -> Administrative -> PPE`), and office/lab ergonomics."
        ),
        "display_order": 1542,
        "prereqs": ["ef403-engineering-ethics"],
    },
    # --- TAR 203: Principles of Atatürk and Formation of Modern Turkey (Semester 6, 1631..1632) ---
    {
        "slug": "tar203-kurtulus-savasi-sureci",
        "name": "TAR 203: Late Ottoman Reforms, National Struggle Congresses & Treaty of Lausanne",
        "description": (
            "19th-century Ottoman modernization (`Tanzimat` 1839, `Kanun-i Esasi` 1876/1908), "
            "Armistice of Mudros (1918), Amasya Circular, Erzurum and Sivas Congresses (1919), "
            "Opening of TBMM (23 April 1920), Eastern/Southern/Western fronts, Mudanya (1922), and Treaty of Lausanne (24 July 1923)."
        ),
        "display_order": 1631,
        "prereqs": [],
    },
    {
        "slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "name": "TAR 203: Republican Reforms, Foreign Policy (`Montreux`) & Six Principles of Atatürk",
        "description": (
            "Proclamation of the Republic (29 October 1923), political, legal (`Civil Code` 1926), "
            "educational (`Tevhid-i Tedrisat` 1924, Alphabet 1928), social, and economic (`İzmir` 1923) "
            "reforms, Montreux Straits Convention (1936), and Atatürk's six foundational principles."
        ),
        "display_order": 1632,
        "prereqs": ["tar203-kurtulus-savasi-sureci"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- TÜRK 103 Unit 1: turk103-dil-kultur-yazim (5 EN + 2 TR) ---
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "title": "Linguistic Typology of Turkish: Suffixing Agglutination & Vowel Harmony",
        "description": (
            "Explains how Turkish chains invariant grammatical morphemes onto invariant roots "
            "as a textbook agglutinative (`sondan eklemeli`) language."
        ),
        "external_url": "https://www.youtube.com/watch?v=HdqgGsBNeDM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "title": "Turkishle: Two-Way (`a/e`) and Four-Way (`ı/i/u/ü`) Vowel Harmony Rules",
        "description": (
            "Step-by-step phonetic breakdown of palatal (`büyük ünlü uyumu`) and labial (`küçük "
            "ünlü uyumu`) suffix harmony."
        ),
        "external_url": "https://www.youtube.com/watch?v=cz6tZVf8-GI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 11,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "title": "Turkish Language Overview: Historical Stages (`Orkhon` to `1928` Alphabet Reform) & Classification",
        "description": (
            "Encyclopedic reference covering Old Turkic inscriptions, Karakhanid/Ottoman literary "
            "periods, and the 1928 Latin-based Turkish alphabet."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Turkish_language",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "title": "Morphological Typology: Agglutinative vs. Fusional & Isolating Languages",
        "description": (
            "Contrasts agglutinative morphology (Turkish, Japanese, Finnish, Hungarian) against "
            "fusional Indo-European and isolating Sino-Tibetan systems."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Agglutinative_language",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "title": "Elon.io Interactive Turkish Morphology, Suffixing & Orthography Lessons",
        "description": (
            "Interactive exercises practicing suffix attachment, orthography, and vowel/consonant "
            "rules."
        ),
        "external_url": "https://elon.io/learn-turkish/lessons",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "title": "Aker Kartal: TDK Güncel Yazım Kuralları (`de`/`ki` Bağlaçları, Birleşik Sözcükler)",
        "description": (
            "Büyük harflerin kullanımı, `de`/`da` ve `ki` yazımı, kısaltmalar ve birleşik "
            "kelimeleri TDK kılavuzuna göre anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=X--d21iqVcc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "title": "Türk Dil Kurumu (`TDK`) Güncel Türkçe Sözlük ve Yazım Başvuru Portalı",
        "description": (
            "Sözcüklerin doğru yazımı, köken bilgisi ve birleşik/ayrı yazım kuralları için resmi "
            "Türk Dil Kurumu başvuru kaynağı."
        ),
        "external_url": "https://sozluk.gov.tr/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- TÜRK 103 Unit 2: turk103-elestirel-okuma-anlatim (5 EN + 2 TR) ---
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "title": "Turkishle: Turkish `SOV` Sentence Structure, Modifiers & Predicate Focus",
        "description": (
            "Explains Subject-Object-Verb constituent ordering, pre-verbal focus position, and "
            "subordinate participial clauses."
        ),
        "external_url": "https://www.youtube.com/watch?v=hEnv6PPTIbo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "title": "Wikibooks Turkish: Alphabet, Phonetics & Voicing/Devoicing Rules",
        "description": (
            "Covers the 29-letter phonemic alphabet (`8` vowels, `21` consonants), `p/ç/t/k` "
            "lenition (`ünsüz yumuşaması`), and consonant assimilation (`ünsüz benzeşmesi`)."
        ),
        "external_url": "https://en.wikibooks.org/wiki/Turkish/Pronunciation_and_Alphabet",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "title": "Turkish Phonology Reference: Vowel Drop, Epenthesis & Consonant Alternations",
        "description": (
            "Detailed linguistic analysis of `ünlü düşmesi`, buffer consonants (`y/ş/s/n`), "
            "and morphophonemic alternations."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Turkish_phonology",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "title": "Turkish Grammar Reference: Case Marking, Voice (`Çatı`) & Clause Coordination",
        "description": (
            "Covers grammatical cases, active/passive voice agreement (`çatı uyuşmazlığı`), and "
            "shared-argument coordination constraints."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Turkish_grammar",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "title": "Loecsen Interactive Turkish Pronunciation & Everyday Expression Practice",
        "description": (
            "Audio-assisted interactive drills practicing pronunciation, elocution, and core "
            "sentence patterns."
        ),
        "external_url": "https://www.loecsen.com/en/learn-turkish",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "title": "Aker Kartal: Anlatım Bozuklukları — Anlamsal ve Yapısal (Dil Bilgisi) Bozukluklar",
        "description": (
            "Gereksiz sözcük kullanımı, anlamca çelişen ifadeler, öge eksikliği ve çatı "
            "uyuşmazlığını örnek cümlelerle çözen Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=Lxa2hIvGYCI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 34,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "title": "Türkçede Anlatım Bozuklukları Sınıflandırması ve Örnek İncelemeler",
        "description": (
            "Bağlaşıklık (dil bilgisi) ve bağdaşıklık (anlam) düzlemindeki anlatım bozukluğu "
            "türlerini özetleyen Türkçe başvuru maddesi."
        ),
        "external_url": "https://tr.wikipedia.org/wiki/Anlat%C4%B1m_bozuklu%C4%9Fu",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- EF 403 Unit 1: ef403-engineering-ethics (5 EN + 2 TR) ---
    {
        "topic_slug": "ef403-engineering-ethics",
        "title": "ASCE Engineering Ethics Case Study: The Space Shuttle Challenger O-Ring Decision",
        "description": (
            "Examines Roger Boisjoly's engineering data warnings, management override pressures, "
            "and the paramount duty to protect human life."
        ),
        "external_url": "https://www.youtube.com/watch?v=QbtY_Wl-hYI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "title": "Yale University Case Study: The `Therac-25` Radiation Overdose & Software Safety Ethics",
        "description": (
            "Analyzes race conditions, removal of hardware interlocks, overconfidence in software "
            "reuse, and transparent incident reporting."
        ),
        "external_url": "https://www.youtube.com/watch?v=moRRht0WLSY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "title": "NSPE Code of Ethics for Engineers: Six Fundamental Canons & Rules of Practice",
        "description": (
            "Primary engineering ethics standard establishing public safety, competence boundaries, "
            "truthful public statements, and conflict-of-interest disclosure."
        ),
        "external_url": "https://www.nspe.org/resources/ethics/code-ethics",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "title": "Stanford Encyclopedia of Philosophy: Computer and Information Ethics",
        "description": (
            "In-depth philosophical analysis of algorithmic accountability, privacy, software "
            "liability, intellectual property, and professional codes."
        ),
        "external_url": "https://plato.stanford.edu/entries/ethics-computer/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "title": "NSPE Board of Ethical Review (`BER`): Real-World Engineering Dilemma Case Exercises",
        "description": (
            "Interactive archive of real engineering ethics cases where learners evaluate facts "
            "before comparing against the Board's reasoned ethical ruling."
        ),
        "external_url": "https://www.nspe.org/resources/ethics/ethics-resources/board-ethical-review-cases",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "title": "Mühendislik Etiği Ders 1: Meslek Etiği İlkeleri ve Mühendisin Toplumsal Sorumluluğu",
        "description": (
            "Mühendislik meslek ilkeleri, kamu güvenliği önceliği ve çıkar çatışmalarını ele alan "
            "Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=0a_Cfh-k6LE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "title": "Anadolu Üniversitesi AÖF: Etik Kuramları (Faydacılık, Ödev Etiği ve Erdem Etiği)",
        "description": (
            "Sonuççu (`faydacı`), ödev bilinci (`deontolojik`) ve erdem etiği yaklaşımlarını "
            "karşılaştıran Türkçe ders özeti."
        ),
        "external_url": "https://www.youtube.com/watch?v=QfzmgpBB5DY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    # --- EF 403 Unit 2: ef403-occupational-health-safety (5 EN + 2 TR) ---
    {
        "topic_slug": "ef403-occupational-health-safety",
        "title": "Hierarchy of Controls in Health & Safety: 5-Tier Prevention Pyramid Explained",
        "description": (
            "Walks from most effective (`Elimination`, `Substitution`, `Engineering Controls`) "
            "down to `Administrative Controls` and last-resort `PPE`."
        ),
        "external_url": "https://www.youtube.com/watch?v=ijXc7-XU4Eg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "title": "Hazard vs. Risk & Quantitative `5x5` Risk Assessment Matrices",
        "description": (
            "Clarifies intrinsic `hazard` versus `risk = likelihood x severity` and prioritizes "
            "corrective actions across low/medium/intolerable risk bands."
        ),
        "external_url": "https://www.youtube.com/watch?v=-E-jfcoR2W0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 9,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "title": "UK Health and Safety Executive (`HSE`): Five-Step Workplace Risk Assessment Guide",
        "description": (
            "Practical engineering safety guide covering hazard identification, exposed personnel, "
            "control implementation, documentation, and periodic review."
        ),
        "external_url": "https://www.hse.gov.uk/simple-health-safety/risk/index.htm",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "title": "Hierarchy of Hazard Controls: Engineering Interlocks, Ventilation & PPE Limits",
        "description": (
            "Technical reference detailing why collective source controls outperform individual "
            "personal protective equipment."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Hierarchy_of_hazard_controls",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "title": "OSHA Interactive Safety & Ergonomics `eTools` (Computer Workstations, Electrical & Labs)",
        "description": (
            "Interactive web-based hazard checklists and workstation ergonomics evaluation labs."
        ),
        "external_url": "https://www.osha.gov/etools",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "title": "6331 Sayılı İş Sağlığı ve Güvenliği Kanunu: Kapsam, Tehlike Sınıfları ve Yükümlülükler",
        "description": (
            "Az tehlikeli, tehlikeli ve çok tehlikeli işyerleri, işveren/çalışan hak ve yükümlülükleri "
            "ile çalışmaktan kaçınma hakkını özetleyen Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=HyvEJGJmuCc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "title": "Mevzuat Bilgi Sistemi: 6331 Sayılı İş Sağlığı ve Güvenliği Kanunu Tam Metni",
        "description": (
            "Cumhurbaşkanlığı Mevzuat Bilgi Sistemi üzerindeki yürürlükteki 6331 sayılı İSG "
            "Kanunu'nun resmi maddeleri."
        ),
        "external_url": "https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6331&MevzuatTur=1&MevzuatTertip=5",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- TAR 203 Unit 1: tar203-kurtulus-savasi-sureci (5 EN + 2 TR) ---
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "title": "Historical Overview: The Turkish War of Independence (`1919–1923`) & Road to Lausanne",
        "description": (
            "Chronological overview from the Armistice of Mudros (`1918`) and `1919` congresses "
            "through the military fronts, Mudanya, and Lausanne (`1923`)."
        ),
        "external_url": "https://www.youtube.com/watch?v=0y6ea4iRTKs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "title": "Tanzimat Era (`1839–1876`): Ottoman Legal, Administrative & Educational Modernization",
        "description": (
            "Documents the Edict of Gülhane (`1839`), Reform Edict (`1856`), institutional "
            "reforms, and transition toward the `1876` Ottoman Constitution."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Tanzimat",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "title": "Turkish War of Independence: Congresses, Grand National Assembly & Fronts (`1919–1923`)",
        "description": (
            "Comprehensive historical synthesis of `Misak-ı Millî`, the opening of TBMM (`23 April "
            "1920`), Eastern/Southern/Western fronts, and diplomatic treaties."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Turkish_War_of_Independence",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "title": "Primary Historical Archive (BYU): Full Text of the Treaty of Lausanne (`24 July 1923`)",
        "description": (
            "Complete English diplomatic text of the `1923` Treaty of Lausanne recognizing sovereign "
            "borders and abolishing the capitulations."
        ),
        "external_url": "https://wwi.lib.byu.edu/index.php/Treaty_of_Lausanne",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "title": "Khan Academy World History (`Unit 6`): World War I & Post-War Treaties Practice",
        "description": (
            "Interactive history lessons and practice quizzes on World War I fronts, post-1918 "
            "settlements, and national self-determination."
        ),
        "external_url": "https://www.khanacademy.org/humanities/whp-1750/xcabef9ed3fc7da7b:unit-6-world-war-i",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "title": "Millî Mücadele Hazırlık Dönemi: Amasya Genelgesi, Erzurum ve Sivas Kongreleri",
        "description": (
            "19 Mayıs 1919 Samsun'a çıkıştan Amasya Genelgesi, Erzurum-Sivas Kongreleri ve TBMM'nin "
            "açılışına uzanan süreci kronolojik olarak anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=wijeIlABg3M",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "title": "Mehmet Celal Özyıldız: Kurtuluş Savaşı Cepheler, Mudanya ve Lozan Barış Antlaşması",
        "description": (
            "Doğu, Güney ve Batı cephelerini, Mudanya Ateşkes Antlaşması'nı ve Lozan Barış "
            "Antlaşması'nın temel maddelerini işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=PPOWJvzNOGk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 32,
    },
    # --- TAR 203 Unit 2: tar203-inkilaplar-ataturk-ilkeleri (5 EN + 2 TR) ---
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "title": "Historical Documentary: Institutional & Legal Reforms of the Early Turkish Republic",
        "description": (
            "Examines the `1923` proclamation of the Republic, constitutional/legal codification, "
            "educational unification, and social modernization."
        ),
        "external_url": "https://www.youtube.com/watch?v=_xNte33Lm2k",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "title": "Atatürk's Reforms (`1922–1937`): Political, Legal, Educational, Social & Economic Chronology",
        "description": (
            "Structured chronological reference covering `Tevhid-i Tedrisat` (`1924`), the `1926` "
            "Civil Code, the `1928` Alphabet Reform, and `1930–1934` women's suffrage."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Atat%C3%BCrk%27s_reforms",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "title": "Republic of Türkiye MFA: Implementation of the `1936` Montreux Straits Convention",
        "description": (
            "Official Ministry of Foreign Affairs note detailing how the `20 July 1936` Montreux "
            "Convention restored full Turkish sovereignty and regulated passage through the Turkish Straits."
        ),
        "external_url": "https://www.mfa.gov.tr/implementation-of-the-montreux-convention.en.mfa",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "title": "Montreux Convention Regarding the Regime of the Straits (`20 July 1936`): Legal Analysis",
        "description": (
            "Analyzes the Lausanne Straits Commission's replacement at Montreux, merchant vs "
            "warship tonnage/notice rules, and regional peace diplomacy."
        ),
        "external_url": "https://en.wikipedia.org/wiki/Montreux_Convention_Regarding_the_Regime_of_the_Straits",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "title": "Khan Academy World History (`Unit 7`): Interwar State-Building & Modernization Quizzes",
        "description": (
            "Interactive world-history unit and review exercises situating interwar constitutional, "
            "economic, and diplomatic transformations."
        ),
        "external_url": "https://www.khanacademy.org/humanities/whp-1750/xcabef9ed3fc7da7b:unit-7-interwar-and-world-war-ii",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "title": "Mehmet Celal Özyıldız: Atatürk İlkeleri (Cumhuriyetçilik, Laiklik, Halkçılık, Devletçilik)",
        "description": (
            "Altı temel Atatürk ilkesini ve bu ilkeler doğrultusunda gerçekleştirilen Cumhuriyet "
            "inkılaplarını somut örneklerle anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=v8jQOKWtcU0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "title": "Atatürk Araştırma Merkezi (`ATAM`): Atatürk Ansiklopedisi Resmi Akademik Kaynağı",
        "description": (
            "Cumhuriyet dönemi kurumları, inkılap yasaları, dış politika antlaşmaları ve temel "
            "kavramlar üzerine hakemli Türkçe akademik maddeler."
        ),
        "external_url": "https://ataturkansiklopedisi.gov.tr/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- TÜRK 103 Unit 1: turk103-dil-kultur-yazim (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "question_text": (
            "In linguistic typology (**structural / morphological classification**, `yapı bakımından "
            "diller`), how is the Turkish language classified?"
        ),
        "code_snippet": "göz -> göz-lük -> göz-lük-çü -> göz-lük-çü-lük",
        "option_a": "**Agglutinative (`eklemeli / sondan eklemeli`)** — invariant word roots take ordered derivational and inflectional suffixes",
        "option_b": "Isolating / analytic (`tek heceli / yalınlayan`, like Classical Chinese)",
        "option_c": "Fusional / inflecting with internal root-vowel ablaut (`çekimli`, like Arabic or Indo-European)",
        "option_d": "Prefix-only polysynthetic",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Structurally (`yapı bakımından`), Turkish is a suffixing **agglutinative** (`sondan "
            "eklemeli`) language in which the root (`göz`) remains unchanged while suffixes attach "
            "in fixed order under vowel and consonant harmony."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "question_text": (
            "According to **TDK orthography (`Yazım Kuralları`)**, in which Turkish sentence is "
            "`de`/`da` written **correctly** (distinguishing the locative case suffix `-de/-da/-te/-ta` "
            "from the separate conjunction `de`/`da`)?"
        ),
        "code_snippet": None,
        "option_a": "`Toplantı saat üç te başlayacak.`",
        "option_b": "`Bu projede senin de büyük emeğin var.` (`projede` locative suffix attached; `senin de` conjunction separate)",
        "option_c": "`Kitabımı kütüphane de unutmuşum.`",
        "option_d": "`Sende bizimle sinemaya gelecek misin?`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Locative case `-de/-da/-te/-ta` indicates location/scope and is always attached (`projede`, "
            "`kütüphanede`, `üçte`), whereas the additive conjunction `de`/`da` ('also/too') is "
            "always written separately (`senin de`, `Sen de`) and never takes `te`/`ta`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "question_text": (
            "Which monuments (`8th century CE`, `732–735` in present-day Mongolia, erected for "
            "`Kül Tigin`, `Bilge Kağan`, and `Tonyukuk`) represent the **oldest known deciphered "
            "written texts** of the Turkish language?"
        ),
        "code_snippet": None,
        "option_a": "`Kutadgu Bilig` (`1069` Karakhanid period)",
        "option_b": "`Dîvânu Lugâti't-Türk` (`1072–1074`)",
        "option_c": "The **Orkhon Inscriptions (`Orhun Yazıtları / Göktürk Abideleri`)**, deciphered in `1893` by Vilhelm Thomsen",
        "option_d": "`Muhâkemetü'l-Lugateyn` (`1499`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Carved in the `8th century` (`732–735`) in the Old Turkic runiform script and "
            "deciphered by Danish linguist Vilhelm Thomsen in `1893`, the Orkhon Inscriptions are "
            "the earliest attested written monuments of Turkic."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "question_text": (
            "According to **TDK compound-word orthography**, when is a noun + auxiliary verb "
            "compound (`etmek`, `olmak`, `kılmak`, `eylemek`) written as **ONE single word** "
            "rather than two separate words?"
        ),
        "code_snippet": (
            "kayıp + olmak  -> kaybolmak   (vowel drop)\n"
            "his   + etmek  -> hissetmek   (consonant gemination)\n"
            "yardım + etmek -> yardım etmek (no sound change)"
        ),
        "option_a": "Always written as one word (`yardımetmek`, `farketmek`)",
        "option_b": "Always written as two separate words (`kayıp olmak`, `his etmek`)",
        "option_c": (
            "Written **solid (attached)** ONLY when a phonological change — vowel drop (`ünlü düşmesi`) "
            "or consonant doubling (`ünsüz türemesi`) — occurs (`kaybolmak`, `hissetmek`, `affetmek`); "
            "otherwise written **separately** (`yardım etmek`, `fark etmek`, `arz etmek`)"
        ),
        "option_d": "Written solid only in past-tense conjugations",
        "correct_option": AnswerOption.C,
        "explanation": (
            "TDK's rule is strictly phonological: `kayıp + olmak -> kaybolmak` and `red + etmek -> "
            "reddetmek` merge because the first noun undergoes sound change, whereas `fark etmek`, "
            "`terk etmek`, and `yardım etmek` have no sound change and MUST stay separate."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "question_text": (
            "Under **TDK punctuation rules**, which punctuation mark is mandatory between two "
            "clauses when **at least one of the clauses ALREADY contains internal commas** "
            "(for instance, separating serial items or setting off the subject)?"
        ),
        "code_snippet": "At ölür, meydan kalır___ yiğit ölür, şan kalır.",
        "option_a": "**Semicolon (`;` — `noktalı virgül`)**",
        "option_b": "Colon (`:` — `iki nokta`)",
        "option_c": "Ellipsis (`...` — `üç nokta`)",
        "option_d": "Em-dash (`—` — `uzun çizgi`)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "TDK specifies the semicolon (`;`) to separate coordinate clauses that already contain "
            "commas (`At ölür, meydan kalır; yiğit ölür, şan kalır.`), as well as between "
            "comma-separated category groups."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "turk103-dil-kultur-yazim",
        "question_text": (
            "Under **TDK abbreviation (`kısaltma`) case-suffix rules**, compare initialism "
            "`TÜBİTAK` (read as a word) and letter-by-letter initialism `TBMM` vs small-letter "
            "unit symbol `kg`:"
        ),
        "code_snippet": (
            "1. TÜBİTAK + locative\n"
            "2. TBMM    + dative\n"
            "3. 5 kg    + ablative"
        ),
        "option_a": "`TÜBİTAK'da`, `TBMM'ne`, `5 kg.'dan`",
        "option_b": "`TÜBİTAK'ta`, `TBMM'ne` (expanding full words), `5 kg'den`",
        "option_c": "No apostrophes are used after uppercase abbreviations in Turkish",
        "option_d": (
            "`TÜBİTAK'ta` (harmonizes with pronounced word), `TBMM'ye` (harmonizes with last "
            "letter `'Me'`, NOT expanded `'Meclisine'`), and `5 kg'dan` (unit abbreviations have no period and harmonize with full unit `'kilogramdan'`)"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Uppercase initialisms attach suffixes according to how the **abbreviation itself** "
            "is read (`TBMM'ye`, `TDK'den` [Te-De-Ke'den]), whereas lowercase measurement symbols "
            "take no period and attach suffixes according to the **expanded unit reading** (`kg'dan`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- TÜRK 103 Unit 2: turk103-elestirel-okuma-anlatim (6 questions: A:1, B:2, C:1, D:2 -> total TÜRK 103 = A:3, B:3, C:3, D:3) ---
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "question_text": (
            "What type of semantic **expression defect (`anlamsal anlatım bozukluğu`)** occurs in "
            "the Turkish sentence: *`Yaklaşık üç yıla yakın bir süredir bu laboratuvarda çalışıyoruz.`*?"
        ),
        "code_snippet": '"Yaklaşık üç yıla yakın bir süredir bu laboratuvarda çalışıyoruz."',
        "option_a": "Subject-predicate person disagreement (`özne-yüklem uyuşmazlığı`)",
        "option_b": "**Redundant word usage (`gereksiz sözcük kullanımı / duruluk ilkesine aykırılık`)** — both `yaklaşık` and `-a yakın` express approximation",
        "option_c": "Wrong idiomatic meaning (`deyim yanlışlığı`)",
        "option_d": "Missing indirect object (`dolaylı tümleç eksikliği`)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Using `yaklaşık` and `üç yıla yakın` together repeats the exact same approximation "
            "meaning, violating the clarity/conciseness principle (`duruluk`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "question_text": (
            "Which **phonological process (`ses olayı`)** turns `kitap + ı -> kitabı` and "
            "`ağaç + a -> ağaca`, vs `simit + ci -> simitçi`?"
        ),
        "code_snippet": (
            "1. kitap + ı  -> kitabı    (p -> b)\n"
            "2. simit + ci -> simitçi   (c -> ç after voiceless t)"
        ),
        "option_a": "(1) **Consonant lenition/voicing (`ünsüz yumuşaması`)** and (2) **voiceless consonant assimilation (`ünsüz benzeşmesi / sertleşmesi`)**",
        "option_b": "(1) Vowel narrowing (`ünlü daralması`) and (2) vowel drop (`ünlü düşmesi`)",
        "option_c": "(1) Consonant gemination and (2) metathesis",
        "option_d": "Both (1) and (2) are examples of `ulama`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Final voiceless stops/affricates `p, ç, t, k` voice to `b, c, d, g/ğ` before a vowel "
            "(`ünsüz yumuşaması`: `kitabı`), while after voiceless `f, s, t, k, ç, ş, h, p` (`Fıstıkçı "
            "Şahap`), suffix-initial `c, d, g` harden to `ç, t, k` (`ünsüz benzeşmesi`: `simitçi`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "question_text": (
            "Identify the **semantic contradiction (`anlamca çelişen sözlerin bir arada kullanılması`)** "
            "among the four Turkish sentences below:"
        ),
        "code_snippet": None,
        "option_a": "`Sınav sonuçları yarın öğleden sonra açıklanacak.`",
        "option_b": "`Raporu dikkatlice inceleyip eksikleri listeledik.`",
        "option_c": "`Kuşkusuz bu güncelleme sunucu gecikmesini belki azaltabilir.` (`Kuşkusuz` certainty contradicts `belki -ebilir` possibility)",
        "option_d": "`Öğrenciler kütüphaneden sessizce ayrıldı.`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Pairing an absolute certainty adverb (`Kuşkusuz` / `Elbette` / `Kesinlikle`) with a "
            "tentative possibility modal (`belki ... azaltabilir`) creates an internal semantic contradiction."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "question_text": (
            "Examine the coordinated Turkish sentence: *`Öğrencilere her zaman güvenir, asla yarı "
            "yolda bırakmazdı.`* Which **syntactic expression defect (`yapısal anlatım bozukluğu`)** "
            "is present?"
        ),
        "code_snippet": '"Öğrencilere her zaman güvenir, [ ? ] asla yarı yolda bırakmazdı."',
        "option_a": "Redundant adverb (`her zaman`)",
        "option_b": "Active-passive voice mismatch (`çatı uyuşmazlığı`)",
        "option_c": "Misplaced modifier (`sözcüğün yanlış yerde kullanımı`)",
        "option_d": "**Missing direct object (`nesne eksikliği`)** — `güvenir` takes dative `öğrencilere`, whereas `yarı yolda bırakmazdı` requires accusative **`onları / öğrencileri`**",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`Kime güvenir? -> Öğrencilere` (dolaylı tümleç), but `Kimi yarı yolda bırakmazdı? -> "
            "Öğrencileri / onları` (belirtili nesne); omitting `onları` before the second clause is "
            "a syntactic object-omission error."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "question_text": (
            "What causes the **voice mismatch (`çatı uyuşmazlığı`)** in: *`Tüm birim testleri "
            "dikkatlice incelenerek sürümü yayına aldık.`*?"
        ),
        "code_snippet": '"Tüm birim testleri dikkatlice incelenerek (passive) sürümü yayına aldık (active)."',
        "option_a": "Spelling error in `yayına`",
        "option_b": (
            "Combining a **passive** converb (`incelenerek`) with an **active** main verb (`aldık`) "
            "— fix by harmonizing voice (`...inceleyerek sürümü yayına aldık` OR `...incelenerek sürüm yayına alındı`)"
        ),
        "option_c": "Redundant plural suffix `-ler`",
        "option_d": "Incorrect tense on `aldık`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "In Turkish complex sentences with converbs (`fiilimsiler`), non-finite subordinate "
            "verbs and the finite main predicate must agree in active/passive voice (`çatı uyumu`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "turk103-elestirel-okuma-anlatim",
        "question_text": (
            "In a formal Turkish official petition (**`resmî dilekçe`**) addressed by a student to "
            "the Dean's Office of the Faculty of Engineering, which closing formula and required "
            "layout elements are standard?"
        ),
        "code_snippet": (
            "DOĞUŞ ÜNİVERSİTESİ MÜHENDİSLİK FAKÜLTESİ DEKANLIĞINA\n"
            "...\n"
            "[Kapanış ifadesi]\n"
            "Tarih / İmza / Ad-Soyadı / Öğrenci No & Adres-İletişim"
        ),
        "option_a": "Closing with `'Rica ederim.'` when petitioning a higher authority",
        "option_b": "Omitting date and handwritten/electronic signature",
        "option_c": "Writing in poetic figurative prose across 5 pages",
        "option_d": (
            "Concise objective statement ending politely with **`'Gereğini bilgilerinize arz ederim.'`** "
            "(since citizens/students *`arz eder`* to higher/equal authorities, whereas superiors *`rica eder`* to subordinates), with date, signature, full name, and contact details"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "In Turkish official correspondence (`Resmî Yazışmalarda Uygulanacak Usul ve Esaslar`), "
            "`arz ederim` is used toward higher or peer authorities, whereas `rica ederim` expresses "
            "instruction from a higher authority to a subordinate unit."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EF 403 Unit 1: ef403-engineering-ethics (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "ef403-engineering-ethics",
        "question_text": (
            "Across the `IEEE`, `ACM`, `NSPE`, and `TMMOB` Engineering Codes of Ethics, what is "
            "**Canon 1** — the single overriding obligation when duties to an employer/client "
            "conflict with public welfare?"
        ),
        "code_snippet": None,
        "option_a": "Hold **paramount the safety, health, and welfare of the public** above schedule, cost, or employer loyalty",
        "option_b": "Maximize quarterly shareholder return so long as local minimum laws are not broken",
        "option_c": "Defer all safety decisions to marketing and legal departments without objection",
        "option_d": "Keep safety defects confidential forever under NDA even when lives are at imminent risk",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Every major engineering code places **public safety, health, and welfare paramount** — "
            "no commercial deadline or confidentiality clause overrides imminent danger to human life."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "question_text": (
            "Compare **Utilitarian (consequentialist)** ethics and **Kantian Deontological (duty-based)** "
            "ethics when evaluating an engineering decision:"
        ),
        "code_snippet": None,
        "option_a": "Utilitarianism judges actions solely by intentions; Deontology judges solely by financial profit",
        "option_b": (
            "Utilitarianism evaluates actions by **net overall consequences/well-being** across all "
            "affected parties, whereas Deontology evaluates **moral duties, rights, and universalizable rules** (never treating people merely as means)"
        ),
        "option_c": "Both theories state that whatever is legal is automatically ethical",
        "option_d": "Virtue ethics ignores character and focuses only on fines",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Mill/Bentham utilitarianism weighs aggregate harm vs benefit, whereas Kantian "
            "deontology enforces inviolable duties (informed consent, honesty, human dignity) even "
            "when cutting a corner might appear cost-beneficial on average."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "question_text": (
            "Between `1985` and `1987`, the **`Therac-25`** medical linear accelerator delivered "
            "massive radiation overdoses to patients. Which engineering failures caused this tragedy?"
        ),
        "code_snippet": None,
        "option_a": "A mechanical power-grid surge unrelated to software or design",
        "option_b": "Using open-source compilers instead of assembly language",
        "option_c": (
            "Removing `Therac-20`'s independent **hardware safety interlocks** and relying solely "
            "on unverified concurrent software containing race conditions and arithmetic flag overflow"
        ),
        "option_d": "Excessive unit testing that delayed hospital installation",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Nancy Leveson's investigation showed `Therac-20` had the same software bug masked by "
            "physical hardware interlocks; removing those hardware interlocks in `Therac-25` and "
            "dismissing early operator reports turned concurrency bugs into lethal overdoses."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "question_text": (
            "An engineer sits on a municipal procurement committee evaluating cloud vendors, and "
            "one bidding vendor is co-owned by the engineer's brother. What do engineering ethics "
            "codes require regarding this **conflict of interest**?"
        ),
        "code_snippet": None,
        "option_a": "Vote objectively without telling anyone so the committee is not delayed",
        "option_b": "Accept a consulting fee from the vendor after the vote",
        "option_c": "**Promptly disclose** the familial relationship in writing and **recuse oneself** from evaluating or voting on that procurement",
        "option_d": "Secretly share competitors' bid prices to make the competition fair",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Even if an engineer believes they can remain impartial, an undisclosed *apparent or "
            "potential* conflict of interest undermines public trust; full disclosure + recusal is mandatory."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "question_text": (
            "On the eve of the January 28, `1986` **Space Shuttle Challenger** launch (`29°F / "
            "-2°C` ambient forecast), Morton Thiokol engineers (`Roger Boisjoly` et al.) opposed "
            "launching due to O-ring seal stiffening. What pivotal ethical failure occurred when "
            "management told a VP to *'Take off your engineering hat and put on your management hat'*?"
        ),
        "code_snippet": None,
        "option_a": (
            "Subordinating safety-critical engineering judgment and shifting the burden of proof "
            "from *'prove it is safe to launch'* onto *'prove with certainty it will fail'* outside "
            "validated temperature bounds"
        ),
        "option_b": "Engineers failed to raise any concern prior to launch",
        "option_c": "The O-rings had been tested extensively down to `-20°C` with zero erosion",
        "option_d": "Engineers violated ethics by documenting their technical concerns",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The Rogers Commission highlighted both normalization of deviance and the dangerous "
            "inversion of safety burden: overriding domain engineers' no-go recommendation when "
            "operating outside certified thermal data."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "ef403-engineering-ethics",
        "question_text": (
            "Under Richard De George / NSPE ethical criteria, when is **external whistleblowing** "
            "(reporting to regulators/authorities outside the company) ethically justified — and "
            "even obligatory — for an engineer?"
        ),
        "code_snippet": None,
        "option_a": "Immediately upon spotting a minor UI color inconsistency without notifying one's team lead",
        "option_b": "To retaliate over a salary dispute when no public hazard exists",
        "option_c": "External whistleblowing is never permissible under professional codes",
        "option_d": (
            "When a product/process poses **serious, documented threat of harm to the public**, "
            "internal escalation channels up to executive/board level have been exhausted (or are "
            "impossibly urgent/complicit), and the engineer presents verifiable technical evidence"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Responsible engineering practice escalates internally first (`team lead -> safety "
            "officer -> executive/board`), and escalates externally to competent regulators when "
            "serious public harm remains unaddressed."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EF 403 Unit 2: ef403-occupational-health-safety (6 questions: A:1, B:2, C:1, D:2 -> total EF 403 = A:3, B:3, C:3, D:3) ---
    {
        "topic_slug": "ef403-occupational-health-safety",
        "question_text": (
            "In the NIOSH / ISO 45001 **Hierarchy of Hazard Controls**, rank the five control tiers "
            "from **MOST effective (top)** to **LEAST effective (bottom)**:"
        ),
        "code_snippet": None,
        "option_a": "`PPE -> Administrative -> Engineering -> Substitution -> Elimination`",
        "option_b": "`Elimination -> Substitution -> Engineering Controls -> Administrative Controls -> Personal Protective Equipment (PPE)`",
        "option_c": "`Administrative -> PPE -> Elimination -> Engineering -> Substitution`",
        "option_d": "`PPE` is always the first and most reliable control",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Removing the hazard physically (`Elimination`) or replacing a toxic material (`Substitution`) "
            "and isolating people from the hazard (`Engineering`) protect everyone automatically, "
            "whereas `Administrative` signs/shifts and `PPE` depend on fallible human compliance."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "question_text": (
            "In occupational health and safety terminology, what is the precise distinction "
            "between a **hazard (`tehlike`)** and a **risk (`risk`)**?"
        ),
        "code_snippet": "Risk = f(Likelihood, Severity)",
        "option_a": (
            "A **hazard** is an intrinsic source/condition with the potential to cause harm (e.g., "
            "an exposed `400 V` busbar), whereas **risk** combines the **likelihood** and **severity** "
            "of harm occurring under actual exposure"
        ),
        "option_b": "Hazard is a probability between `0` and `1`; risk is a physical chemical",
        "option_c": "Locking and insulating an enclosure eliminates the voltage source's existence rather than lowering risk",
        "option_d": "`Hazard` and `Risk` are legally identical synonyms in OHS standards",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Turkish OHS Law No. `6331` (Art. 3) defines *tehlike* (`hazard`) as the workplace "
            "potential for harm and *risk* as the probability + severity combination of loss/injury "
            "arising from that hazard."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "question_text": (
            "In a standard **`5 x 5` L-Type Risk Matrix** (`Risk Score = Likelihood [1..5] x "
            "Severity [1..5]`), an unguarded lab laser has `Likelihood = 4` (*Likely*) and "
            "`Severity = 5` (*Permanent eye injury*). What is its score and required action under "
            "standard `Low (1–6) / Medium (8–12) / High (15–16) / Intolerable (20–25)` bands?"
        ),
        "code_snippet": "L = 4 (Likely),   S = 5 (Catastrophic / Permanent injury)   --->   R = L * S",
        "option_a": "`R = 9` (Medium — review at next annual audit)",
        "option_b": "`R = 20` (Acceptable if warning sticker is posted)",
        "option_c": "`R = 20` (**Intolerable / Unacceptable risk** — **halt operation immediately** and do not resume until engineering interlocks/enclosures reduce risk)",
        "option_d": "`R = 4.5` (Low risk)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`R = 4 * 5 = 20` falls into the red *Intolerable (`20–25`)* zone: work must stop "
            "immediately until collective controls (beam enclosure + door interlock) bring residual "
            "risk down to an acceptable band."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "question_text": (
            "Into which **three workplace hazard classes (`tehlike sınıfları`)** does Turkish "
            "Occupational Health and Safety **Law No. `6331`** categorize workplaces to determine "
            "OHS specialist certification (`C`, `B`, `A`) and risk-assessment renewal intervals "
            "(`6`, `4`, `2` years)?"
        ),
        "code_snippet": "6331 Sayılı İSG Kanunu — Risk assessment max renewal: 6 yrs / 4 yrs / 2 yrs",
        "option_a": "Public, Private, and Non-Profit",
        "option_b": "Indoor, Outdoor, and Remote",
        "option_c": "Small (`<10`), Medium (`10–49`), and Large (`50+`) only",
        "option_d": "**Less Hazardous (`Az Tehlikeli` — 6 yrs)**, **Hazardous (`Tehlikeli` — 4 yrs)**, and **Very Hazardous (`Çok Tehlikeli` — 2 yrs)**",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Under Law No. `6331` and the Risk Assessment Regulation, workplaces are classified as "
            "*Az Tehlikeli* (software offices, max 6-year renewal), *Tehlikeli* (4-year), and *Çok "
            "Tehlikeli* (heavy construction/mining/chemical plants, 2-year)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "question_text": (
            "Under **Article 13** of Turkish OHS Law No. `6331` (*Right to Abstain from Work / "
            "`Çalışmaktan Kaçınma Hakkı`*), what right does an employee have when confronted with "
            "a **serious and imminent danger (`ciddi ve yakın tehlike`)**?"
        ),
        "code_snippet": None,
        "option_a": "The employee must keep working until the end of the month or forfeit wages",
        "option_b": (
            "Request determination from the OHS board/employer and **abstain from working** until "
            "necessary safety measures are taken (immediately without waiting if danger is unavoidable), "
            "**with full wages and statutory rights preserved**"
        ),
        "option_c": "Only workplaces with `>= 500` employees grant a right to refuse unsafe work",
        "option_d": "The employee must personally purchase safety machinery at their own expense",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Article 13 of Law No. `6331` explicitly protects workers facing serious and imminent "
            "danger: they may abstain from work until the hazard is remediated without any loss "
            "of pay or employment rights."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "ef403-occupational-health-safety",
        "question_text": (
            "For software and computer engineers spending `8+` hours daily at visual display "
            "workstations, which ergonomic setup matches OSHA / Turkish Screen-Equipment OHS guidelines "
            "to prevent musculoskeletal (`carpal tunnel`, cervical) and visual strain?"
        ),
        "code_snippet": None,
        "option_a": "Top of monitor `25 cm` above eye level, wrists bent upward `45°` on desk edge",
        "option_b": "Sitting continuously for `6` hours without micro-breaks in a dark room with screen glare",
        "option_c": "Monitor placed `20 cm` from eyes and knees lifted above hip height without foot support",
        "option_d": (
            "Top of monitor **at or slightly below eye level** (`~50–70 cm` arm's-length viewing "
            "distance), neutral straight wrists with elbows near `90°–100°`, lumbar support, and periodic eye/posture micro-breaks"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Positioning the top of the screen at/slightly below horizontal eye level (`0°–20°` "
            "downward gaze) at arm's length with neutral wrists, supported feet/lumbar spine, and "
            "regular breaks (`20-20-20` rule) minimizes cervical, median-nerve, and ocular strain."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- TAR 203 Unit 1: tar203-kurtulus-savasi-sureci (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "question_text": (
            "Which sequence places the key `1919–1920` milestones of the **Preparatory Period of "
            "the Turkish National Struggle (`Millî Mücadele Hazırlık Dönemi`)** in exact chronological order?"
        ),
        "code_snippet": None,
        "option_a": (
            "Landing at Samsun (`19 May 1919`) -> Amasya Circular (`22 June 1919`) -> Erzurum "
            "Congress (`July–Aug 1919`) -> Sivas Congress (`4–11 Sep 1919`) -> Opening of TBMM (`23 April 1920`)"
        ),
        "option_b": "Sivas Congress -> Erzurum Congress -> Amasya Circular -> Landing at Samsun -> TBMM",
        "option_c": "Opening of TBMM -> Amasya Circular -> Erzurum Congress -> Sivas Congress",
        "option_d": "Erzurum Congress -> Landing at Samsun -> Sivas Congress -> Amasya Circular",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Mustafa Kemal Pasha landed in Samsun on `19 May 1919`, issued the Amasya Circular on "
            "`22 June 1919`, convened the regional-in-assembly/national-in-decisions Erzurum Congress "
            "(`23 Jul – 7 Aug 1919`) and national Sivas Congress (`4–11 Sep 1919`), culminating in "
            "the opening of TBMM in Ankara on `23 April 1920`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "question_text": (
            "Which peace treaty, signed on **24 July 1923**, internationally recognized the "
            "independence and sovereign borders of the new Turkish state and abolished the Ottoman "
            "**capitulations (`kapitülasyonlar`)**?"
        ),
        "code_snippet": None,
        "option_a": "Armistice of Mudros (`30 October 1918`)",
        "option_b": "**Treaty of Lausanne (`Lozan Barış Antlaşması`, `24 July 1923`)**",
        "option_c": "Treaty of Gümrü (`2–3 December 1920`)",
        "option_d": "Armistice of Mudanya (`11 October 1922`)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Following the military ceasefire at Mudanya (`11 October 1922`), the **Treaty of "
            "Lausanne** (`24 July 1923`) superseded the unratified 1920 Sèvres draft, securing "
            "international recognition and complete judicial/fiscal independence via abolition of capitulations."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "question_text": (
            "In `1876`, during the First Constitutional Era (**`I. Meşrutiyet`**), what historic "
            "constitutional milestone occurred in the Ottoman Empire?"
        ),
        "code_snippet": "23 December 1876 — I. Meşrutiyet",
        "option_a": "Proclamation of the Imperial Edict of Gülhane (`Tanzimat Fermanı`, `1839`)",
        "option_b": "Abolition of the Janissary Corps (`Vaka-i Hayriye`, `1826`)",
        "option_c": (
            "Promulgation of **`Kanun-i Esasi`**, the Ottoman Empire's first written constitution, "
            "establishing a bicameral parliament (`Meclis-i Âyan` and elected `Meclis-i Mebusan`)"
        ),
        "option_d": "Signing of the Treaty of Paris (`1856`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "While `Tanzimat` (`1839`) and `Islahat` (`1856`) were imperial reform edicts, "
            "`Kanun-i Esasi` (`23 December 1876`, restored in `II. Meşrutiyet` on `23/24 July 1908`) "
            "introduced parliamentary representation under a written constitution."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "question_text": (
            "Why was the **Amasya Circular (`Amasya Genelgesi`, `22 June 1919`)** a turning point "
            "in the legal and political philosophy of the National Struggle?"
        ),
        "code_snippet": '"Milletin bağımsızlığını, yine milletin azim ve kararı kurtaracaktır."',
        "option_a": "It signed a military ceasefire on the Western Front",
        "option_b": "It accepted foreign mandate and protectorate proposals (`manda ve himaye`)",
        "option_c": (
            "It articulated for the first time the **justification, aim, and method** of the "
            "National Struggle — grounding liberation directly in **national sovereignty** (*'the determination and decision of the nation'*)"
        ),
        "option_d": "It ratified the `1921` Constitution (`Teşkilât-ı Esasiye Kanunu`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "The Amasya Circular declared both that national independence was in danger (*reason*) "
            "and that the nation's own resolve and decision would save it (*method & first call "
            "toward national sovereignty*), calling for a national congress at Sivas."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "question_text": (
            "Which major diplomatic achievement was secured **without armed clashes in Eastern "
            "Thrace** by the **Armistice of Mudanya (`11 October 1922`)** following the Great Offensive?"
        ),
        "code_snippet": "11 October 1922 — Mudanya Ateşkes Antlaşması",
        "option_a": (
            "Eastern Thrace (up to the `Meriç / Maritsa` River, including Edirne), Istanbul, and "
            "the Straits were transferred to the Grand National Assembly (`TBMM`) administration diplomatically"
        ),
        "option_b": "Hatay rejoined Türkiye (`1939`)",
        "option_c": "The International Straits Commission was abolished (`1936` Montreux)",
        "option_d": "The Ottoman Public Debt (`Düyûn-ı Umûmiye`) was fully paid off (`1954`)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Represented by İsmet Pasha at Mudanya (`11 October 1922`), TBMM secured the peaceful "
            "evacuation of Eastern Thrace up to the Maritsa River and civil administration over "
            "Istanbul and the Straits ahead of the Lausanne Peace Conference."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "tar203-kurtulus-savasi-sureci",
        "question_text": (
            "On `28 January 1920`, the last Ottoman Chamber of Deputies (`Son Osmanlı Mebusan "
            "Meclisi`) in Istanbul adopted **`Misak-ı Millî`** (*National Pact*). What were its "
            "core principles?"
        ),
        "code_snippet": None,
        "option_a": "Accepting economic capitulations in exchange for wartime loans",
        "option_b": "Establishing provincial autonomy under foreign mandates",
        "option_c": "Relocating the Ottoman Parliament permanently to Erzurum",
        "option_d": (
            "Indivisible sovereignty within the `30 October 1918` armistice-line homeland "
            "inhabited by an Ottoman-Muslim majority, referendums for `Kars-Ardahan-Batum` & Western "
            "Thrace, and **complete rejection of political, judicial, and financial restrictions (capitulations)**"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "`Misak-ı Millî` codified the non-negotiable borders and full economic/judicial "
            "sovereignty program (`tam bağımsızlık`) carried through to the `1923` Treaty of Lausanne."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- TAR 203 Unit 2: tar203-inkilaplar-ataturk-ilkeleri (6 questions: A:1, B:2, C:1, D:2 -> total TAR 203 = A:3, B:3, C:3, D:3) ---
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "question_text": (
            "Which `3 March 1924` reform law unified all educational and scientific institutions in "
            "Türkiye under the **Ministry of National Education**, ending the dual religious-"
            "secular school split of the late Ottoman era?"
        ),
        "code_snippet": "3 March 1924 — Educational Reform",
        "option_a": "`Türk Medeni Kanunu` (`17 February 1926`)",
        "option_b": "**`Tevhid-i Tedrisat Kanunu`** (*Law on the Unification of Education*, Law No. `430`)",
        "option_c": "`Kabataş / Kabotaj Kanunu` (`1 July 1926`)",
        "option_d": "`Soyadı Kanunu` (`21 June 1934`)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Enacted on `3 March 1924`, `Tevhid-i Tedrisat Kanunu` brought all schools under a "
            "single national, secular, co-educational framework overseen by the Ministry of Education."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "question_text": (
            "Which **six foundational principles** (`Altı İlke`, added to Article 2 of the `1924` "
            "Constitution in `1937`) constitute the **Principles of Atatürk**?"
        ),
        "code_snippet": None,
        "option_a": (
            "**Republicanism (`Cumhuriyetçilik`), Nationalism (`Milliyetçilik`), Populism "
            "(`Halkçılık`), Statism (`Devletçilik`), Secularism (`Laiklik`), and Reformism (`İnkılapçılık`)**"
        ),
        "option_b": "Federalism, Mercantilism, Monarchism, Secularism, Populism, Isolationism",
        "option_c": "Ottomanism, Decentralization, Agrarianism, Statism, Nationalism, Pacifism",
        "option_d": "Parliamentarism, Bicameralism, Corporatism, Secularism, Legalism, Reformism",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The six constitutional pillars adopted into the `1924` Constitution on `5 February 1937` "
            "are *Cumhuriyetçilik*, *Milliyetçilik*, *Halkçılık*, *Devletçilik*, *Laiklik*, and *İnkılapçılık*."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "question_text": (
            "What major legal transformation did the adoption of the **Turkish Civil Code (`Türk "
            "Medeni Kanunu`, `17 February 1926`)** establish?"
        ),
        "code_snippet": "17 February 1926 (effective 4 October 1926) — Türk Medeni Kanunu",
        "option_a": "Granted parliamentary voting and candidacy rights to women (`1934` constitutional amendment)",
        "option_b": "Introduced the Latin-based Turkish alphabet (`1 November 1928`)",
        "option_c": (
            "Unified secular family, inheritance, and property law — establishing civil marriage, "
            "equal inheritance shares, equal courtroom testimony, and divorce rights for women and men"
        ),
        "option_d": "Nationalized coastal maritime shipping (`Kabotaj Kanunu`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Notice the classic distinction tested in `TAR 203`: the `1926` *Medeni Kanun* established "
            "**civil, social, and legal equality** (marriage, divorce, inheritance, professions), "
            "whereas **political suffrage** followed in `1930` (municipal), `1933` (village `muhtar`), and `5 December 1934` (MP)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "question_text": (
            "What did the **Montreux Convention Regarding the Regime of the Straits (`20 July 1936`)** "
            "change relative to the `1923` Lausanne Straits Convention?"
        ),
        "code_snippet": "20 July 1936 — Montreux Straits Convention",
        "option_a": "Closed the Bosphorus and Dardanelles to all peacetime commercial merchant ships",
        "option_b": "Transferred administration of the Straits to a League of Nations commission",
        "option_c": "Fixed Türkiye's southern border with Iraq",
        "option_d": (
            "**Abolished the International Straits Commission and demilitarized zones**, restoring "
            "full Turkish military sovereignty over the Straits while guaranteeing free peacetime "
            "merchant transit and strict tonnage/duration rules on warships"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Through peaceful collective diplomacy at Montreux (`20 July 1936`), Türkiye ended the "
            "Lausanne Straits Commission and remilitarized the Bosphorus and Dardanelles with full sovereign control."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "question_text": (
            "In early Republican economic history, why did Türkiye transition toward **Statism "
            "(`Devletçilik`)** and the **First Five-Year Industrial Plan (`1934–1938`)** while "
            "still preserving private property and enterprise?"
        ),
        "code_snippet": "1923 İzmir Economic Congress  --->  1929 Great Depression  --->  1934 First Five-Year Industrial Plan",
        "option_a": "Because private enterprise was completely outlawed by the `1923` İzmir Economic Congress",
        "option_b": (
            "Because domestic private capital and credit after wartime devastation — compounded by "
            "the **`1929` Great Depression** — could not alone finance large-scale strategic infrastructure "
            "and basic industry (`Sümerbank`, `Etibank`, textiles, iron-steel), requiring pragmatic state-led investment alongside private enterprise"
        ),
        "option_c": "Because Lausanne tariff restrictions remained permanently locked until `1950`",
        "option_d": "To abolish agricultural production in favor of imports",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Atatürk's *Devletçilik* was a pragmatic mixed-economy response to scarce domestic "
            "capital and the `1929` global crash (once Lausanne's 5-year tariff freeze expired in "
            "`1929`), building foundational industry without abolishing private enterprise."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "tar203-inkilaplar-ataturk-ilkeleri",
        "question_text": (
            "Which Atatürk principle specifically rejects social, class, religious, or aristocratic "
            "privilege — grounding laws such as the **`1934` Abolition of Titles/By-names (`Ağa, "
            "Hacı, Hafız, Molla, Efendi, Bey, Paşa`)** and the **Surname Law (`Soyadı Kanunu`)** in "
            "complete **equality before the law**?"
        ),
        "code_snippet": "21 June 1934 Soyadı Kanunu  &  26 November 1934 Lakap ve Unvanların Kaldırılması",
        "option_a": "Statism (`Devletçilik`)",
        "option_b": "Foreign reciprocity",
        "option_c": "Fiscal protectionism",
        "option_d": "**Populism (`Halkçılık`)** — equality of all citizens before the law with zero class or status privileges",
        "correct_option": AnswerOption.D,
        "explanation": (
            "*Halkçılık* (*Populism*) complements *Cumhuriyetçilik* and *Milliyetçilik* by rejecting "
            "hereditary/rank privilege and ensuring equal civic rights, duties, and public services for every citizen."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
