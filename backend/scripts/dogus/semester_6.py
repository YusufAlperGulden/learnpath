"""Semester 6 Doğuş University Computer Engineering curriculum seed data.

Covers the two Semester 6 technical compulsory courses in the `curYil=3146` plan:
  - COME 342 Introduction to Software Engineering (SDLC/Agile/requirements, architecture/UML/GoF patterns, testing/quality/CI-CD)
  - EEE 232 Discrete Time Signals and Systems (discrete LTI & convolution, DTFT/DFT/FFT, Z-transform/ROC & FIR/IIR filters)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 342: Introduction to Software Engineering (1611..1613) ---
    {
        "slug": "come342-sdlc-agile-requirements",
        "name": "COME 342: SDLC Models, Agile Scrum & Requirements Engineering",
        "description": (
            "Waterfall, V-Model, Spiral, and Agile Scrum lifecycles, functional vs non-functional "
            "quality requirements, UML Use Case `<<include>>`/`<<extend>>` modeling, Design by "
            "Contract, Liskov substitution, and Brooks's Law."
        ),
        "display_order": 1611,
        "prereqs": ["come207-cpp-inheritance-polymorphism"],
    },
    {
        "slug": "come342-architecture-uml-patterns",
        "name": "COME 342: Software Architecture, UML Modeling & GoF Design Patterns",
        "description": (
            "Cohesion and coupling, layered/MVC/microservices architectural styles, UML class "
            "and sequence diagrams, SOLID Dependency Inversion, and GoF creational, structural, "
            "and behavioral design patterns."
        ),
        "display_order": 1612,
        "prereqs": ["come342-sdlc-agile-requirements"],
    },
    {
        "slug": "come342-testing-quality-devops",
        "name": "COME 342: Verification & Validation, Test Coverage & CI/CD Pipelines",
        "description": (
            "Verification vs validation, Test Pyramid unit/integration/E2E balance, equivalence "
            "partitioning and boundary-value analysis, statement/branch coverage, McCabe "
            "cyclomatic complexity, and Continuous Integration / Continuous Delivery."
        ),
        "display_order": 1613,
        "prereqs": ["come342-architecture-uml-patterns"],
    },
    # --- EEE 232: Discrete Time Signals and Systems (1621..1623) ---
    {
        "slug": "eee232-discrete-signals-lti-convolution",
        "name": "EEE 232: Discrete-Time Signals, LTI Properties & Convolution Sum",
        "description": (
            "Unit impulse and step sequences, discrete-time periodicity, linearity, time "
            "invariance, causality, BIBO stability (`sum |h[n]| < infinity`), discrete convolution "
            "sums, and linear constant-coefficient difference equations."
        ),
        "display_order": 1621,
        "prereqs": ["math214-laplace-systems"],
    },
    {
        "slug": "eee232-dtft-dft-frequency-analysis",
        "name": "EEE 232: Sampling, Aliasing, DTFT, N-Point DFT & Fast Fourier Transform",
        "description": (
            "Nyquist-Shannon sampling and aliasing, `2*pi`-periodic Discrete-Time Fourier "
            "Transform (DTFT), N-point Discrete Fourier Transform (DFT) bin resolution, "
            "circular vs linear zero-padded convolution, and O(N log N) Radix-2 FFT."
        ),
        "display_order": 1622,
        "prereqs": ["eee232-discrete-signals-lti-convolution"],
    },
    {
        "slug": "eee232-z-transform-digital-filters",
        "name": "EEE 232: Bilateral Z-Transform, ROC Stability & FIR/IIR Digital Filters",
        "description": (
            "Bilateral and unilateral Z-transforms, Region of Convergence (ROC) geometry, "
            "z-plane pole-zero causality/stability criteria, inverse Z-transforms, and "
            "linear-phase FIR vs recursive IIR digital filter structures."
        ),
        "display_order": 1623,
        "prereqs": ["eee232-dtft-dft-frequency-analysis"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 342 Unit 1: come342-sdlc-agile-requirements (5 EN + 2 TR) ---
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "title": "Scrum Framework in 20 Minutes: Sprints, Roles, Backlogs & Ceremonies",
        "description": (
            "Concrete walkthrough of Product Backlog refinement, Sprint Planning, Daily Scrum, "
            "Sprint Review, and Sprint Retrospectives."
        ),
        "external_url": "https://www.youtube.com/watch?v=SWDhGSZNF9M",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "title": "Introduction to Agile Scrum & Iterative Product Delivery",
        "description": (
            "Compares heavyweight upfront waterfall phases with empirical iterative increments."
        ),
        "external_url": "https://www.youtube.com/watch?v=9TycLR0TqFA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "title": "The Official Scrum Guide (Schwaber & Sutherland)",
        "description": (
            "Canonical specification of Scrum empiricism, Product Owner / Scrum Master / "
            "Developer accountabilities, and Definition of Done."
        ),
        "external_url": "https://scrumguides.org/scrum-guide.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "title": "MIT 6.005 Software Construction Readings: Specifications, Contracts & Subtyping",
        "description": (
            "Covers behavioral specifications, preconditions/postconditions, representation "
            "invariants, and Liskov substitution."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-005-software-construction-spring-2016/pages/readings/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "title": "PlantUML Use-Case Diagram Syntax & `<<include>>`/`<<extend>>` Modeling Lab",
        "description": (
            "Practice modeling actors, system boundaries, and `<<include>>` vs `<<extend>>` "
            "use-case relationships with declarative UML diagrams."
        ),
        "external_url": "https://plantuml.com/use-case-diagram",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "title": "BilgisayarKavramları Yazılım Mühendisliği 1: Temel Kavramlar ve Gereksinim Analizi",
        "description": (
            "Fonksiyonel ve fonksiyonel olmayan gereksinimler ile yazılım krizi kavramlarını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=pUGHbEGQj0g",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "title": "BilgisayarKavramları: Yazılım Geliştirme Yaşam Döngüsü (SDLC) Modelleri",
        "description": (
            "Çağlayan (Waterfall), V-Modeli, Helezonik (Spiral) ve Çevik (Agile/Scrum) süreç "
            "modellerini karşılaştıran Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=u2rU8Wss4bw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- COME 342 Unit 2: come342-architecture-uml-patterns (5 EN + 2 TR) ---
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "title": "Christopher Okhravi Design Patterns Ep. 1: The Strategy Pattern",
        "description": (
            "Demonstrates why composition over inheritance solves combinatorial subclass "
            "explosion via runtime algorithm injection."
        ),
        "external_url": "https://www.youtube.com/watch?v=v9ejT8FO-7I",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "title": "Christopher Okhravi Design Patterns Ep. 2: The Observer Pattern",
        "description": (
            "Explains loosely coupled one-to-many event notification between subjects and "
            "registered observers."
        ),
        "external_url": "https://www.youtube.com/watch?v=_BpmfnqjgzQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "title": "Refactoring.Guru: Creational Design Patterns (Factory Method, Builder, Singleton)",
        "description": (
            "UML structure diagrams, trade-offs, and multi-language implementations of GoF "
            "creational patterns."
        ),
        "external_url": "https://refactoring.guru/design-patterns/creational-patterns",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "title": "Refactoring.Guru: Behavioral Design Patterns (Strategy, Observer, Command, State)",
        "description": (
            "Deep dive into behavioral object collaboration patterns that minimize tight "
            "inter-class coupling."
        ),
        "external_url": "https://refactoring.guru/design-patterns/behavioral-patterns",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "title": "PlantUML Class Diagram Reference: Composition, Aggregation, Realization & Multiplicity",
        "description": (
            "Hands-on UML class diagram syntax and exercises covering visibility modifiers, "
            "abstract interfaces, and whole-part relationships."
        ),
        "external_url": "https://plantuml.com/class-diagram",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "title": "BilgisayarKavramları: Tasarım Kalıpları (Design Patterns) Nedir?",
        "description": (
            "Yaratımsal, yapısal ve davranışsal GoF tasarım kalıplarının mimari amacını "
            "özetleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=73jTWOhrpLc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "title": "BilgisayarKavramları Tasarım Kalıpları: Singleton Kalıbı ve UML Gösterimi",
        "description": (
            "Tekil nesne (Singleton) tasarım kalıbını, UML sınıf diyagramını ve çok iş "
            "parçacıklı dikkat noktalarını işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=C6Pk-tfBRX0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- COME 342 Unit 3: come342-testing-quality-devops (5 EN + 2 TR) ---
    {
        "topic_slug": "come342-testing-quality-devops",
        "title": "Dave Farley Modern Software Engineering: Continuous Delivery Explained",
        "description": (
            "Shows how automated test suites, small batch commits, and deployment pipelines "
            "keep software releasable at all times."
        ),
        "external_url": "https://www.youtube.com/watch?v=tQMrrNo16jo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "title": "Martin Fowler Engineering Guide: The Practical Test Pyramid",
        "description": (
            "Comprehensive guide to unit tests, test doubles (mocks/stubs/fakes), contract "
            "integration tests, and end-to-end UI tests."
        ),
        "external_url": "https://martinfowler.com/articles/practical-test-pyramid.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "title": "Martin Fowler: Continuous Integration Practices & Trunk-Based Development",
        "description": (
            "Details mainline integration, self-testing builds, fast broken-build repair, and "
            "reproducible test environments."
        ),
        "external_url": "https://martinfowler.com/articles/continuousIntegration.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "title": "Refactoring.Guru: Structural Patterns (Adapter, Decorator, Facade, Proxy)",
        "description": (
            "Shows how Adapter and Proxy seams isolate external I/O dependencies for fast, "
            "deterministic automated testing."
        ),
        "external_url": "https://refactoring.guru/design-patterns/structural-patterns",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "title": "GitHub Actions Official Documentation: Building Automated CI Test Workflows",
        "description": (
            "Step-by-step YAML workflow lab configuring push/PR triggers, matrix test runners, "
            "linters, and build artifacts."
        ),
        "external_url": "https://docs.github.com/en/actions/about-github-actions/understanding-github-actions",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "title": "BilgisayarKavramları Yazılım Mühendisliği 2: Yazılım Süreçleri, Doğrulama ve Geçerleme",
        "description": (
            "Yazılım kalite güvencesi, doğrulama (verification) ve geçerleme (validation) "
            "adımlarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=6Ao75g13wjY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "title": "CI/CD Süreçlerinde Otomatik Yazılım Testi ve Kalite Kapıları",
        "description": (
            "Sürekli entegrasyon ve sürekli teslimat boru hatlarında birim ve entegrasyon "
            "testlerinin rolünü inceleyen Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=Oq9I90WMJv8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- EEE 232 Unit 1: eee232-discrete-signals-lti-convolution (5 EN + 2 TR) ---
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "title": "MIT 6.003 Signals and Systems Lecture 2: Discrete-Time Systems & Difference Equations",
        "description": (
            "Introduces discrete-time delay/adder/gain block diagrams, unit sample responses, "
            "and feedback difference equations."
        ),
        "external_url": "https://www.youtube.com/watch?v=Ih4s5IFphCw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "title": "Neso Academy: Discrete-Time Convolution Sum (`y[n] = x[n] * h[n]`) Worked Examples",
        "description": (
            "Demonstrates flip-shift-multiply-sum and tabular array evaluation of discrete "
            "convolution."
        ),
        "external_url": "https://www.youtube.com/watch?v=A6qR7UhLvng",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "title": "The Scientist and Engineer's Guide to DSP Ch. 6: Convolution & Impulse Decomposition",
        "description": (
            "Open textbook chapter explaining delta decomposition, input-side vs output-side "
            "convolution, and edge transient length `L + M - 1`."
        ),
        "external_url": "https://www.dspguide.com/ch6.htm",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "title": "MIT 6.003 Signals and Systems Lecture Notes: LTI Causality, Stability & Modes",
        "description": (
            "Rigorous notes testing linearity, time invariance, causality, and absolute "
            "summability (`sum |h[n]| < infinity`)."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "title": "MIT 6.003 Signals and Systems Problem Sets: Discrete-Time LTI & Convolution",
        "description": (
            "Engineering problem sets on discrete signal transformations, convolution sums, "
            "and difference-equation natural modes."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-003-signals-and-systems-fall-2011/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "title": "Sayısal İşaret İşleme: İşaretlerin Sınıflandırılması ve Temel Ayrık Zaman Dizileri",
        "description": (
            "Sürekli ve ayrık zamanlı sinyaller, birim dürtü (`delta[n]`), birim basamak "
            "(`u[n]`) ve periyodiklik konularını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=v3a4p-ZiZcc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "title": "Sinyaller ve Sistemler: Ayrık Zamanlı Konvolüsyon Toplamı (Convolution Sum)",
        "description": (
            "Ayrık zamanlı doğrusal zamanla değişmeyen (LTI) sistemlerde konvolüsyon toplamını "
            "sayısal örneklerle çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=pCVgWkpNv7k",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- EEE 232 Unit 2: eee232-dtft-dft-frequency-analysis (5 EN + 2 TR) ---
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "title": "3Blue1Brown: A Visual Introduction to the Fourier Transform",
        "description": (
            "Builds geometric intuition for complex-plane winding, center-of-mass frequency "
            "peaks, and spectral decomposition."
        ),
        "external_url": "https://www.youtube.com/watch?v=spUNpyF58BY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 21,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "title": "Prof. Steve Brunton: The Fast Fourier Transform (FFT) & Butterfly Recursion",
        "description": (
            "Derives the N-point Vandermonde DFT matrix and shows how even/odd symmetry cuts "
            "cost from O(N^2) to O(N log N)."
        ),
        "external_url": "https://www.youtube.com/watch?v=E8HeD-MUrjY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "title": "PySDR Guide: Frequency Domain, Nyquist Aliasing, FFT Bins & Windowing",
        "description": (
            "Practical engineering walkthrough of sampling rates, spectral leakage, Hann/Hamming "
            "windows, and FFT bin frequency mapping."
        ),
        "external_url": "https://pysdr.org/content/frequency_domain.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "title": "The Scientist and Engineer's Guide to DSP Ch. 8: The Discrete Fourier Transform",
        "description": (
            "Covers real/polar DFT representations, conjugate symmetry of real inputs, and "
            "Parseval's energy theorem."
        ),
        "external_url": "https://www.dspguide.com/ch8.htm",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "title": "Falstad Interactive Fourier Harmonics, Phase & Aliasing Applet",
        "description": (
            "Synthesize waveforms from magnitude/phase harmonics and hear/inspect spectral "
            "aliasing interactively in the browser."
        ),
        "external_url": "https://www.falstad.com/fourier/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "title": "Ayrık Zamanlı Fourier Dönüşümü (DTFT) ve Frekans Tepkisi Ders Anlatımı",
        "description": (
            "`2*pi` periyodik DTFT tanımı, yakınsama koşulları ve temel dönüşüm çiftlerini "
            "işleyen Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=CO6zWqgYEqk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 28,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "title": "Dijital Sinyal İşleme: Ayrık Fourier Dönüşümü (DFT) ve Örnekleme Analizi",
        "description": (
            "N-noktalı DFT hesabı, frekans çözünürlüğü ve örtüşme (aliasing) kavramlarını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=PpKExMJS_AU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- EEE 232 Unit 3: eee232-z-transform-digital-filters (5 EN + 2 TR) ---
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "title": "Neso Academy: Introduction to Bilateral & Unilateral Z-Transforms",
        "description": (
            "Defines `X(z) = sum x[n] z^(-n)` and relates the unit circle `z = e^(j*omega)` "
            "directly to the DTFT."
        ),
        "external_url": "https://www.youtube.com/watch?v=mJgVOV9jRZU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "title": "Neso Academy: Region of Convergence (ROC) Properties, Causality & Stability",
        "description": (
            "Explains ring/exterior/interior ROC shapes and why causal BIBO-stable systems "
            "have all poles strictly inside `|z| < 1`."
        ),
        "external_url": "https://www.youtube.com/watch?v=LyOQVvPVIuE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "title": "The Scientist and Engineer's Guide to DSP Ch. 33: The Z-Transform & Recursive Filters",
        "description": (
            "Connects difference-equation coefficients to z-plane pole-zero plots and "
            "recursive biquad filter responses."
        ),
        "external_url": "https://www.dspguide.com/ch33.htm",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "title": "PySDR Engineering Guide: Digital Filters (FIR Windowed-Sinc vs. IIR Designs)",
        "description": (
            "Contrasts linear-phase non-recursive FIR taps with sharp low-order recursive "
            "IIR filters."
        ),
        "external_url": "https://pysdr.org/content/filters.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "title": "Falstad Interactive Z-Plane Pole-Zero & FIR/IIR Digital Filter Lab",
        "description": (
            "Drag poles and zeros inside or outside the unit circle to hear and inspect live "
            "magnitude, phase, and impulse responses."
        ),
        "external_url": "https://www.falstad.com/dfilter/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "title": "Z-Dönüşümü 1: Konu Anlatımı, Yakınsama Bölgesi (ROC) ve Çözümlü Örnekler",
        "description": (
            "Sağ yanlı ve sol yanlı dizilerin Z-dönüşümü ve yakınsama bölgesi kurallarını "
            "örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=b67srrxN1-A",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "title": "Z-Dönüşümü 2: Z-Düzlemi Özellikleri, Ters Z-Dönüşümü ve Fark Denklemleri",
        "description": (
            "Zaman kaydırma, konvolüsyon özelliği ve basit kesirlerle ters Z-dönüşümünü "
            "çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=WDA3zybMOuw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 342 Unit 1: come342-sdlc-agile-requirements (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "question_text": (
            "How does the plan-driven V-Model compare against Agile Scrum when selecting a "
            "software development lifecycle (`SDLC`)?"
        ),
        "code_snippet": None,
        "option_a": (
            "V-Model suits safety-critical systems with stable upfront regulatory specs and "
            "paired verification levels, whereas Scrum suits evolving products refined via short "
            "empirical feedback sprints"
        ),
        "option_b": "V-Model forbids any unit or integration testing until after production deployment",
        "option_c": "Scrum requires freezing 100% of multi-year requirements before Sprint 1 starts",
        "option_d": "Neither model produces testable increments",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The V-Model pairs each specification level (requirements, architecture, module design) "
            "with an explicit test phase, while Scrum optimizes adaptability under requirement uncertainty."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "question_text": (
            "Which requirement statement below is a measurable Non-Functional Requirement (`NFR`) "
            "rather than a Functional Requirement (`FR`)?"
        ),
        "code_snippet": None,
        "option_a": "Students can bookmark a learning resource from the recommendations screen",
        "option_b": (
            "The `GET /api/v1/recommendations` endpoint shall respond with `p95` latency below "
            "`200 ms` under `50` concurrent authenticated users"
        ),
        "option_c": "Submitting a diagnostic quiz calculates per-topic percentage scores",
        "option_d": "Administrators can create a new topic with prerequisite links",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Functional requirements define *what* actions/outputs the system provides (`A`, `C`, `D`); "
            "non-functional requirements constrain quality attributes such as latency, throughput, or security (`B`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "question_text": (
            "In a UML Use Case diagram, what is the semantic difference between `<<include>>` "
            "and `<<extend>>` relationships?"
        ),
        "code_snippet": (
            "(Submit Order) ---- <<include>> ----> (Validate Payment)\n"
            "(Submit Order) <--- <<extend>>  ----- (Apply Promo Code)"
        ),
        "option_a": "`<<include>>` is optional while `<<extend>>` runs unconditionally every time",
        "option_b": "`<<include>>` represents class inheritance between human actors",
        "option_c": (
            "`<<include>>` factors out mandatory shared steps invoked on every execution of the "
            "base use case, whereas `<<extend>>` attaches optional/conditional behavior at an extension point"
        ),
        "option_d": "Both arrows have identical UML semantics",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Base use case `Submit Order` is incomplete without `<<include>>` target `Validate Payment`, "
            "whereas `Submit Order` stands complete on its own and `Apply Promo Code` extends it conditionally."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "question_text": (
            "According to the Scrum Guide, how are accountabilities divided between the Product "
            "Owner and Developers regarding backlog management during a Sprint?"
        ),
        "code_snippet": None,
        "option_a": "The Scrum Master assigns daily code tasks and prioritizes the Product Backlog",
        "option_b": "Stakeholders directly inject new mandatory features into the Sprint Backlog daily",
        "option_c": "Developers are forbidden from refactoring without external committee sign-off",
        "option_d": (
            "The Product Owner maximizes value by ordering the Product Backlog, while Developers "
            "own the Sprint Backlog plan for achieving the Sprint Goal without scope changes that endanger it"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Clear separation between *what* delivers highest business value (Product Owner) and "
            "*how* the increment is built (Developers) protects Sprint focus and predictability."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "question_text": (
            "Under Design-by-Contract and the Liskov Substitution Principle (`LSP`), when subtype "
            "`Sub` overrides `Base::process(x)`, how may preconditions and postconditions validly change?"
        ),
        "code_snippet": None,
        "option_a": (
            "`Sub::process` may require no stronger precondition (accept equal or wider inputs) "
            "and must guarantee no weaker postcondition (deliver equal or tighter outputs) than `Base::process`"
        ),
        "option_b": "`Sub::process` may tighten preconditions to reject inputs accepted by `Base`",
        "option_c": "`Sub::process` may weaken postconditions to return arbitrary error sentinels",
        "option_d": "`LSP` applies only to `private` non-virtual helper methods",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Callers programmed against `Base`'s contract only satisfy `Base`'s precondition and "
            "rely on `Base`'s postcondition; strengthening preconditions or weakening postconditions breaks `LSP`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come342-sdlc-agile-requirements",
        "question_text": (
            "A software team grows from `4` engineers to `9` engineers late in a behind-schedule "
            "milestone. How does the count of undirected pairwise communication channels `n(n - 1)/2` "
            "change, and what does Brooks's Law state?"
        ),
        "code_snippet": "Channels(n) = n * (n - 1) / 2,   n: 4 -> 9",
        "option_a": "Channels increase from 4 to 9; delivery date halves automatically",
        "option_b": "Channels stay constant at 6 when Scrum is used",
        "option_c": "Channels increase from 8 to 18; testing effort drops to zero",
        "option_d": (
            "Channels jump `6x` from `6` to `36`, and ramp-up plus coordination overhead causes "
            "adding people to a late software project to make it later"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "`4 * 3 / 2 = 6` vs `9 * 8 / 2 = 36` channels; because software tasks have sequential "
            "dependencies and onboarding taxes existing staff, late headcount additions delay delivery."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 342 Unit 2: come342-architecture-uml-patterns (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "question_text": (
            "Why do maintainable software architectures aim for high cohesion within modules and "
            "low coupling between modules?"
        ),
        "code_snippet": None,
        "option_a": "Low cohesion and high coupling let every class directly mutate every other class's fields",
        "option_b": (
            "High cohesion groups closely related responsibilities in one module, while low "
            "coupling minimizes inter-module assumptions so changes do not ripple across the system"
        ),
        "option_c": "High coupling eliminates the need for interfaces or unit tests",
        "option_d": "Cohesion and coupling apply only to assembly language programs",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Focused modules with narrow, stable interfaces can be understood, tested, and "
            "replaced independently."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "question_text": (
            "In a UML Class Diagram, what does a filled black diamond at the `Invoice` end of "
            "an association to `InvoiceLineItem` represent?"
        ),
        "code_snippet": "[Invoice] <*>------ 1..* [InvoiceLineItem]",
        "option_a": "Loose dependency without field storage",
        "option_b": "Interface realization (`implements`)",
        "option_c": (
            "Composition: exclusive whole-part ownership where `InvoiceLineItem` instances "
            "share the lifecycle of their owning `Invoice`"
        ),
        "option_d": "Shared aggregation where line items outlive deleted invoices across multiple owners",
        "correct_option": AnswerOption.C,
        "explanation": (
            "A filled diamond denotes strong composition (exclusive ownership and cascading "
            "destruction), whereas a hollow diamond denotes shared aggregation."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "question_text": (
            "Which Gang-of-Four (`GoF`) design pattern is implemented by the C++ class structure below?"
        ),
        "code_snippet": (
            "struct Ranker { virtual ~Ranker() = default; virtual Vec rank(const Pool&) = 0; };\n"
            "class RecommendationEngine {\n"
            "    std::unique_ptr<Ranker> ranker_;\n"
            "public:\n"
            "    void setRanker(std::unique_ptr<Ranker> r) { ranker_ = std::move(r); }\n"
            "    Vec recommend(const Pool& p) { return ranker_->rank(p); }\n"
            "};"
        ),
        "option_a": "Singleton",
        "option_b": "Observer",
        "option_c": "Flyweight",
        "option_d": "Strategy",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Strategy defines a family of interchangeable algorithms (`Ranker` implementations) "
            "and lets `RecommendationEngine` swap them dynamically via composition."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "question_text": (
            "How do the structural patterns `Adapter`, `Decorator`, and `Facade` differ in intent?"
        ),
        "code_snippet": None,
        "option_a": (
            "`Adapter` translates an incompatible interface into one a client expects, `Decorator` "
            "wraps an object under the SAME interface to add behavior dynamically, and `Facade` "
            "exposes a simplified front-door API to a complex subsystem"
        ),
        "option_b": "`Adapter` creates singletons, `Decorator` deletes objects, and `Facade` sorts arrays",
        "option_c": "`Decorator` changes the target interface while `Adapter` preserves the exact same interface",
        "option_d": "All three are behavioral patterns for iterating over trees",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Distinguishing interface conversion (`Adapter`), transparent recursive wrapping "
            "(`Decorator`), and subsystem simplification (`Facade`) is fundamental in OO architecture."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "question_text": (
            "Compared with a modular single-deployment monolith, what primary operational "
            "trade-off does a distributed microservices architecture introduce?"
        ),
        "code_snippet": None,
        "option_a": "Microservices guarantee zero network latency and single-process ACID transactions",
        "option_b": (
            "Microservices enable independent scaling and deployment per bounded context, at "
            "the cost of network serialization/failure modes, distributed observability, and "
            "eventual-consistency coordination"
        ),
        "option_c": "Microservices require all services to share one mutable database schema",
        "option_d": "Modular monoliths cannot use automated CI/CD pipelines",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Crossing process/network boundaries replaces fast in-memory calls and single-DB "
            "transactions with RPC timeouts, retries, idempotency keys, and sagas."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come342-architecture-uml-patterns",
        "question_text": (
            "How does applying the Dependency Inversion Principle (`DIP`) to `BillingService` "
            "(depending on an abstract `PaymentPort` interface rather than concrete `StripeSdk`) "
            "improve architecture and unit testing?"
        ),
        "code_snippet": None,
        "option_a": "It forces `BillingService` to make live credit-card HTTP calls during every unit test",
        "option_b": "It merges SQL queries directly into React UI components",
        "option_c": (
            "High-level domain rules remain independent of third-party transport details, and "
            "unit tests can inject fast deterministic in-memory fakes without network I/O"
        ),
        "option_d": "It eliminates compile-time type checking",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Under `DIP`, abstractions are owned by the domain layer and concrete adapters plug "
            "into those ports."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 342 Unit 3: come342-testing-quality-devops (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "come342-testing-quality-devops",
        "question_text": (
            "In software quality engineering (Boehm's `V&V` formulation), how does Verification "
            "differ from Validation?"
        ),
        "code_snippet": None,
        "option_a": "Verification runs only in production while Validation is static syntax checking",
        "option_b": "Verification measures CPU clock speed while Validation formats source code",
        "option_c": (
            "Verification checks 'Are we building the product right?' against specifications, "
            "whereas Validation checks 'Did we build the right product?' against actual user needs"
        ),
        "option_d": "They are identical terms for compiler type checking",
        "correct_option": AnswerOption.C,
        "explanation": (
            "A system can pass Verification (matching a flawed spec 100%) yet fail Validation "
            "if that spec fails to solve the user's real workflow problem."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "question_text": (
            "Why does Fowler's Test Pyramid place a broad base of unit tests beneath a smaller "
            "layer of integration tests and a narrow peak of end-to-end (`E2E`) browser tests?"
        ),
        "code_snippet": None,
        "option_a": "Because unit tests cannot check edge cases or arithmetic logic",
        "option_b": "Because E2E browser tests execute faster than in-memory unit tests",
        "option_c": "Because integration tests do not verify database or API contracts",
        "option_d": (
            "Unit tests execute in milliseconds with pinpoint failure localization, whereas "
            "full-stack E2E UI tests are orders of magnitude slower, costlier, and more brittle"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "An inverted 'ice-cream cone' suite dominated by E2E tests creates slow, flaky CI "
            "feedback loops."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "question_text": (
            "What are the minimum numbers of test inputs needed to achieve (1) `100%` statement "
            "coverage versus (2) `100%` branch (decision) coverage on `applyBonus` below?"
        ),
        "code_snippet": (
            "int applyBonus(int pts, bool isMember) {\n"
            "    if (isMember) {\n"
            "        pts += 15;\n"
            "    }\n"
            "    return pts * 2;\n"
            "}"
        ),
        "option_a": "1 test (`isMember = true`) for 100% statement coverage, and 2 tests (`true` and `false`) for 100% branch coverage",
        "option_b": "2 tests for statement coverage, and 1 test for branch coverage",
        "option_c": "1 test (`isMember = false`) achieves both 100% statement and 100% branch coverage",
        "option_d": "4 tests are required for 100% statement coverage",
        "correct_option": AnswerOption.A,
        "explanation": (
            "An `if` without `else` executes every line when `isMember == true` (`100%` statement), "
            "but testing the skipped `false` edge requires a second test case (`100%` branch)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "question_text": (
            "An enrollment form accepts integer `ectsLoad` in the inclusive range `[18, 45]`. "
            "Under classic Boundary Value Analysis (`BVA`), which minimal boundary test set "
            "probes both inclusive endpoints and their immediate invalid neighbors?"
        ),
        "code_snippet": "Valid domain: 18 <= ectsLoad <= 45  (integer)",
        "option_a": "{ 0, 25, 30, 100 }",
        "option_b": "{ 17, 18, 45, 46 }",
        "option_c": "{ 18, 30, 45 }",
        "option_d": "{ -1, 0, 1 }",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Off-by-one `<` vs `<=` defects hide right on domain boundaries (`min - 1 = 17`, "
            "`min = 18`, `max = 45`, `max + 1 = 46`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "question_text": (
            "What is McCabe's Cyclomatic Complexity `V(G) = D + 1` of the function `gradeBand` below?"
        ),
        "code_snippet": (
            "int gradeBand(int score, bool incomplete) {\n"
            "    if (incomplete)  return 0;\n"
            "    if (score < 50)  return 1;\n"
            "    if (score >= 85) return 3;\n"
            "    return 2;\n"
            "}"
        ),
        "option_a": "4",
        "option_b": "2",
        "option_c": "3",
        "option_d": "6",
        "correct_option": AnswerOption.A,
        "explanation": (
            "There are `D = 3` binary decision predicates (`incomplete`, `score < 50`, `score >= 85`), "
            "giving `V(G) = 3 + 1 = 4` linearly independent basis paths."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come342-testing-quality-devops",
        "question_text": (
            "How do Continuous Integration (`CI`), Continuous Delivery, and Continuous Deployment "
            "differ in a modern DevOps pipeline?"
        ),
        "code_snippet": None,
        "option_a": "CI deploys untested code directly to production once a month",
        "option_b": "Continuous Delivery skips automated testing in favor of manual QA spreadsheets",
        "option_c": "Continuous Deployment requires a manual change-advisory-board ticket per commit",
        "option_d": (
            "CI builds and tests every mainline merge automatically; Continuous Delivery keeps "
            "every green build production-ready behind a manual release trigger, while Continuous "
            "Deployment pushes every green build to production automatically"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Continuous Delivery makes production release a low-risk business decision at any "
            "moment; Continuous Deployment automates that final release step as well."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 232 Unit 1: eee232-discrete-signals-lti-convolution (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "question_text": (
            "Using the sifting property of the discrete-time unit impulse `delta[n]`, evaluate "
            "`S = sum_{n=-infinity}^{infinity} (2^n + 3) * delta[n - 2]`."
        ),
        "code_snippet": "S = sum_{n=-inf}^{+inf} (2^n + 3) * delta[n - 2]",
        "option_a": "7",
        "option_b": "4",
        "option_c": "5",
        "option_d": "11",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`delta[n - 2]` equals `1` only at `n = 2` and `0` for all `n != 2`, extracting "
            "`2^2 + 3 = 4 + 3 = 7`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "question_text": (
            "Is the discrete-time complex exponential `x[n] = exp(j * (3*pi / 4) * n)` periodic, "
            "and if so, what is its fundamental period `N_0` (in samples)?"
        ),
        "code_snippet": "x[n] = e^(j * (3*pi / 4) * n)",
        "option_a": "Aperiodic (not periodic for any integer N_0)",
        "option_b": "Periodic with fundamental period N_0 = 8 samples",
        "option_c": "Periodic with fundamental period N_0 = 4 samples",
        "option_d": "Periodic with fundamental period N_0 = 8/3 samples",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Discrete periodicity requires `(3*pi / 4) * N_0 = 2*pi * m` for positive integers "
            "`N_0, m`, so `N_0 = (8/3) * m`; the smallest integer `m = 3` gives `N_0 = 8`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "question_text": (
            "Classify the discrete-time system `y[n] = n * x[n - 1]` with respect to linearity, "
            "time invariance, and causality."
        ),
        "code_snippet": "y[n] = n * x[n - 1]",
        "option_a": "Linear, time-invariant, and causal",
        "option_b": "Nonlinear, time-invariant, and non-causal",
        "option_c": "Linear and causal, but NOT time-invariant",
        "option_d": "Linear and time-invariant, but non-causal",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Superposition holds (`linear`) and output depends only on past input `n - 1` (`causal`), "
            "but delaying input by `n_0` gives `n * x[n - n_0 - 1] != (n - n_0) * x[n - n_0 - 1]` (`time-varying`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "question_text": (
            "Compute the discrete linear convolution `y[n] = x[n] * h[n]` for `n = 0, 1, 2, 3` "
            "given `x = [2, -1, 3]` (`n = 0, 1, 2`) and `h = [1, 2]` (`n = 0, 1`)."
        ),
        "code_snippet": "x[0..2] = [2, -1, 3],   h[0..1] = [1, 2]",
        "option_a": "[2, -2, 3, 6]",
        "option_b": "[2, 5, 1, 6]",
        "option_c": "[2, 3, 5, 6]",
        "option_d": "[2, 3, 1, 6]",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`y[0] = 2(1) = 2`, `y[1] = 2(2) + (-1)(1) = 3`, `y[2] = (-1)(2) + 3(1) = 1`, "
            "and `y[3] = 3(2) = 6` (sum check: `(2 - 1 + 3)(1 + 2) = 12 = 2 + 3 + 1 + 6`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "question_text": (
            "An LTI system has impulse response `h[n] = (0.5)^n * u[n] + (1.2)^n * u[-n - 1]`. "
            "Is this system causal and/or BIBO stable?"
        ),
        "code_snippet": "h[n] = (0.5)^n u[n] + (1.2)^n u[-n - 1]",
        "option_a": "Non-causal, yet BIBO stable because `sum_{n=-inf}^{+inf} |h[n]| = 2 + 5 = 7 < infinity`",
        "option_b": "Causal and BIBO stable",
        "option_c": "Non-causal and BIBO unstable because `1.2 > 1`",
        "option_d": "Causal and BIBO unstable",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`h[n] != 0` for `n < 0` makes it non-causal; for `n <= -1`, `(1.2)^n = (5/6)^(-n)` "
            "decays as `n -> -infinity` with sum `(5/6)/(1 - 5/6) = 5`, so `sum |h[n]| = 2 + 5 = 7 < infinity`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee232-discrete-signals-lti-convolution",
        "question_text": (
            "Assuming initial rest (`y[n] = 0` for `n < 0`), what is the causal impulse response "
            "`h[n]` of the recursive difference equation `y[n] - 0.6 * y[n - 1] = 2 * x[n]`?"
        ),
        "code_snippet": "y[n] - 0.6 * y[n - 1] = 2 * x[n]   (causal initial rest)",
        "option_a": "h[n] = 2 * (-0.6)^n * u[n]",
        "option_b": "h[n] = 0.6 * (2)^n * u[n]",
        "option_c": "h[n] = 2 * delta[n] - 0.6 * delta[n - 1]",
        "option_d": "h[n] = 2 * (0.6)^n * u[n]",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Setting `x[n] = delta[n]` with `h[-1] = 0` gives `h[0] = 2`, `h[1] = 0.6 * 2`, "
            "`h[2] = (0.6)^2 * 2`, ..., i.e., `h[n] = 2 * (0.6)^n * u[n]`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 232 Unit 2: eee232-dtft-dft-frequency-analysis (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "question_text": (
            "Every Discrete-Time Fourier Transform `X(e^(j*omega))` is continuous and periodic "
            "in normalized angular frequency `omega` with fundamental period:"
        ),
        "code_snippet": "X(e^(j*omega)) = sum_{n=-inf}^{+inf} x[n] * e^(-j * omega * n)",
        "option_a": "pi / 2 radians/sample",
        "option_b": "2*pi radians/sample",
        "option_c": "1 radian/sample",
        "option_d": "DTFT spectra are never periodic",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Because `n` is an integer, `e^(-j * (omega + 2*pi) * n) = e^(-j * omega * n) * e^(-j * 2*pi * n) "
            "= e^(-j * omega * n)` for all `n`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "question_text": (
            "An analog signal has highest spectral component `f_max = 18 kHz`. What Nyquist "
            "sampling rate `f_s` prevents aliasing, and what apparent baseband frequency appears "
            "if a `14 kHz` sinusoid is sampled at `f_s = 20 kHz`?"
        ),
        "code_snippet": "Bandlimit f_max = 18 kHz;  test tone f_0 = 14 kHz at f_s = 20 kHz",
        "option_a": "f_s > 18 kHz; apparent frequency 14 kHz",
        "option_b": "f_s > 36 kHz; apparent frequency 4 kHz",
        "option_c": "f_s > 36 kHz; apparent aliased frequency |20 - 14| = 6 kHz",
        "option_d": "f_s > 72 kHz; apparent frequency 10 kHz",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Nyquist requires `f_s > 2 * f_max = 36 kHz`; at `f_s = 20 kHz` (`f_Nyquist = 10 kHz`), "
            "`14 kHz` folds into `[-10, 10] kHz` at `|14 - 20| = 6 kHz`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "question_text": (
            "Compute the `4-point DFT` `X[k]` (`k = 0, 1, 2, 3`) of the sequence `x = [1, 2, 1, 0]`."
        ),
        "code_snippet": "X[k] = sum_{n=0}^{3} x[n] * e^(-j * (pi / 2) * k * n),   x = [1, 2, 1, 0]",
        "option_a": "[4, 0, -2j, +2j]",
        "option_b": "[4, +2j, 0, -2j]",
        "option_c": "[4, 2, 0, 2]",
        "option_d": "[4, -2j, 0, +2j]",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`X[0] = 4`; `X[1] = 1 + 2(-j) + 1(-1) + 0 = -2j`; `X[2] = 1 - 2 + 1 - 0 = 0`; "
            "`X[3] = X^*[1] = +2j`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "question_text": (
            "Vibration data sampled at `f_s = 8000 Hz` is transformed with an `N = 1000`-point "
            "DFT. What is the bin spacing `Delta_f` and which analog frequency maps to bin `k = 25`?"
        ),
        "code_snippet": "f_s = 8000 Hz,  N = 1000,  k = 25",
        "option_a": "Delta_f = 8 Hz/bin, so k = 25 corresponds to 200 Hz",
        "option_b": "Delta_f = 0.125 Hz/bin, so k = 25 corresponds to 3.125 Hz",
        "option_c": "Delta_f = 4 Hz/bin, so k = 25 corresponds to 100 Hz",
        "option_d": "Delta_f = 16 Hz/bin, so k = 25 corresponds to 400 Hz",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`Delta_f = f_s / N = 8000 / 1000 = 8 Hz/bin`, placing bin `k = 25` at `25 * 8 = 200 Hz`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "question_text": (
            "To compute the exact linear convolution of a length-`60` signal `x[n]` with a "
            "length-`45` FIR filter `h[n]` via `IDFT(DFT(x) * DFT(h))` without circular wrap-around, "
            "what minimum DFT length `N` is required?"
        ),
        "code_snippet": "len(x) = L = 60,   len(h) = M = 45",
        "option_a": "N >= 60",
        "option_b": "N >= L + M - 1 = 104 (commonly padded to N = 128 for Radix-2 FFT)",
        "option_c": "N >= 15",
        "option_d": "N >= 60 * 45 = 2700",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Linear convolution spans `L + M - 1 = 104` samples; zero-padding both sequences to "
            "`N >= 104` prevents circular convolution from aliasing tail samples onto initial samples."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee232-dtft-dft-frequency-analysis",
        "question_text": (
            "At `N = 1024` (`2^10`), compare direct DFT evaluation (`N^2` complex multiplications) "
            "with Cooley-Tukey Radix-2 FFT (`(N / 2) * log2(N)` complex multiplications)."
        ),
        "code_snippet": "N = 1024 = 2^10",
        "option_a": "10,240 FFT multiplications vs 1,048,576 direct (~102.4x reduction)",
        "option_b": "1,024 FFT multiplications vs 10,240 direct (10x reduction)",
        "option_c": "5,120 FFT butterfly multiplications vs 1,048,576 direct (~204.8x reduction)",
        "option_d": "512,000 FFT multiplications vs 1,048,576 direct (~2x reduction)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`(1024 / 2) * log2(1024) = 512 * 10 = 5,120` versus `1024^2 = 1,048,576`, a `204.8x` "
            "computational speedup."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 232 Unit 3: eee232-z-transform-digital-filters (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "question_text": (
            "What is the bilateral Z-transform `X(z)` and Region of Convergence (`ROC`) of the "
            "right-sided sequence `x[n] = a^n * u[n]`?"
        ),
        "code_snippet": "x[n] = a^n * u[n]",
        "option_a": "X(z) = 1 / (1 + a * z^(-1)),  ROC: |z| < |a|",
        "option_b": "X(z) = z / (z - a),  ROC: |z| < |a|",
        "option_c": "X(z) = 1 / (1 - a * z^(-1)) = z / (z - a),  ROC: |z| > |a|",
        "option_d": "X(z) = 1 / (z - a),  ROC: all z != 0",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Geometric series `sum_{n=0}^{inf} (a * z^(-1))^n` converges iff `|a * z^(-1)| < 1`, "
            "i.e., `|z| > |a|`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "question_text": (
            "For a causal discrete-time LTI system with rational transfer function `H(z)`, "
            "what necessary and sufficient condition on its poles guarantees BIBO stability?"
        ),
        "code_snippet": None,
        "option_a": "All poles lie in the open left half-plane `Re(z) < 0`",
        "option_b": "All poles lie strictly outside the unit circle `|p_k| > 1`",
        "option_c": "All zeros lie strictly inside the unit circle `|z_k| < 1`",
        "option_d": "All poles lie strictly inside the unit circle (`|p_k| < 1`), so the exterior ROC contains `|z| = 1`",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Causality makes the ROC the exterior of the outermost pole (`|z| > max|p_k|`), and "
            "BIBO stability requires the ROC to include the unit circle `|z| = 1`, hence `max|p_k| < 1`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "question_text": (
            "Determine `H(z) = Y(z) / X(z)`, pole locations, and stability of the causal LTI "
            "filter `y[n] - 0.7 * y[n - 1] + 0.1 * y[n - 2] = x[n] - x[n - 1]`."
        ),
        "code_snippet": "y[n] - 0.7 y[n - 1] + 0.1 y[n - 2] = x[n] - x[n - 1]",
        "option_a": (
            "`H(z) = z(z - 1) / ((z - 0.5)(z - 0.2))`, BIBO stable with poles at `0.2, 0.5` and "
            "a DC-blocking zero at `z = 1`"
        ),
        "option_b": "`H(z) = (z - 1) / ((z + 0.5)(z + 0.2))`, unstable",
        "option_c": "`H(z) = z^2 / ((z - 0.7)(z - 0.1))`, BIBO stable",
        "option_d": "`H(z) = (z - 1) / ((z - 2)(z - 5))`, BIBO unstable",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`(1 - 0.7 z^(-1) + 0.1 z^(-2)) = (z^2 - 0.7z + 0.1)/z^2 = (z - 0.5)(z - 0.2)/z^2`; "
            "both poles lie inside `|z| < 1`, and `z = 1` (`omega = 0`) nulls DC."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "question_text": (
            "Why are non-recursive Finite Impulse Response (`FIR`) digital filters inherently "
            "BIBO stable and prized in phase-sensitive applications?"
        ),
        "code_snippet": "y[n] = sum_{k=0}^{M} b_k * x[n - k]",
        "option_a": "Because FIR filters always use fewer multiplications than IIR filters for sharp cutoffs",
        "option_b": (
            "Their transfer function has poles only at `z = 0` (always BIBO stable for finite taps), "
            "and symmetric coefficients `b_k = b_{M - k}` achieve exact linear phase (constant group delay)"
        ),
        "option_c": "Because FIR filters rely on unstable feedback poles to sharpen roll-off",
        "option_d": "Because FIR filters have zero group delay even when causal",
        "correct_option": AnswerOption.B,
        "explanation": (
            "With finite `M`, `sum |b_k| < infinity` unconditionally, and tap symmetry prevents "
            "phase distortion across passband frequencies."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "question_text": (
            "Algebraic expression `X(z) = z / (z - 2)` admits two distinct bilateral inverse "
            "Z-transforms depending on its ROC. Compare `ROC_1: |z| > 2` versus `ROC_2: |z| < 2`."
        ),
        "code_snippet": "X(z) = z / (z - 2) = 1 / (1 - 2 * z^(-1))",
        "option_a": (
            "`|z| > 2` yields causal unstable `x_1[n] = 2^n u[n]`, whereas `|z| < 2` (which "
            "contains `|z| = 1`) yields anti-causal BIBO-stable `x_2[n] = -(2^n) u[-n - 1]`"
        ),
        "option_b": "Both ROCs produce the exact same time-domain sequence `2^n u[n]`",
        "option_c": "`|z| > 2` is BIBO stable while `|z| < 2` is BIBO unstable",
        "option_d": "Neither ROC possesses a valid Fourier transform",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Without specifying the ROC, `X(z)` is ambiguous: `|z| < 2` includes the unit circle "
            "`|z| = 1`, giving a bounded left-sided sequence whose DTFT converges."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee232-z-transform-digital-filters",
        "question_text": (
            "Evaluate the DC gain (`omega = 0`, `z = 1`) and Nyquist-frequency gain (`omega = pi`, "
            "`z = -1`) of the 3-tap FIR filter `y[n] = 0.25 * x[n] + 0.50 * x[n - 1] + 0.25 * x[n - 2]`."
        ),
        "code_snippet": "H(z) = 0.25 + 0.50 * z^(-1) + 0.25 * z^(-2)",
        "option_a": "High-pass filter: DC gain 0.0 and Nyquist gain 1.0",
        "option_b": "All-pass filter: DC gain 1.0 and Nyquist gain 1.0",
        "option_c": "Band-pass filter: DC gain 0.0 and Nyquist gain 0.0",
        "option_d": "Low-pass smoothing filter: DC gain 1.0 and Nyquist gain 0.0",
        "correct_option": AnswerOption.D,
        "explanation": (
            "At `z = 1`, `H(1) = 0.25 + 0.50 + 0.25 = 1.0`; at `z = -1`, `H(-1) = 0.25 - 0.50 + 0.25 = 0.0` "
            "(double zero at `z = -1`, attenuating high frequencies)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
