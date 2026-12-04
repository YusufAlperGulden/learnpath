"""Semester 8 Doğuş University Computer Engineering elective seed data (`ITA 102`, `COME 448`).

Covers the two Semester 8 elective courses in the confirmed `curYil=3146` plan:
  - ITA 102 Italian II (`SEC X` University Elective: `passato prossimo` & reflexives, `imperfetto` & pronouns/prepositions, `futuro semplice` & appointments/directions)
  - COME 448 Data Mining and Knowledge Discovery (`SEC VIII` Departmental Elective: preprocessing/OLAP/warehousing, association rules & clustering, classification/anomaly/ROC-AUC)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- ITA 102: Italian II (1811..1813) ---
    {
        "slug": "ita102-passato-prossimo-reflexives",
        "name": "ITA 102: Passato Prossimo (`Essere` vs. `Avere`), Past Participles & Reflexive Verbs",
        "description": (
            "Compound past (`passato prossimo`) auxiliary selection (`avere` transitive vs `essere` "
            "motion/change-of-state/reflexive), irregular past participles (`fatto`, `letto`, `stato`), "
            "gender/number participle agreement, and daily-routine `verbi riflessivi` (`svegliarsi`, `vestirsi`)."
        ),
        "display_order": 1811,
        "prereqs": ["italian-conversation"],
    },
    {
        "slug": "ita102-imperfetto-pronouns-prepositions",
        "name": "ITA 102: `Imperfetto` vs. `Passato Prossimo`, Object Pronouns & Articulated Prepositions",
        "description": (
            "Habitual/background `imperfetto` vs completed `passato prossimo` in narratives, direct "
            "(`lo`, `la`, `li`, `le`), indirect (`mi`, `ti`, `gli`, `le`), and partitive `ne`/`ci` "
            "pronouns, and `preposizioni articolate` (`nel`, `sulla`, `dello`, `agli`)."
        ),
        "display_order": 1812,
        "prereqs": ["ita102-passato-prossimo-reflexives"],
    },
    {
        "slug": "ita102-future-daily-narratives",
        "name": "ITA 102: `Futuro Semplice`, Appointments, Directions, Dates & Professions",
        "description": (
            "Regular and irregular `futuro semplice` stems (`avrò`, `sarò`, `andrò`, `verrò`), "
            "scheduling and cancelling appointments (`fissare/disdire un appuntamento`), giving "
            "urban directions, dates/months/days, and workplace professions."
        ),
        "display_order": 1813,
        "prereqs": ["ita102-imperfetto-pronouns-prepositions"],
    },
    # --- COME 448: Data Mining and Knowledge Discovery (1821..1823) ---
    {
        "slug": "come448-preprocessing-olap-warehousing",
        "name": "COME 448: Data Cleaning, Feature Scaling, Star/Snowflake Warehouses & OLAP Cubes",
        "description": (
            "CRISP-DM/KDD pipeline, missing-value imputation, `z`-score vs min-max scaling, "
            "curse of dimensionality, Kimball Star vs Snowflake data-warehouse schemas, fact vs "
            "dimension tables, and OLAP `roll-up`, `drill-down`, `slice`, `dice`, and `pivot`."
        ),
        "display_order": 1821,
        "prereqs": ["stat208-probability-bayes"],
    },
    {
        "slug": "come448-association-rules-clustering",
        "name": "COME 448: Frequent Itemsets (`Apriori`, `FP-Growth`), Association Rules & Clustering",
        "description": (
            "Market-basket `support`, `confidence`, and `lift`, anti-monotone `Apriori` pruning vs "
            "`FP-Growth` prefix trees, `k`-means/`k`-medoids partitioning, hierarchical linkage, "
            "density-based `DBSCAN` (`eps`, `MinPts`), and Silhouette cluster validation."
        ),
        "display_order": 1822,
        "prereqs": ["come448-preprocessing-olap-warehousing"],
    },
    {
        "slug": "come448-classification-anomaly-eval",
        "name": "COME 448: Decision Trees, Naive Bayes, Anomaly Detection & ROC-AUC Evaluation",
        "description": (
            "Entropy/Information Gain (`ID3`/`C4.5`) vs Gini impurity (`CART`), Laplace-smoothed "
            "Naive Bayes, `k`-NN distance weighting, Isolation Forest / `LOF` outlier detection, "
            "and imbalanced precision, recall, `F1`, `ROC-AUC`, and stratified cross-validation."
        ),
        "display_order": 1823,
        "prereqs": ["come448-association-rules-clustering"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- ITA 102 Unit 1: ita102-passato-prossimo-reflexives (5 EN + 2 TR) ---
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "title": "LearnAmo: `Passato Prossimo` — Choosing Between `Essere` and `Avere`",
        "description": (
            "Clear explanation of transitive vs intransitive motion/state verbs and past-participle "
            "gender/number agreement with `essere`."
        ),
        "external_url": "https://www.youtube.com/watch?v=4PvMIzmnU8Y",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "title": "Teacher Stefano: Italian Reflexive Verbs (`Verbi Riflessivi`) in the Past Tense",
        "description": (
            "Demonstrates reflexive pronoun placement (`mi sono svegliato/a`) and agreement rules "
            "across everyday Italian routines."
        ),
        "external_url": "https://www.youtube.com/watch?v=s-RjG-LzN7A",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "title": "Lawless Italian: `Passato Prossimo` Formation, Irregular Participles & Auxiliaries",
        "description": (
            "Structured grammar guide covering `-ato`/`-uto`/`-ito` endings, high-frequency "
            "irregular participles, and dual-auxiliary verbs (`salire`, `cambiare`, `cominciare`)."
        ),
        "external_url": "https://www.lawlessitalian.com/grammar/verbs/passato-prossimo/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "title": "Lawless Italian: Reflexive & Reciprocal Verbs (`Alzarsi`, `Vestirsi`, `Incontrarsi`)",
        "description": (
            "Reference guide to reflexive pronoun conjugation, modal + infinitive attachment "
            "(`devo alzarmi` / `mi devo alzare`), and compound tenses."
        ),
        "external_url": "https://www.lawlessitalian.com/grammar/verbs/reflexive-verbs/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "title": "Conjuguemos Interactive Drill: Italian `Passato Prossimo` Verb Conjugation Lab",
        "description": (
            "Timed interactive conjugation practice testing `avere`/`essere` selection and irregular "
            "past participles."
        ),
        "external_url": "https://conjuguemos.com/activities/italian/verb/3",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "title": "İtalyanca Dersler: İtalyanca Geçmiş Zaman (`Passato Prossimo`) Konu Anlatımı",
        "description": (
            "`Essere` ve `avere` yardımcı fiilleriyle `passato prossimo` kurulumunu örnek cümlelerle "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=UOzI_kS1HzE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "title": "Raffi Demiryan: İtalyanca Gramer — `Passato Prossimo` ve Düzensiz Ortaçlar",
        "description": (
            "Düzensiz geçmiş zaman ortaçları (`participio passato`) ve özne uyum kurallarını "
            "inceleyen Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=k40cxvUGBlk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- ITA 102 Unit 2: ita102-imperfetto-pronouns-prepositions (5 EN + 2 TR) ---
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "title": "Professor Dave Explains: `L'Imperfetto` vs. `Passato Prossimo` in Italian",
        "description": (
            "Contrasts ongoing/habitual past descriptions (`mentre pioveva...`) against punctual "
            "completed actions (`...è arrivato Marco`)."
        ),
        "external_url": "https://www.youtube.com/watch?v=pkV_MGeQSPQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "title": "Teacher Stefano: Italian Direct & Indirect Object Pronouns (`lo`, `la`, `gli`, `le`)",
        "description": (
            "Step-by-step guide to choosing between direct (`vedere qualcuno -> lo/la`) and "
            "indirect (`telefonare a qualcuno -> gli/le`) pronouns."
        ),
        "external_url": "https://www.youtube.com/watch?v=fIwGqimks6E",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "title": "Lawless Italian: `Imperfetto` Conjugations (`-vo`, `-vi`, `-va`) & Irregular `Essere`/`Fare`",
        "description": (
            "Complete conjugation tables and usage triggers (`sempre`, `di solito`, `mentre`) for "
            "the Italian imperfect tense."
        ),
        "external_url": "https://www.lawlessitalian.com/grammar/verbs/imperfect/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "title": "Lawless Italian: `Preposizioni Articolate` (`di/a/da/in/su` + Definite Articles)",
        "description": (
            "Full matrix combining `di`, `a`, `da`, `in`, and `su` with `il`, `lo`, `l'`, `la`, "
            "`i`, `gli`, and `le` (`nel`, `dello`, `sull'`, `agli`)."
        ),
        "external_url": "https://www.lawlessitalian.com/grammar/prepositions/articulated-prepositions/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "title": "Conjuguemos Interactive Drill: Italian `Imperfetto` Tense Practice",
        "description": (
            "Interactive verb drills testing regular `-are`/`-ere`/`-ire` and irregular `ero`, "
            "`facevo`, `dicevo`, `bevevo` forms."
        ),
        "external_url": "https://conjuguemos.com/activities/italian/verb/4",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "title": "Impara con Lucia: İtalyanca Birleşik Edatlar (`Preposizioni Articolate`)",
        "description": (
            "İtalyanca edatların (`in`, `a`, `da`, `di`, `su`) belirli artikellerle birleşme "
            "tablosunu anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=Jxdk9Np4KAs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "title": "İrem'le İtalya ve İtalyanca: Doğrudan ve Dolaylı Nesne Zamirleri (`Pronomi`)",
        "description": (
            "`Pronomi diretti` ve `pronomi indiretti` yapılarını günlük İtalyanca diyaloglarla "
            "açıklayan Türkçe eğitim videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=YA2be1ycuDE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- ITA 102 Unit 3: ita102-future-daily-narratives (5 EN + 2 TR) ---
    {
        "topic_slug": "ita102-future-daily-narratives",
        "title": "Professor Dave Explains: Italian `Futuro Semplice` — Stems, Endings & Irregulars",
        "description": (
            "Covers regular `-erò`/`-irò` endings, stem-contracted irregulars (`andrò`, `avrò`, "
            "`sarò`, `verrò`), and future of probability."
        ),
        "external_url": "https://www.youtube.com/watch?v=zsotw0Tk_5U",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "title": "Lawless Italian: `Futuro Semplice` Spelling Rules (`-care`/`-gare`, `-ciare`/`-giare`)",
        "description": (
            "Explains why `cercare -> cercherò` inserts `h` to preserve the hard `[k]` sound while "
            "`mangiare -> mangerò` drops `i`."
        ),
        "external_url": "https://www.lawlessitalian.com/grammar/verbs/future-tense/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "title": "Lawless Italian: Italian Dates, Months, Days of the Week & Appointment Expressions",
        "description": (
            "Covers cardinal dates (`il tre maggio`) vs `il primo`, days/months capitalization, and "
            "scheduling/cancelling appointments."
        ),
        "external_url": "https://www.lawlessitalian.com/grammar/dates/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "title": "Lawless Italian: Asking & Giving Street Directions (`Gira a destra`, `Sempre dritto`)",
        "description": (
            "Practical urban navigation vocabulary matching the Doğuş `ITA 102` syllabus on "
            "address descriptions and city directions."
        ),
        "external_url": "https://www.lawlessitalian.com/vocabulary/directions/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "title": "Conjuguemos Interactive Drill: Italian `Futuro Semplice` Conjugation Practice",
        "description": (
            "Interactive exercises testing regular, stem-changing, and irregular Italian future "
            "verb forms."
        ),
        "external_url": "https://conjuguemos.com/activities/italian/verb/6",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "title": "İtalyanca Dersler: A2 Basit Gelecek Zaman (`Futuro Semplice`) Konu Anlatımı",
        "description": (
            "İtalyanca gelecek zaman çekim eklerini, düzensiz kökleri ve randevu/planlama "
            "kalıplarını anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=iCrQh3Z_qSA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "title": "İrem'le İtalya ve İtalyanca: `Futuro Semplice` ve Günlük Planlama Diyalogları",
        "description": (
            "Gelecek zamanın hem planlama hem olasılık (`saranno le otto`) anlamlarını örneklerle "
            "işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=EqFI-bpl7EQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 21,
    },
    # --- COME 448 Unit 1: come448-preprocessing-olap-warehousing (5 EN + 2 TR) ---
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "title": "codebasics: Star Schema vs. Snowflake Schema — Fact & Dimension Tables",
        "description": (
            "Visual walkthrough of denormalized Star dimensions versus normalized Snowflake "
            "hierarchies in analytical data warehouses."
        ),
        "external_url": "https://www.youtube.com/watch?v=hQvCOBv_-LE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "title": "Kimball Dimensional Data Modeling: Fact Grain, Slowly Changing Dimensions & OLAP",
        "description": (
            "Explains transaction/periodic-snapshot fact tables, surrogate keys, and OLAP cube "
            "`roll-up`, `drill-down`, `slice`, and `dice` operations."
        ),
        "external_url": "https://www.youtube.com/watch?v=gRE3E7VUzRU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "title": "scikit-learn User Guide: Preprocessing Data (`StandardScaler`, `MinMaxScaler`, `RobustScaler`)",
        "description": (
            "Official documentation comparing `z`-score standardization, min-max normalization, "
            "IQR outlier-robust scaling, and one-hot encoding without train/test leakage."
        ),
        "external_url": "https://scikit-learn.org/stable/modules/preprocessing.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "title": "scikit-learn User Guide: Univariate & Multivariate Imputation of Missing Values",
        "description": (
            "Covers `SimpleImputer`, `KNNImputer`, `IterativeImputer`, and missingness indicator "
            "features in tabular pipelines."
        ),
        "external_url": "https://scikit-learn.org/stable/modules/impute.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "title": "Kaggle Learn: Hands-On Data Cleaning — Missing Values, Scaling & Inconsistent Text",
        "description": (
            "Interactive notebook exercises practicing missing-data diagnosis (`MCAR`/`MAR`), "
            "scaling vs normalization, and deduplication."
        ),
        "external_url": "https://www.kaggle.com/learn/data-cleaning",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "title": "BilgisayarKavramları: OLAP Küpleri ve Veri Ambarı (`Data Warehouse`) Mimarisi",
        "description": (
            "OLTP ile OLAP sistemlerinin farklarını, çok boyutlu küp işlemlerini ve yıldız şemasını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=hviK6b1Ri3Y",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "title": "BilgisayarKavramları: Veri Ön İşleme ve Veri Temizleme (`Data Preprocessing`)",
        "description": (
            "Eksik veri tamamlama, gürültü temizleme ve özellik ölçeklendirme adımlarını inceleyen "
            "Türkçe veri madenciliği dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=iButBaRPpBM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 17,
    },
    # --- COME 448 Unit 2: come448-association-rules-clustering (5 EN + 2 TR) ---
    {
        "topic_slug": "come448-association-rules-clustering",
        "title": "StatQuest: `K`-Means Clustering — Within-Cluster Variance, Elbow Plot & `K-Means++`",
        "description": (
            "Visual step-by-step trace of centroid assignment, Lloyd updates, WCSS elbow selection, "
            "and sensitivity to initialization."
        ),
        "external_url": "https://www.youtube.com/watch?v=4b5d3muPQmA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "title": "StatQuest: Clustering with `DBSCAN` — Core, Border & Noise Points",
        "description": (
            "Shows how density reachability (`eps`, `MinPts`) discovers non-convex clusters and "
            "isolates noise without pre-specifying `k`."
        ),
        "external_url": "https://www.youtube.com/watch?v=RDZUdRSDOok",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 13,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "title": "`mlxtend` User Guide: Frequent Itemsets via `Apriori` & Support/Confidence/Lift",
        "description": (
            "Worked Python market-basket examples computing candidate generation, downward-closure "
            "pruning, confidence, and lift."
        ),
        "external_url": "https://rasbt.github.io/mlxtend/user_guide/frequent_patterns/apriori/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "title": "scikit-learn User Guide: Clustering Algorithms & Silhouette/Davies-Bouldin Metrics",
        "description": (
            "Compares `KMeans`, agglomerative linkage (`single`, `complete`, `Ward`), `DBSCAN`, "
            "and internal cluster validity scores."
        ),
        "external_url": "https://scikit-learn.org/stable/modules/clustering.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "title": "Naftali Harris Interactive Sandbox: Visualizing `DBSCAN` Density Clustering",
        "description": (
            "Interactive browser simulation letting learners tune `epsilon` and `minPoints` on "
            "smiley-face, ring, and uneven-density datasets."
        ),
        "external_url": "https://www.naftaliharris.com/blog/visualizing-dbscan-clustering/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "title": "BilgisayarKavramları: Veri Madenciliğinde Kümeleme Algoritmaları (`K-Means`, Hiyerarşik)",
        "description": (
            "Bölümlemeli ve hiyerarşik kümeleme yöntemlerini uzaklık ölçütleriyle karşılaştıran "
            "Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=CMbLMiJAx_g",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "title": "BilgisayarKavramları: Veri Madenciliği Uygulamaları ve Birliktelik Kuralları",
        "description": (
            "Birliktelik kuralları (`support`, `confidence`) ve kümeleme analizlerinin veri "
            "setleri üzerinde uygulanışını gösteren Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=5s8IgMfH698",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- COME 448 Unit 3: come448-classification-anomaly-eval (5 EN + 2 TR) ---
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "title": "StatQuest: Decision and Classification Trees — Gini Impurity, Splits & Pruning",
        "description": (
            "Step-by-step calculation of Gini impurity across numeric and categorical splits plus "
            "cost-complexity overfitting prevention."
        ),
        "external_url": "https://www.youtube.com/watch?v=_L39rN6gz7Y",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "title": "StatQuest: `ROC` Curves and `AUC` Threshold Trade-Offs Clearly Explained",
        "description": (
            "Derives True Positive Rate (`Recall`) vs False Positive Rate across classification "
            "thresholds and explains `AUC` interpretation."
        ),
        "external_url": "https://www.youtube.com/watch?v=4jRBRDbJemM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "title": "scikit-learn User Guide: Gaussian, Multinomial & Complement Naive Bayes (`alpha` Smoothing)",
        "description": (
            "Mathematical formulation of conditional-independence classifiers and additive Laplace/Lidstone "
            "smoothing (`alpha > 0`)."
        ),
        "external_url": "https://scikit-learn.org/stable/modules/naive_bayes.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "title": "scikit-learn User Guide: Novelty & Outlier Detection (`IsolationForest`, `LocalOutlierFactor`)",
        "description": (
            "Compares random-partition path-length anomaly scoring (`IsolationForest`) against local "
            "reachability density (`LOF`) on high-dimensional data."
        ),
        "external_url": "https://scikit-learn.org/stable/modules/outlier_detection.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "title": "Kaggle Learn: Intro to Machine Learning — Decision Trees, Validation & Random Forests",
        "description": (
            "Interactive Python notebooks building `DecisionTreeClassifier`/`RandomForest` models "
            "and diagnosing underfitting vs overfitting."
        ),
        "external_url": "https://www.kaggle.com/learn/intro-to-machine-learning",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "title": "BilgisayarKavramları: Karar Ağaçları (`ID3`, Entropi ve Bilgi Kazancı)",
        "description": (
            "Shannon entropisi ve `Information Gain` hesabı ile karar ağacı oluşturma adımlarını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=z_PCJeDOFOk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 21,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "title": "BilgisayarKavramları: `Naive Bayes` Sınıflandırma ve Laplace Düzeltmesi",
        "description": (
            "Koşullu olasılık tabanlı Naive Bayes sınıflandırıcısını sayısal tablo örneği üzerinde "
            "çözen Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=QiLsuwtbw28",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- ITA 102 Unit 1: ita102-passato-prossimo-reflexives (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "question_text": (
            "Complete the Italian sentence in the `passato prossimo` when **Giulia** (feminine "
            "singular) is speaking: `Ieri ___ a Roma in treno.` (`andare`)"
        ),
        "code_snippet": "Ieri (io — Giulia) ________ a Roma in treno.",
        "option_a": "`sono andata`",
        "option_b": "`ho andato`",
        "option_c": "`sono andato`",
        "option_d": "`ha andata`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Intransitive verbs of directed motion like `andare` take `essere` in the `passato "
            "prossimo`, and the past participle agrees in gender and number with the subject "
            "(`Giulia` -> feminine singular `andata`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "question_text": (
            "Which sentence correctly conjugates the irregular past participle of `leggere` "
            "('to read') in `Marco e Luca ___ tutto il libro`?"
        ),
        "code_snippet": "Marco e Luca ________ (leggere) tutto il libro.",
        "option_a": "`sono leggiti`",
        "option_b": "`hanno letto`",
        "option_c": "`hanno leggiuto`",
        "option_d": "`sono letti`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Transitive `leggere` takes `avere` (`hanno`) with irregular past participle `letto`; "
            "with `avere` and a following noun object (`il libro`), the participle stays invariant "
            "masculine singular (`letto`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "question_text": (
            "How do all Italian **reflexive verbs** (`svegliarsi`, `alzarsi`, `vestirsi`) form "
            "their `passato prossimo` for `Le ragazze ___ alle sette` (`svegliarsi`)?"
        ),
        "code_snippet": "Le ragazze ________ (svegliarsi) alle sette.",
        "option_a": "`si hanno svegliato`",
        "option_b": "`hanno svegliatesi`",
        "option_c": "`si sono svegliate`",
        "option_d": "`sono si svegliato`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Every reflexive verb in Italian ALWAYS takes `essere` in compound tenses (`si sono`), "
            "and its past participle agrees with the subject (`Le ragazze` -> feminine plural `svegliate`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "question_text": (
            "Which pair of irregular past participles is 100% accurate in standard Italian?"
        ),
        "code_snippet": None,
        "option_a": "`fare -> farito`, `scrivere -> scrivuto`",
        "option_b": "`venire -> venito`, `aprire -> aprito`",
        "option_c": "`scrivere -> scritto`, `prendere -> preso`, `essere -> stato`",
        "option_d": "`dire -> dicito`, `vedere -> vedito`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`scrivere -> scritto`, `prendere -> preso`, and `essere -> stato` (sharing its past "
            "participle with `stare`, conjugated `sono stato/a`) are standard irregular forms."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "question_text": (
            "Compare the verb `cambiare` in: (1) `Luca ___ casa` (transitive, has direct object "
            "`casa`) vs (2) `Il tempo ___ rapidamente` (intransitive state change). Which auxiliaries "
            "are required?"
        ),
        "code_snippet": (
            "1. Luca ________ casa l'anno scorso.\n"
            "2. Il tempo ________ rapidamente."
        ),
        "option_a": "(1) `ha cambiato` (`avere` with direct object) and (2) `è cambiato` (`essere` intransitive)",
        "option_b": "(1) `è cambiato` and (2) `ha cambiato`",
        "option_c": "`essere` in both sentences",
        "option_d": "`avere` in both sentences with plural agreement",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Dual-auxiliary verbs (`cambiare`, `cominciare`, `finire`, `salire`, `scendere`) take "
            "`avere` when used transitively with a direct object (`ha cambiato casa`) and `essere` "
            "when used intransitively (`il tempo è cambiato`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "ita102-passato-prossimo-reflexives",
        "question_text": (
            "With a modal verb (`dovere`, `potere`, `volere`) followed by a reflexive infinitive "
            "(`alzarsi`) in the `passato prossimo`, how does auxiliary choice depend on pronoun position?"
        ),
        "code_snippet": (
            "A. Maria si ___ dovuta alzare presto.   (pronoun before modal)\n"
            "B. Maria ___ dovuto alzarsi presto.     (pronoun attached to infinitive)"
        ),
        "option_a": "Both A and B must use `avere` (`si ha dovuto` / `ha dovuto`)",
        "option_b": "A uses `avere` and B uses `essere`",
        "option_c": "Reflexive pronouns cannot attach to infinitives after modals",
        "option_d": (
            "When the clitic precedes the modal (`si è dovuta alzare`), `essere` + agreement is "
            "required; when attached to the infinitive (`ha dovuto alzarsi`), `avere` is used"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "In standard Italian grammar, fronting the reflexive pronoun (`mi/ti/si...`) pulls "
            "`essere` + gender/number agreement onto the modal (`si è dovuta alzare`), whereas "
            "enclitic `alzarsi` keeps `avere` (`ha dovuto alzarsi`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- ITA 102 Unit 2: ita102-imperfetto-pronouns-prepositions (6 questions: A:1, B:2, C:1, D:2) ---
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "question_text": (
            "Choose the correct tense pair for background action vs interrupting event: "
            "`Mentre io ___ la cena, il telefono ___ .` (`preparare` / `suonare`)"
        ),
        "code_snippet": "Mentre io ________ (preparare) la cena, il telefono ________ (suonare).",
        "option_a": "`ho preparato` / `suonava`",
        "option_b": "`preparavo` (`imperfetto` ongoing background) / `ha suonato` (`passato prossimo` punctual event)",
        "option_c": "`preparerò` / `suonava`",
        "option_d": "`preparo` / `suonò`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`Mentre` introduces an ongoing background state in the past (`preparavo`, `imperfetto`), "
            "interrupted by a single bounded event (`ha suonato`, `passato prossimo`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "question_text": (
            "Which **articulated preposition** (`preposizione articolata`) correctly combines "
            "`in + gli` before `Stati Uniti` (`___ Stati Uniti`)?"
        ),
        "code_snippet": "Mio fratello lavora ________ (in + gli) Stati Uniti.",
        "option_a": "`negli`",
        "option_b": "`nei`",
        "option_c": "`in gli`",
        "option_d": "`sugli`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Before masculine plural `s + consonant` (`Stati`), the definite article is `gli`, "
            "and `in + gli` contracts mandatorily to `negli` (`negli Stati Uniti`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "question_text": (
            "Choose the correct **indirect object pronoun** to answer `Hai telefonato a Maria?` -> "
            "`Sì, ___ telefono ogni sera` (present) / `a Marco?` -> `Sì, ___ telefono ogni sera`:"
        ),
        "code_snippet": (
            "1. A Maria -> Sì, ____ telefono ogni sera.\n"
            "2. A Marco -> Sì, ____ telefono ogni sera."
        ),
        "option_a": "`la` (to Maria) and `lo` (to Marco)",
        "option_b": "`ne` (to Maria) and `ci` (to Marco)",
        "option_c": "`le` ('to her', Maria) and `gli` ('to him', Marco)",
        "option_d": "`gli` (formal feminine) and `le` (masculine)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`Telefonare a qualcuno` takes an **indirect** object (`a chi?`): third-person singular "
            "indirect pronouns are `le` ('to her') and `gli` ('to him'), whereas `la`/`lo` are direct objects."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "question_text": (
            "Which row gives the irregular `imperfetto` `io` and `loro` forms of `essere` ('to be')?"
        ),
        "code_snippet": "Quando ________ (io, essere) bambino, i miei nonni ________ (loro, essere) a Napoli.",
        "option_a": "`essivo` / `essivano`",
        "option_b": "`sono stato` / `sono stati`",
        "option_c": "`ero` / `eravamo`",
        "option_d": "`ero` (`io`) / `erano` (`loro`)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`Essere` has an irregular `imperfetto` paradigm: `io ero, tu eri, lui/lei era, noi "
            "eravamo, voi eravate, loro erano`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "question_text": (
            "When a 3rd-person **direct object pronoun** (`le`, referring to `le chiavi`) precedes "
            "`avere` in the `passato prossimo`, how is `Hai visto le chiavi?` answered?"
        ),
        "code_snippet": "— Hai visto le chiavi?\n— Sì, ________ su questo tavolo!",
        "option_a": "`le ho visto` (no agreement allowed with `avere`)",
        "option_b": "`le ho viste` (`le` precedes `ho`, triggering mandatory feminine-plural participle agreement `viste`)",
        "option_c": "`gli ho visti`",
        "option_d": "`ne ho visto`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Although `avere` does not agree with following noun objects, a preceding direct-object "
            "clitic (`lo`, `la`, `li`, `le`) triggers obligatory gender/number agreement on the "
            "past participle (`le chiavi` -> `le ho viste`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "ita102-imperfetto-pronouns-prepositions",
        "question_text": (
            "Complete the café dialogue using the partitive pronoun `ne` correctly with a numeric "
            "quantity: `— Quante mele hai comprato? — ___ ho ___ tre.`"
        ),
        "code_snippet": "— Quante mele hai comprato?\n— ____ ho ________ tre.",
        "option_a": "`Le / comprato`",
        "option_b": "`Ci / comprato`",
        "option_c": "`Ne / comprato` (never agrees with `mele`)",
        "option_d": "`Ne / comprate` (`ne` = 'of them' for quantified partitive, agreeing feminine plural with `mele`)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "When replacing a quantified noun (`tre [di quelle mele]`), Italian requires partitive "
            "`ne` (not `le`), and in `passato prossimo` the participle agrees with the noun `ne` "
            "replaces (`mele` -> `comprate`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- ITA 102 Unit 3: ita102-future-daily-narratives (6 questions: A:2, B:1, C:1, D:2 -> total ITA 102 = A:5, B:4, C:4, D:5) ---
    {
        "topic_slug": "ita102-future-daily-narratives",
        "question_text": (
            "Complete the sentence in the `futuro semplice` using irregular `andare`: "
            "`Domani mattina noi ___ dal dentista per l'appuntamento.`"
        ),
        "code_snippet": "Domani mattina noi ________ (andare) dal dentista.",
        "option_a": "`andremo`",
        "option_b": "`anderemo`",
        "option_c": "`andiamo stati`",
        "option_d": "`andranno`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`Andare` drops the thematic `a` in the future stem (`andr-`): `andrò, andrai, andrà, "
            "andremo, andrete, andranno` (`noi -> andremo`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "question_text": (
            "How are calendar dates expressed in standard Italian for **May 1st** versus **May 10th**?"
        ),
        "code_snippet": None,
        "option_a": "`il uno maggio` and `il decimo maggio`",
        "option_b": "`il primo maggio` (ordinal ONLY for the 1st) and `il dieci maggio` (cardinal for days 2–31)",
        "option_c": "`il primo maggio` and `il decimo maggio` (ordinals for all days)",
        "option_d": "`l'uno di Maggio` and `i dieci di Maggio` (months capitalized)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Italian uses ordinal `primo` exclusively for the 1st of a month (`il primo maggio`, "
            "lowercase month name) and cardinal numbers for every other day (`il due`, `l'otto`, "
            "`il dieci maggio`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "question_text": (
            "In a phone call to a clinic, which polite Italian expression means "
            "*'I would like to cancel/postpone tomorrow's appointment'*?"
        ),
        "code_snippet": "— Studio medico Rossi, buongiorno!\n— Buongiorno, ________ l'appuntamento di domani.",
        "option_a": "`vorrei girare a sinistra`",
        "option_b": "`ho fatto la spesa per`",
        "option_c": "`vorrei disdire (o rimandare)`",
        "option_d": "`sono andato dritto a`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`Fissare / prendere un appuntamento` means to schedule an appointment, `disdire un "
            "appuntamento` means to cancel it, and `rimandare / spostare` means to postpone/reschedule it."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "question_text": (
            "Why is `cercare` ('to look for') spelled `cercherò` (inserting `h`) in the `futuro "
            "semplice`, whereas `mangiare` ('to eat') is spelled `mangerò` (dropping `i`)?"
        ),
        "code_snippet": (
            "cercare  -> io cercherò\n"
            "mangiare -> io mangerò"
        ),
        "option_a": (
            "`-care`/`-gare` insert `h` before `e` to preserve the velar `[k]`/`[g]` sound of the "
            "infinitive, whereas `-ciare`/`-giare` already have palatal `[tʃ]`/`[dʒ]` before `e` so silent `i` is dropped"
        ),
        "option_b": "`cercherò` is in the conditional mood rather than future",
        "option_c": "All `-are` verbs insert `h` in the future tense",
        "option_d": "`mangerò` is pronounced with a hard `[g]` sound",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In Italian orthography, `ce` is soft `[tʃe]`, so `cercare` must write `che` (`cercherò`) "
            "to keep hard `[k]`; conversely, `ge` in `mangerò` is already soft `[dʒe]`, making `i` redundant."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "question_text": (
            "Unlike English (*'When I arrive tomorrow, I will call you'*), which tense syntax is "
            "idiomatic and standard in formal Italian when both clauses refer to the future?"
        ),
        "code_snippet": "Quando ________ (arrivare) a Milano domani, ti ________ (chiamare).",
        "option_a": "`arriva` / `chiamava`",
        "option_b": "`è arrivato` / `chiamerà`",
        "option_c": "`arrivava` / `ha chiamato`",
        "option_d": "`arriverò` / `chiamerò` (Italian allows — and in careful style prefers — `futuro semplice` in BOTH the `quando`/`se` clause and the main clause)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Where English forbids `will` after `when`/`if`, standard Italian harmonizes future "
            "time across both clauses: `Quando arriverò a Milano domani, ti chiamerò`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "ita102-future-daily-narratives",
        "question_text": (
            "In the dialogue `— Che ore sono? Non ho l'orologio. — Mah, saranno le undici`, what "
            "grammatical function does `saranno` (`futuro semplice` of `essere`) serve?"
        ),
        "code_snippet": "— Che ore sono?\n— Mah, saranno le undici.",
        "option_a": "Reporting a habitual childhood routine",
        "option_b": "Giving a street direction imperative",
        "option_c": "Describing an event that will happen tomorrow night",
        "option_d": (
            "**Future of probability / conjecture** (`futuro epistemico`) about the PRESENT "
            "('It's probably / must be around eleven o'clock')"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Italian frequently uses `futuro semplice` (`sarà`, `saranno`, `avrà`) to express "
            "present-time approximation or conjecture (`Saranno le undici` = 'It must be around 11')."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 448 Unit 1: come448-preprocessing-olap-warehousing (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "question_text": (
            "In a Kimball **Star Schema** data warehouse, how do the central **fact table** and "
            "surrounding **dimension tables** differ?"
        ),
        "code_snippet": (
            "fact_sales(date_key, product_key, store_key, units_sold, revenue_try)\n"
            "dim_product(product_key, sku, product_name, category, brand)"
        ),
        "option_a": (
            "The fact table stores numeric additive measurements and foreign keys at a defined "
            "grain, while denormalized dimension tables store descriptive `who/what/where/when` attributes for filtering and grouping"
        ),
        "option_b": "Dimension tables store billions of timestamped transactions while fact tables store static lookup strings",
        "option_c": "Star schemas normalize every dimension into 3NF sub-tables (unlike Snowflake schemas)",
        "option_d": "Fact tables forbid foreign keys to improve `INSERT` throughput",
        "correct_option": AnswerOption.A,
        "explanation": (
            "A Star schema places quantitative measures (`units_sold`, `revenue_try`) in a narrow "
            "fact table joined by 1-hop surrogate keys to flat, denormalized dimension tables (whereas "
            "a Snowflake schema normalizes dimensions into multi-table hierarchies)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "question_text": (
            "Which OLAP cube operation aggregates measures **up** a concept hierarchy, such as "
            "summarizing daily city sales into quarterly country sales?"
        ),
        "code_snippet": "(Store_City, Day)  --->  (Country, Quarter)",
        "option_a": "`Drill-down`",
        "option_b": "`Roll-up` (consolidation / climb up hierarchy)",
        "option_c": "`Slice` (fixing a single dimension to one value)",
        "option_d": "`Pivot` (rotating axes without changing granularity)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`Roll-up` climbs up a dimension hierarchy (`City -> Country`, `Day -> Quarter`) or "
            "reduces dimensions, whereas `drill-down` navigates to finer detail."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "question_text": (
            "A feature column has training sample mean `mu = 50` and sample standard deviation "
            "`sigma = 10`. What is the `z`-score standardized value for an observation `x = 75`?"
        ),
        "code_snippet": "z = (x - mu) / sigma",
        "option_a": "`0.75`",
        "option_b": "`-2.5`",
        "option_c": "`+2.5`",
        "option_d": "`0.25`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`z = (75 - 50) / 10 = 25 / 10 = +2.5`, meaning `x` lies `2.5` standard deviations "
            "above the training mean."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "question_text": (
            "Why is calling `scaler.fit_transform(X_all)` **before** `train_test_split(X_all, y)` "
            "a methodological data-leakage bug in a data-mining pipeline?"
        ),
        "code_snippet": (
            "# Buggy:\n"
            "X_scaled = StandardScaler().fit_transform(X_all)\n"
            "X_train, X_test, y_train, y_test = train_test_split(X_scaled, y)\n\n"
            "# Correct:\n"
            "X_train_s = scaler.fit_transform(X_train)\n"
            "X_test_s  = scaler.transform(X_test)"
        ),
        "option_a": "`fit_transform` shuffles row labels randomly",
        "option_b": "`StandardScaler` cannot transform test arrays of different row counts",
        "option_c": (
            "Fitting on `X_all` leaks test-set distribution statistics (`mu`, `sigma`, min/max, "
            "imputation medians) into training, inflating offline validation/test metrics; wrap "
            "preprocessing inside a `Pipeline` fit only on `X_train`"
        ),
        "option_d": "Calling `transform(X_test)` recomputes `X_test`'s own mean and variance",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Any learned statistic (`StandardScaler`, `SimpleImputer`, `PCA`, target encoders) "
            "must be estimated exclusively on training folds (`fit` on `X_train`, `transform` only "
            "on validation/test) to prevent look-ahead leakage."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "question_text": (
            "A sensor feature contains 99% clean readings in `[10, 30]` plus extreme corrupted "
            "spikes at `+100,000`. Why does `MinMaxScaler([0, 1])` crush the 99% normal values "
            "into `[0, 0.0002]`, and which scaler avoids this?"
        ),
        "code_snippet": "x_minmax = (x - x_min) / (x_max - x_min)",
        "option_a": (
            "`MinMaxScaler` divides by `x_max - x_min` (`~100,000`), collapsing inlier variance; "
            "`RobustScaler` centers on the **median** and scales by the **interquartile range (`IQR = Q3 - Q1`)**"
        ),
        "option_b": "`MinMaxScaler` uses logarithms that diverge on positive spikes",
        "option_c": "`StandardScaler` is completely unaffected by `+100,000` outliers because `sigma` ignores extremes",
        "option_d": "`OneHotEncoder` should be applied directly to continuous float sensors",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Both `x_max` (in `MinMaxScaler`) and sample mean/variance (in `StandardScaler`) have "
            "0% breakdown point against extreme outliers, whereas median and `IQR` (`RobustScaler`) "
            "have a 25%–50% breakdown point."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come448-preprocessing-olap-warehousing",
        "question_text": (
            "A retail OLAP cube has `4` dimensions (`Store`, `Product`, `Customer_Segment`, `Time`), "
            "and each dimension has a single flat attribute level plus the `'ALL'` apex (`L_i = 1`). "
            "How many total cuboids exist in the full data cube lattice?"
        ),
        "code_snippet": "Total cuboids = product_{i=1..d} (L_i + 1)",
        "option_a": "`4`",
        "option_b": "`8`",
        "option_c": "`24`",
        "option_d": "`2^4 = 16` cuboids (spanning the `0`-D apex `'ALL'` cuboid down to the `4`-D base cuboid)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "With `d = 4` single-level dimensions (`L_i = 1`), each dimension is either included "
            "or aggregated to `'ALL'`, yielding `prod (1 + 1) = 2^4 = 16` group-by cuboids."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 448 Unit 2: come448-association-rules-clustering (6 questions: A:1, B:2, C:1, D:2) ---
    {
        "topic_slug": "come448-association-rules-clustering",
        "question_text": (
            "Out of `100` supermarket transactions, `40` contain `Bread`, `50` contain `Milk`, and "
            "`30` contain **both** `{Bread, Milk}`. What are `support(Bread -> Milk)`, "
            "`confidence(Bread -> Milk)`, and `lift(Bread -> Milk)`?"
        ),
        "code_snippet": (
            "N = 100,  count(Bread) = 40,  count(Milk) = 50,  count(Bread & Milk) = 30\n"
            "lift(X -> Y) = confidence(X -> Y) / support(Y)"
        ),
        "option_a": "`support = 0.75`, `confidence = 0.30`, `lift = 0.60`",
        "option_b": "`support = 0.30`, `confidence = 0.75` (`30/40`), `lift = 1.50` (`0.75 / 0.50`)",
        "option_c": "`support = 0.30`, `confidence = 0.60` (`30/50`), `lift = 1.20`",
        "option_d": "`support = 0.20`, `confidence = 0.75`, `lift = 1.00`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`support = 30/100 = 0.30`, `confidence(Bread -> Milk) = P(Milk | Bread) = 30/40 = 0.75`, "
            "and `lift = 0.75 / (50/100) = 1.50 > 1` (positive association)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "question_text": (
            "Upon which **anti-monotone (downward-closure) property** does the `Apriori` algorithm "
            "rely to prune candidate itemsets without counting them?"
        ),
        "code_snippet": None,
        "option_a": (
            "Every subset of a frequent itemset MUST also be frequent (equivalently, if `{A, B}` "
            "is infrequent, every superset `{A, B, C}` is guaranteed infrequent)"
        ),
        "option_b": "If `{A}` and `{B}` are frequent, `{A, B}` is guaranteed frequent",
        "option_c": "Confidence is monotonically non-increasing as items are moved to the LHS",
        "option_d": "Lift of a superset is always greater than lift of its subsets",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Because `support(X union Y) <= support(X)`, an infrequent `(k - 1)`-itemset can never "
            "become frequent by adding more items, allowing `Apriori` to prune unviable `k`-candidates a priori."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "question_text": (
            "Why does `DBSCAN` succeed on two interleaved concentric ring clusters containing "
            "scattered background outliers where standard `k`-means (`k = 2`) fails?"
        ),
        "code_snippet": None,
        "option_a": "`DBSCAN` projects points onto linear principal components first",
        "option_b": "`k`-means cannot run in 2D Euclidean space",
        "option_c": (
            "`k`-means induces convex Voronoi partitions around Euclidean centroids and absorbs "
            "all outliers, whereas `DBSCAN` chains core-point `eps`-neighborhoods of arbitrary shape and labels sparse points `-1` (noise)"
        ),
        "option_d": "`DBSCAN` minimizes squared Euclidean distance to cluster medoids",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`k`-means assigns every point (including noise) to the nearest mean, creating linear "
            "Voronoi boundaries that slice concentric rings in half; `DBSCAN` follows connected "
            "high-density regions (`>= MinPts` within `eps`) and isolates noise."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "question_text": (
            "A clustered point `i` has mean intra-cluster distance `a(i) = 1.5` to points in its "
            "own cluster and smallest mean inter-cluster distance `b(i) = 6.0` to the nearest "
            "neighboring cluster. What is its **Silhouette coefficient** `s(i)`?"
        ),
        "code_snippet": "s(i) = (b(i) - a(i)) / max(a(i), b(i))",
        "option_a": "`0.25`",
        "option_b": "`-0.75`",
        "option_c": "`0.60`",
        "option_d": "`+0.75` (`(6.0 - 1.5) / 6.0 = 4.5 / 6.0`, indicating strong cluster cohesion and separation)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`s(i) = (6.0 - 1.5) / max(1.5, 6.0) = 4.5 / 6.0 = +0.75`, close to the ideal `+1.0` "
            "limit (`a(i) << b(i)`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "question_text": (
            "How does `FP-Growth` avoid the primary scalability bottleneck of `Apriori` on dense "
            "transaction datasets with long frequent patterns?"
        ),
        "code_snippet": None,
        "option_a": "It samples 1% of transactions uniformly at random and runs `Apriori`",
        "option_b": (
            "It compresses transactions into a compact prefix `FP-Tree` in **two** database scans "
            "and mines conditional `FP-Trees` recursively without generating exponential candidate sets"
        ),
        "option_c": "It requires `k`-means clustering before rule generation",
        "option_d": "It restricts rules to itemsets of length at most `2`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "When a frequent itemset of size `20` exists, `Apriori` must generate `> 10^6` "
            "candidates and scan the database `20+` times; `FP-Growth` scans the DB twice to build "
            "a shared-prefix `FP-Tree` and mines frequent patterns via conditional pattern bases."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come448-association-rules-clustering",
        "question_text": (
            "An association rule `Coffee -> Water` has `support = 0.40` and high `confidence = 0.80`, "
            "yet `support(Water) = 0.85` across all shoppers. Why is this rule misleading, and "
            "what is its `lift`?"
        ),
        "code_snippet": (
            "confidence(Coffee -> Water) = 0.80\n"
            "support(Water)              = 0.85"
        ),
        "option_a": "The rule is strongly positive because confidence exceeds `0.75`",
        "option_b": "`lift = 0.80 * 0.85 = 0.68`",
        "option_c": "`lift = 1.06`",
        "option_d": (
            "`lift = 0.80 / 0.85 ≈ 0.941 < 1.0` — buying `Coffee` actually **lowers** the "
            "probability of buying `Water` (`80%` vs `85%` baseline), exposing high-confidence illusion on ubiquitous items"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Confidence ignores the unconditional prevalence `P(Y)` of the consequent: because "
            "`85%` of all baskets already contain `Water`, `P(Water | Coffee) = 0.80` represents "
            "a slight negative correlation (`lift = 16/17 ≈ 0.941 < 1`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 448 Unit 3: come448-classification-anomaly-eval (6 questions: A:2, B:1, C:1, D:2 -> total COME 448 = A:5, B:4, C:4, D:5) ---
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "question_text": (
            "A binary decision-tree node contains `6` positive (`+`) examples and `6` negative (`-`) "
            "examples. What are its **Shannon entropy** (base `2`) and **Gini impurity**?"
        ),
        "code_snippet": (
            "p(+) = 0.5,  p(-) = 0.5\n"
            "Entropy = -sum(p_k * log2(p_k))\n"
            "Gini    = 1 - sum(p_k^2)"
        ),
        "option_a": "`Entropy = 1.0 bit`, `Gini = 0.50` (maximum binary impurity)",
        "option_b": "`Entropy = 0.5 bit`, `Gini = 1.00`",
        "option_c": "`Entropy = 0.0 bit`, `Gini = 0.00`",
        "option_d": "`Entropy = 2.0 bits`, `Gini = 0.25`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "At a `50/50` class split, `Entropy = -(0.5 * (-1) + 0.5 * (-1)) = 1.0` bit and "
            "`Gini = 1 - (0.25 + 0.25) = 0.50`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "question_text": (
            "On a credit-card dataset with `9,900` legitimate transactions and `100` fraud cases "
            "(`1%` positive), a trivial classifier predicts `'Legitimate'` for every row. What are "
            "its **accuracy** and fraud **recall**?"
        ),
        "code_snippet": "TP = 0,  FN = 100,  FP = 0,  TN = 9900",
        "option_a": "`Accuracy = 50.0%`, `Recall = 100.0%`",
        "option_b": "`Accuracy = 99.0%`, `Recall = 0.0%` (missing every single fraud case, showing why accuracy fails under severe class imbalance)",
        "option_c": "`Accuracy = 99.0%`, `Recall = 99.0%`",
        "option_d": "`Accuracy = 1.0%`, `Recall = 0.0%`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`Accuracy = (0 + 9900) / 10000 = 99.0%`, yet `Recall = TP / (TP + FN) = 0 / 100 = 0.0%`, "
            "demonstrating why `Precision`, `Recall`, `F1`, and `PR-AUC` are essential on imbalanced data."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "question_text": (
            "A classifier achieves `TP = 40`, `FP = 10`, `FN = 30`, and `TN = 120`. What are its "
            "**Precision**, **Recall**, and **`F1` score**?"
        ),
        "code_snippet": (
            "Precision = TP / (TP + FP)\n"
            "Recall    = TP / (TP + FN)\n"
            "F1        = 2 * TP / (2 * TP + FP + FN)"
        ),
        "option_a": "`Precision = 0.571`, `Recall = 0.800`, `F1 = 0.667`",
        "option_b": "`Precision = 0.800`, `Recall = 0.800`, `F1 = 0.800`",
        "option_c": "`Precision = 0.80` (`40/50`), `Recall ≈ 0.571` (`40/70`), `F1 = 0.667` (`80/120`)",
        "option_d": "`Precision = 0.250`, `Recall = 0.571`, `F1 = 0.348`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`Precision = 40 / (40 + 10) = 0.80`, `Recall = 40 / (40 + 30) = 4/7 ≈ 0.571`, and "
            "`F1 = 80 / (80 + 10 + 30) = 80 / 120 = 2/3 ≈ 0.667`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "question_text": (
            "In Multinomial/Categorical **Naive Bayes**, why is **Laplace smoothing** (`alpha = 1`, "
            "computing `(count(w, c) + 1) / (N_c + |V|)`) critical at prediction time?"
        ),
        "code_snippet": "P(x_1, ..., x_d | C = c) = prod_{j=1..d} P(x_j | C = c)",
        "option_a": (
            "Without smoothing, a single unseen feature/word `count(w, c) = 0` sets `P(w | c) = 0`, "
            "collapsing the entire posterior product `prod_j P(x_j | c)` to `0` and erasing all other evidence"
        ),
        "option_b": "Laplace smoothing removes the conditional-independence assumption between features",
        "option_c": "Laplace smoothing converts Naive Bayes into a linear SVM",
        "option_d": "It is only needed when `|V| = 0`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Because Naive Bayes multiplies conditional likelihoods across all features `j`, one "
            "zero factor annihilates the entire class score; additive `alpha > 0` smoothing ensures "
            "strictly positive probabilities summing to `1`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "question_text": (
            "In `ID3` decision-tree induction, why is raw **Information Gain** biased toward "
            "high-cardinality attributes like `Transaction_ID` or `Student_ID`, and how does `C4.5` "
            "correct this?"
        ),
        "code_snippet": (
            "GainRatio(S, A)     = InfoGain(S, A) / SplitInfo(S, A)\n"
            "SplitInfo(S, A)     = -sum_v (|S_v| / |S|) * log2(|S_v| / |S|)"
        ),
        "option_a": "`Transaction_ID` has `InfoGain = 0` because every child has 1 row",
        "option_b": "`C4.5` replaces trees with `k`-means centroids",
        "option_c": "`C4.5` multiplies `InfoGain` by `log_2(|S|)` to reward deeper splits",
        "option_d": (
            "Splitting on a unique ID creates `|S|` pure 1-sample leaves (`H_after = 0`, maximizing "
            "`InfoGain` with zero generalization); `C4.5` divides by `SplitInfo(S, A) = log_2 |S|` (**Gain Ratio**) to penalize wide fragmentation"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "A unique key yields pure singleton leaves (`InfoGain = H(S)`), tricking greedy `ID3` "
            "into memorizing IDs; `C4.5` normalizes by `SplitInfo` (high when data splits into "
            "many tiny branches)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come448-classification-anomaly-eval",
        "question_text": (
            "How does an **Isolation Forest** identify anomalies without computing pairwise `O(n^2)` "
            "point distances?"
        ),
        "code_snippet": None,
        "option_a": "Anomalies always have the longest root-to-leaf path lengths in random trees",
        "option_b": "It trains a deep autoencoder on labeled anomalies",
        "option_c": "It fits a multivariate Gaussian and flags points within `1` standard deviation",
        "option_d": (
            "Random feature-threshold splits isolate few-and-different outliers near the root, "
            "yielding **shorter average root-to-leaf path lengths** `E[h(x)]` across the ensemble than dense normal points"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Because anomalies are sparse and distant from dense clusters, random axis-parallel "
            "cuts separate them in very few partitions (short `E[h(x)]` -> anomaly score near `1.0`) "
            "in `O(T * psi * log psi)` time."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
