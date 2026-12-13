"""Doğuş University Computer Engineering (COME) curriculum expansion catalog.

Adds 6 DAG-connected Computer Engineering core topics (display_order 19..24),
42 curated EN/TR resources (7 per topic across VIDEO, ARTICLE, EXERCISE),
and 36 multiple-choice assessment questions (6 per topic across BEGINNER/INTERMEDIATE/ADVANCED)
aligned with Doğuş University's COME undergraduate curriculum:
  - COME 211: Discrete Computational Structures
  - COME 207: Object-Oriented Programming & Design
  - COME 218: Data Structures & Algorithms
  - COME 226: Computer Organization & Architecture
  - COME 361: Operating Systems
  - COME Software Engineering & Testing
"""

from __future__ import annotations

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage

DOGUS_COME_TOPICS_DATA: list[dict] = [
    {
        "slug": "come-discrete-structures",
        "name": "COME 211: Discrete Computational Structures",
        "description": (
            "Propositional and predicate logic, truth tables, proof by mathematical induction, "
            "sets, equivalence relations, combinatorics, pigeonhole principle, and graph theory basics."
        ),
        "display_order": 19,
        "prereqs": [],
    },
    {
        "slug": "come-oop-design",
        "name": "COME 207: Object-Oriented Programming & Design",
        "description": (
            "Encapsulation, constructors, inheritance vs composition, runtime polymorphism, "
            "abstract classes/interfaces, SOLID design principles, generics, and exception safety."
        ),
        "display_order": 20,
        "prereqs": ["functions", "data-structures"],
    },
    {
        "slug": "come-algorithms-dsa",
        "name": "COME 218: Data Structures & Algorithms",
        "description": (
            "Asymptotic Big-O/Master Theorem analysis, linked lists, stacks/queues, binary search trees, "
            "heaps, hash tables, BFS/DFS graph traversal, Dijkstra shortest paths, and merge/quicksort."
        ),
        "display_order": 21,
        "prereqs": ["data-structures", "come-discrete-structures"],
    },
    {
        "slug": "come-computer-architecture",
        "name": "COME 226: Computer Organization & Architecture",
        "description": (
            "Boolean algebra and Karnaugh maps, combinational/sequential logic, two's complement arithmetic, "
            "RISC-V/MIPS ISA, 5-stage CPU pipeline hazards, and direct-mapped/set-associative cache memory."
        ),
        "display_order": 22,
        "prereqs": ["come-discrete-structures"],
    },
    {
        "slug": "come-operating-systems",
        "name": "COME 361: Operating Systems",
        "description": (
            "Kernel vs user mode, processes and POSIX threads, CPU scheduling (RR, SJF, MLFQ), "
            "mutex/semaphore synchronization, deadlock Coffman conditions, virtual memory paging, and inodes."
        ),
        "display_order": 23,
        "prereqs": ["come-computer-architecture", "git-linux-cli"],
    },
    {
        "slug": "come-software-engineering",
        "name": "COME Software Engineering & Testing",
        "description": (
            "SDLC models (Agile/Scrum), requirements engineering (RAD/FR/NFR), UML class & sequence diagrams, "
            "unit/integration test pyramids, mocking, refactoring, and automated CI/CD release workflows."
        ),
        "display_order": 24,
        "prereqs": ["come-oop-design", "sql-relational"],
    },
]


def _make_come_resources(
    topic_slug: str,
    specs: list[tuple[str, str, ContentType, DifficultyLevel, SupportedLanguage, int]],
) -> list[dict]:
    return [
        {
            "topic_slug": topic_slug,
            "title": title,
            "description": desc,
            "external_url": f"https://learnpath.example.org/catalog/{topic_slug}/res-{idx:02d}",
            "content_type": ctype,
            "difficulty": diff,
            "language": lang,
            "estimated_minutes": mins,
        }
        for idx, (title, desc, ctype, diff, lang, mins) in enumerate(specs, start=1)
    ]


def build_dogus_come_resources() -> list[dict]:
    """Builds 42 curated resources (7 per COME topic: 5 EN + 2 TR across formats and levels)."""
    res: list[dict] = []

    # 19. come-discrete-structures (COME 211)
    res.extend(
        _make_come_resources(
            "come-discrete-structures",
            [
                (
                    "Propositional Logic, Truth Tables, and Logical Equivalence",
                    "Beginner visual lesson on implication (`p -> q`), contrapositive, De Morgan's laws, and predicate quantifiers for COME 211.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Mathematical Induction & Recurrence Proof Patterns",
                    "Step-by-step discrete mathematics guide covering base cases, inductive hypotheses, strong induction, and structural induction.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "Combinatorics, Sets & Relations Practice Workbench",
                    "Interactive drills on permutations, combinations, reflexive/symmetric/transitive relations, and equivalence classes.",
                    ContentType.EXERCISE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    20,
                ),
                (
                    "Graph Theory Foundations: Eulerian Paths, Trees & Handshaking Lemma",
                    "Intermediate engineering article proving vertex degree sums (`2|E|`), bipartite 2-coloring, and spanning tree edge counts (`|V| - 1`).",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    21,
                ),
                (
                    "Proof & Pigeonhole Principle Challenge Lab",
                    "Advanced problem set proving asymptotic bounds, modular congruences, and pigeonhole invariants.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    25,
                ),
                (
                    "COME 211 Ayrık Yapılar: Önermeler Mantığı ve Tümevarım İspatları",
                    "Doğruluk tabloları, niceleyiciler (`∀`, `∃`), De Morgan kuralları ve matematiksel tümevarım yöntemlerini anlatan Türkçe ders videosu.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    19,
                ),
                (
                    "Kümeler, Bağıntılar ve Çizge Kuramı Uygulama Alıştırmaları",
                    "Denklik bağıntıları, kombinasyon ve el sıkışma önsavı üzerine Türkçe çözümlü pratik soruları.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    22,
                ),
            ],
        )
    )

    # 20. come-oop-design (COME 207)
    res.extend(
        _make_come_resources(
            "come-oop-design",
            [
                (
                    "Classes, Encapsulation, and Constructors in Object-Oriented Design",
                    "Beginner video introducing object state, private invariants, getter/setter discipline, and `this`/`self` binding for COME 207.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    17,
                ),
                (
                    "Inheritance vs Composition and Runtime Polymorphism Explained",
                    "Comprehensive OOP guide contrasting `is-a` inheritance with `has-a` composition, virtual dispatch, and abstract base interfaces.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    23,
                ),
                (
                    "Polymorphic Payment & Shape Hierarchy Coding Lab",
                    "Hands-on exercises refactoring `if/elif` type-switching into polymorphic method overrides and clean interfaces.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "SOLID Principles & Dependency Injection for Maintainable Services",
                    "Advanced software design article covering Single Responsibility, Open/Closed, Liskov Substitution, Interface Segregation, and DIP.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    25,
                ),
                (
                    "Generics, Templates & Exception-Safe Resource Management Lab",
                    "Advanced OOP drills implementing type-safe generic containers and RAII / context-manager cleanup guarantees.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    26,
                ),
                (
                    "COME 207 Nesne Yönelimli Programlama: Kalıtım ve Çok Biçimlilik",
                    "Sınıf tasarımı, kapsülleme, soyut sınıflar, arayüzler (interfaces) ve dinamik bağlamayı anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    20,
                ),
                (
                    "SOLID Tasarım İlkeleri ve Bileşim (Composition) Rehberi",
                    "Kalıtım yerine bileşim kullanımı ve sürdürülebilir nesne yönelimli mimari üzerine Türkçe makale.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    21,
                ),
            ],
        )
    )

    # 21. come-algorithms-dsa (COME 218)
    res.extend(
        _make_come_resources(
            "come-algorithms-dsa",
            [
                (
                    "Stacks, Queues, Linked Lists, and Asymptotic Big-O Notation",
                    "Visual walkthrough comparing contiguous array access vs pointer-based linked lists, LIFO stacks, and FIFO queues for COME 218.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    19,
                ),
                (
                    "Binary Search Trees, AVL Rotations, and Binary Heaps",
                    "Detailed data structures article covering BST traversals (inorder/preorder/postorder), `O(log n)` heapify, and priority queues.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "Graph Traversal Lab: BFS Shortest Hop vs DFS Cycle Detection",
                    "Interactive algorithm drills implementing adjacency-list BFS, topological DAG sort, and 3-color DFS cycle detection.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    26,
                ),
                (
                    "Divide-and-Conquer Sorting, Master Theorem & Dijkstra's Algorithm",
                    "Advanced algorithmic engineering article analyzing Merge Sort, Quicksort pivot partitioning, `T(n) = aT(n/b) + f(n)`, and Dijkstra.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    27,
                ),
                (
                    "Hash Collision Resolution & Dynamic Programming Optimization Lab",
                    "Advanced coding lab comparing separate chaining vs open addressing and converting recursive memoization to bottom-up DP.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    28,
                ),
                (
                    "COME 218 Veri Yapıları: Yığın, Kuyruk, Ağaçlar ve Büyük-O Analizi",
                    "Bağlı listeler, ikili arama ağaçları (BST), yığınlar (Heap) ve zaman karmaşıklığı hesabını anlatan Türkçe ders videosu.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    21,
                ),
                (
                    "BFS, DFS ve Dijkstra En Kısa Yol Algoritmaları Uygulama Seti",
                    "Çizge dolaşma, topolojik sıralama ve ağırlıklı en kısa yol problemleri üzerine Türkçe kodlama alıştırmaları.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    24,
                ),
            ],
        )
    )

    # 22. come-computer-architecture (COME 226)
    res.extend(
        _make_come_resources(
            "come-computer-architecture",
            [
                (
                    "Binary Arithmetic, Two's Complement, and Boolean Logic Gates",
                    "Beginner hardware video explaining NAND/XOR gates, half/full adders, sign extension, and two's complement overflow for COME 226.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Karnaugh Maps, Flip-Flops, and Finite State Machine Design",
                    "Structured digital logic article demonstrating SOP minimization with K-maps, D flip-flops, registers, and clocked FSMs.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "RISC-V / MIPS Assembly & Instruction Encoding Drills",
                    "Hands-on exercises decoding R-type/I-type instructions, load/store addressing, and branch offset calculation.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    23,
                ),
                (
                    "5-Stage CPU Pipelining, Hazards & Cache Memory Hierarchy",
                    "Advanced computer architecture guide analyzing structural/data/control hazards, forwarding, branch prediction, and tag/index/offset cache hits.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    26,
                ),
                (
                    "Cache Hit-Rate & Pipeline Stall Cycle Calculation Lab",
                    "Quantitative architecture lab computing AMAT (`Hit Time + Miss Rate * Miss Penalty`) and pipelined CPI speedups.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "COME 226 Bilgisayar Mimarisi: Sayısal Mantık, K-Haritası ve İkili Aritmetik",
                    "İkiye tümleyen gösterimi, mantık kapıları ve Karnaugh haritaları ile devre sadeleştirmeyi anlatan Türkçe eğitim videosu.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    19,
                ),
                (
                    "Boru Hattı (Pipeline) Tehlikeleri ve Önbellek (Cache) Hiyerarşisi",
                    "5 aşamalı işlemci boru hattında veri/kontrol tehlikeleri ve önbellek adres eşleme yöntemlerini açıklayan Türkçe makale.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.TR,
                    23,
                ),
            ],
        )
    )

    # 23. come-operating-systems (COME 361)
    res.extend(
        _make_come_resources(
            "come-operating-systems",
            [
                (
                    "OS Kernel Mode, System Calls, Processes vs Threads",
                    "Beginner systems video illustrating PCB context switches, user/kernel privilege rings, `fork()`/`exec()`, and shared-address threads for COME 361.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "CPU Scheduling Algorithms: FCFS, SJF, Round Robin & MLFQ",
                    "Comprehensive operating systems guide comparing turnaround time, response time, starvation, and quantum tuning.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    21,
                ),
                (
                    "Concurrency Lab: Mutexes, Semaphores & Producer-Consumer Deadlocks",
                    "Interactive synchronization drills spotting race conditions, implementing bounded buffers, and breaking Coffman deadlock conditions.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    25,
                ),
                (
                    "Virtual Memory Paging, TLB Lookups, and Page Replacement (LRU)",
                    "Advanced OS internals article explaining multi-level page tables, page faults, Belady's anomaly, and working-set thrashing.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    26,
                ),
                (
                    "Page Table Translation & Disk/Inode Structure Lab",
                    "Hands-on systems calculations mapping virtual addresses to physical frames and tracing Unix inode direct/indirect blocks.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "COME 361 İşletim Sistemleri: Süreçler, İş Parçacıkları ve CPU Zamanlama",
                    "Bağlam değiştirme (context switch), Round Robin zamanlama ve senkronizasyon temellerini anlatan Türkçe ders videosu.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    20,
                ),
                (
                    "Kilitlenme (Deadlock) Koşulları ve Sanal Bellek Sayfalama Alıştırmaları",
                    "Semafor kullanımı, Coffman kilitlenme koşulları ve LRU sayfa değiştirme hesaplamaları üzerine Türkçe pratik seti.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    22,
                ),
            ],
        )
    )

    # 24. come-software-engineering
    res.extend(
        _make_come_resources(
            "come-software-engineering",
            [
                (
                    "SDLC, Agile Scrum & Requirements Engineering (RAD / FR / NFR)",
                    "Beginner software engineering video explaining stakeholder elicitation, verifiable functional/nonfunctional requirements, and iterative sprints.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    16,
                ),
                (
                    "UML Class/Sequence Diagrams & Layered Web Architecture",
                    "Practical design guide mapping domain models to router-service-repository layers and clean REST API contracts.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    21,
                ),
                (
                    "Testing Pyramid Lab: Unit Tests, Mocking & Integration Suites",
                    "Hands-on quality-assurance exercises writing isolated `pytest` fixtures, boundary assertions, and regression tests.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "Code Review, Refactoring Smells, and Automated CI/CD Pipelines",
                    "Advanced engineering guide covering cyclomatic complexity, lint gates (`ruff`, `tsc`), schema migrations, and zero-downtime releases.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    23,
                ),
                (
                    "Architecture Trade-Off & Test Coverage Audit Challenge",
                    "Advanced scenario lab diagnosing tight coupling, flaky async tests, and missing idempotency guarantees.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "Yazılım Mühendisliği: Gereksinim Analizi (RAD), UML ve Çevik Süreçler",
                    "Fonksiyonel/fonksiyonel olmayan gereksinimler, kullanım senaryoları ve Scrum döngüsünü anlatan Türkçe ders videosu.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    18,
                ),
                (
                    "Otomatik Test Piramidi, Kod İnceleme ve CI/CD Kalite Kapıları",
                    "Birim testleri, entegrasyon testleri ve sürekli entegrasyon boru hatları üzerine Türkçe mühendislik makalesi.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    20,
                ),
            ],
        )
    )

    return res


DOGUS_COME_QUESTIONS_DATA: list[dict] = [
    # =========================================================================
    # 19. COME 211: DISCRETE COMPUTATIONAL STRUCTURES (6 questions)
    # =========================================================================
    {
        "topic_slug": "come-discrete-structures",
        "question_text": "Which logical expression is the **contrapositive** of the implication $p \\to q$ (and therefore always logically equivalent to $p \\to q$)?",
        "code_snippet": "Original implication:  p -> q   (\"If it rains, the ground is wet.\")",
        "option_a": "$q \\to p$",
        "option_b": "$\\neg p \\to \\neg q$",
        "option_c": "$\\neg q \\to \\neg p$",
        "option_d": "$p \\land \\neg q$",
        "correct_option": AnswerOption.C,
        "explanation": "An implication $p \\to q$ is logically equivalent to its contrapositive $\\neg q \\to \\neg p$ (e.g., \"If the ground is NOT wet, it did NOT rain\"), whereas the converse $q \\to p$ and inverse $\\neg p \\to \\neg q$ are NOT equivalent.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-discrete-structures",
        "question_text": "By De Morgan's Laws, what is the negation $\\neg(p \\land \\neg q)$ equivalent to?",
        "code_snippet": "Simplify:  !(p && !q)",
        "option_a": "$\\neg p \\land q$",
        "option_b": "$\\neg p \\lor q$",
        "option_c": "$p \\lor \\neg q$",
        "option_d": "$\\neg p \\lor \\neg q$",
        "correct_option": AnswerOption.B,
        "explanation": "Applying De Morgan's Law flips $\\land$ to $\\lor$ and negates each operand: $\\neg(p \\land \\neg q) \\equiv \\neg p \\lor \\neg(\\neg q) \\equiv \\neg p \\lor q$.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-discrete-structures",
        "question_text": "In an undirected simple graph $G = (V, E)$ with $|V| = 8$ vertices where every vertex has degree `3`, how many edges $|E|$ does $G$ have?",
        "code_snippet": "Handshaking Lemma: sum_{v in V} deg(v) = 2 * |E|",
        "option_a": "24",
        "option_b": "12",
        "option_c": "8",
        "option_d": "16",
        "correct_option": AnswerOption.B,
        "explanation": "By the Handshaking Lemma, the sum of all vertex degrees equals $2|E|$. Here $8 \\times 3 = 24 = 2|E|$, so $|E| = 12$.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-discrete-structures",
        "question_text": "A binary relation $R$ on a non-empty set $A$ is an **equivalence relation** if and only if $R$ satisfies which three properties?",
        "code_snippet": "Example: a == b (mod m) on integers Z",
        "option_a": "Reflexive, Antisymmetric, and Transitive",
        "option_b": "Reflexive, Symmetric, and Transitive",
        "option_c": "Irreflexive, Symmetric, and Transitive",
        "option_d": "Injective, Surjective, and Bijective",
        "correct_option": AnswerOption.B,
        "explanation": "An equivalence relation partitions a set into disjoint equivalence classes and requires reflexivity ($aRa$), symmetry ($aRb \\implies bRa$), and transitivity ($aRb \\land bRc \\implies aRc$). (Reflexive + antisymmetric + transitive defines a partial order.)",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-discrete-structures",
        "question_text": "What is the negation of the quantified predicate statement $\\forall x \\in D,\\; (P(x) \\to Q(x))$?",
        "code_snippet": "Negate:  !( forall x in D : (P(x) -> Q(x)) )",
        "option_a": "$\\forall x \\in D,\\; (\\neg P(x) \\to \\neg Q(x))$",
        "option_b": "$\\exists x \\in D,\\; (P(x) \\land \\neg Q(x))$",
        "option_c": "$\\exists x \\in D,\\; (\\neg P(x) \\lor Q(x))$",
        "option_d": "$\\forall x \\in D,\\; (P(x) \\land \\neg Q(x))$",
        "correct_option": AnswerOption.B,
        "explanation": "Negating $\\forall x$ turns it into $\\exists x$, and the negation of an implication $P(x) \\to Q(x)$ (which is $\\neg P(x) \\lor Q(x)$) is $P(x) \\land \\neg Q(x)$: a single counterexample where $P(x)$ holds and $Q(x)$ fails.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come-discrete-structures",
        "question_text": "Using the Pigeonhole Principle, if you distribute 37 distinct course files across 12 folders, what is the **minimum** number of files guaranteed to reside in the fullest folder?",
        "code_snippet": "n = 37 items, k = 12 containers -> ceil(n / k) = ?",
        "option_a": "3",
        "option_b": "4",
        "option_c": "5",
        "option_d": "12",
        "correct_option": AnswerOption.B,
        "explanation": "By the Generalized Pigeonhole Principle, at least one container must hold at least $\\lceil 37 / 12 \\rceil = \\lceil 3.083 \\rceil = 4$ files.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 20. COME 207: OBJECT-ORIENTED PROGRAMMING & DESIGN (6 questions)
    # =========================================================================
    {
        "topic_slug": "come-oop-design",
        "question_text": "In Object-Oriented Programming, what is the primary purpose of **encapsulation** (making internal fields private and exposing validated methods)?",
        "code_snippet": "class BankAccount:\n    def __init__(self, balance: float):\n        self.__balance = max(0.0, balance)\n    def deposit(self, amount: float) -> None:\n        if amount > 0: self.__balance += amount",
        "option_a": "To force all subclasses to inherit every method body without changes",
        "option_b": "To hide internal representation details and protect object state invariants from invalid external mutation",
        "option_c": "To eliminate the need for constructors",
        "option_d": "To compile code without type checking",
        "correct_option": AnswerOption.B,
        "explanation": "Encapsulation bundles data and behavior while restricting direct external field access so class invariants (such as non-negative balance) are enforced solely through public methods.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-oop-design",
        "question_text": "Which output is produced by runtime **polymorphism** (dynamic dispatch) in the class hierarchy below?",
        "code_snippet": "class Notifier:\n    def send(self): return 'generic'\n\nclass EmailNotifier(Notifier):\n    def send(self): return 'email'\n\nitems = [Notifier(), EmailNotifier()]\nprint([x.send() for x in items])",
        "option_a": "`['generic', 'generic']`",
        "option_b": "`['generic', 'email']`",
        "option_c": "`['email', 'email']`",
        "option_d": "Raises `TypeError` because `items` mixes base and derived classes",
        "correct_option": AnswerOption.B,
        "explanation": "With runtime polymorphism, invoking `x.send()` dispatches dynamically to the concrete runtime class (`Notifier.send` for index 0, overridden `EmailNotifier.send` for index 1).",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-oop-design",
        "question_text": "Why do OOP design guidelines often recommend **preferring composition over inheritance** (`Engine` field inside `Car` rather than `Car extends Engine`)?",
        "code_snippet": "class Car:\n    def __init__(self, engine: Engine):\n        self._engine = engine  # has-a composition",
        "option_a": "Inheritance cannot reuse methods in Python or Java",
        "option_b": "Composition models `has-a` relationships cleanly without exposing parent internals or locking the subclass into a rigid compile-time hierarchy",
        "option_c": "Composition automatically converts classes into global functions",
        "option_d": "Composition forbids polymorphism via interfaces",
        "correct_option": AnswerOption.B,
        "explanation": "Inheritance creates tight coupling between superclass and subclass (`fragile base class` problem) and should be reserved for true `is-a` relationships; composition allows swapping dependencies cleanly at runtime.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-oop-design",
        "question_text": "Which **SOLID** principle is violated if a `ReportService` directly instantiates a concrete `MySQLConnection` inside `generate()` instead of depending on a `DatabasePort` interface?",
        "code_snippet": "class ReportService:\n    def generate(self):\n        db = MySQLConnection()  # hardcoded concrete dependency",
        "option_a": "Dependency Inversion Principle (`DIP`)",
        "option_b": "Liskov Substitution Principle (`LSP`)",
        "option_c": "Interface Segregation Principle (`ISP`)",
        "option_d": "Single Inheritance Principle",
        "correct_option": AnswerOption.A,
        "explanation": "The Dependency Inversion Principle (`D` in SOLID) states that high-level policy modules (`ReportService`) should depend on abstractions/interfaces rather than concrete low-level implementations.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-oop-design",
        "question_text": "A classic violation of the **Liskov Substitution Principle (LSP)** occurs when `Square` inherits from `Rectangle` (`set_width` & `set_height` independently). Why?",
        "code_snippet": "def resize_and_check(rect: Rectangle):\n    rect.set_width(5)\n    rect.set_height(4)\n    assert rect.area() == 20  # Fails if rect is a Square -> 16!",
        "option_a": "Because `Square` cannot compute `width * height`",
        "option_b": "Because `Square` strengthens preconditions/breaks the postcondition that changing height leaves width independent, breaking callers expecting any `Rectangle`",
        "option_c": "Because rectangles cannot have equal width and height",
        "option_d": "Because Python forbids overriding setter methods",
        "correct_option": AnswerOption.B,
        "explanation": "LSP requires any subtype `S` to be safely substitutable wherever base type `T` is expected without violating `T`'s behavioral contract; mutating height on a `Square` unexpectedly mutates width too.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come-oop-design",
        "question_text": "In C++/Java-style OOP (`COME 207`), why must a polymorphic base class declare its destructor `virtual` when deleting derived objects via a base pointer (`Base* p = new Derived(); delete p;`)?",
        "code_snippet": "// C++\nclass Base {\npublic:\n    virtual ~Base() = default;\n};",
        "option_a": "To allow `Base` to be instantiated without constructors",
        "option_b": "So `delete p` dynamically dispatches to `~Derived()` before `~Base()`, preventing resource leaks and undefined behavior",
        "option_c": "To make all member variables `static`",
        "option_d": "To disable exception handling inside constructors",
        "correct_option": AnswerOption.B,
        "explanation": "Without a `virtual` destructor on `Base`, `delete base_ptr` invokes only `~Base()` (or triggers undefined behavior in C++), skipping `~Derived()` cleanup.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 21. COME 218: DATA STRUCTURES & ALGORITHMS (6 questions)
    # =========================================================================
    {
        "topic_slug": "come-algorithms-dsa",
        "question_text": "Which tree traversal of a valid Binary Search Tree (`BST`) visits node keys in **strictly sorted ascending order**?",
        "code_snippet": "     8\n    / \\\n   3   10\n  / \\\n 1   6",
        "option_a": "Pre-order (`Root -> Left -> Right`)",
        "option_b": "In-order (`Left -> Root -> Right`)",
        "option_c": "Post-order (`Left -> Right -> Root`)",
        "option_d": "Level-order (`BFS`)",
        "correct_option": AnswerOption.B,
        "explanation": "Because every key in the left subtree is smaller than the root and every key in the right subtree is larger, an In-order traversal (`1, 3, 6, 8, 10`) yields sorted ascending order.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-algorithms-dsa",
        "question_text": "Which data structure uses **FIFO** (First-In, First-Out) ordering and directly drives Breadth-First Search (`BFS`) level-by-level graph traversal?",
        "code_snippet": "# Push neighbors of current vertex, pop oldest frontier vertex next",
        "option_a": "Stack",
        "option_b": "Queue",
        "option_c": "Binary Max-Heap",
        "option_d": "Hash Set",
        "correct_option": AnswerOption.B,
        "explanation": "BFS discovers vertices at distance $d$ before distance $d+1$ by enqueuing newly visited neighbors at the tail of a FIFO Queue and dequeuing from the front.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-algorithms-dsa",
        "question_text": "What are the worst-case time complexities of **Merge Sort** vs standard **Quicksort** (with naive last-element pivot on already-sorted input)?",
        "code_snippet": "Input size n, already sorted [1, 2, 3, ..., n]",
        "option_a": "Merge Sort $O(n \\log n)$; naive Quicksort $O(n^2)$",
        "option_b": "Merge Sort $O(n^2)$; naive Quicksort $O(n \\log n)$",
        "option_c": "Both are guaranteed $O(n \\log n)$",
        "option_d": "Both degrade to $O(n^2)$",
        "correct_option": AnswerOption.A,
        "explanation": "Merge Sort always splits the array in half ($O(n \\log n)$ worst-case, using $O(n)$ auxiliary space). Naive deterministic Quicksort on sorted input picks extreme pivots, producing unbalanced partitions of size $n-1$ and $0$ ($O(n^2)$).",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-algorithms-dsa",
        "question_text": "In a binary **min-heap** stored in a 0-indexed array `h`, what is the worst-case time complexity to insert a new key (`heappush`) and read the minimum key (`h[0]`)?",
        "code_snippet": "heapq.heappush(h, val)   # vs   min_val = h[0]",
        "option_a": "Insert $O(1)$, Peek min $O(\\log n)$",
        "option_b": "Insert $O(\\log n)$, Peek min $O(1)$",
        "option_c": "Insert $O(n)$, Peek min $O(1)$",
        "option_d": "Both are $O(n \\log n)$",
        "correct_option": AnswerOption.B,
        "explanation": "The minimum element sits at index `0` ($O(1)$ peek). Inserting appends at the end and sifts up at most the heap height $\\lfloor \\log_2 n \\rfloor$ swaps ($O(\\log n)$).",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-algorithms-dsa",
        "question_text": "Using the **Master Theorem**, what is the asymptotic solution to the divide-and-conquer recurrence $T(n) = 2T(n/2) + n$?",
        "code_snippet": "a = 2, b = 2, f(n) = n  ->  compare f(n) vs n^(log_b(a))",
        "option_a": "$\\Theta(n)$",
        "option_b": "$\\Theta(n \\log n)$",
        "option_c": "$\\Theta(n^2)$",
        "option_d": "$\\Theta(\\log n)$",
        "correct_option": AnswerOption.B,
        "explanation": "Here $n^{\\log_b a} = n^{\\log_2 2} = n^1 = n$. Since $f(n) = \\Theta(n^{\\log_b a})$ (Master Theorem Case 2), $T(n) = \\Theta(n \\log n)$.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come-algorithms-dsa",
        "question_text": "Why can **Dijkstra's shortest-path algorithm** produce an incorrect distance when a graph contains **negative-weight edges**?",
        "code_snippet": "A --(5)--> B --(-4)--> C   (from A, direct A --(2)--> C)",
        "option_a": "Dijkstra assumes once a vertex `u` is popped as minimum, no future path through unvisited vertices can produce a shorter distance to `u`",
        "option_b": "Priority queues cannot store negative integers",
        "option_c": "Adjacency lists only support positive weights",
        "option_d": "Negative edges always create an infinite loop in BFS",
        "correct_option": AnswerOption.A,
        "explanation": "Dijkstra greedily finalizes the minimum-distance vertex assuming path costs are monotonically non-decreasing; a later negative edge can lower an already-finalized path (use Bellman-Ford instead).",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 22. COME 226: COMPUTER ORGANIZATION & ARCHITECTURE (6 questions)
    # =========================================================================
    {
        "topic_slug": "come-computer-architecture",
        "question_text": "What is the **8-bit two's complement** representation of the signed decimal integer `-18`?",
        "code_snippet": "+18 in 8-bit binary = 0001_0010",
        "option_a": "`1001_0010`",
        "option_b": "`1110_1101`",
        "option_c": "`1110_1110`",
        "option_d": "`0001_0010`",
        "correct_option": AnswerOption.C,
        "explanation": "Invert all bits of `0001_0010` -> `1110_1101` (one's complement), then add `1` -> `1110_1110` (`-128 + 64 + 32 + 8 + 4 + 2 = -18`).",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-computer-architecture",
        "question_text": "In digital logic (`COME 226`), which boolean expression accurately describes a **2-input XOR** gate ($A \\oplus B$)?",
        "code_snippet": "A=0,B=0 -> 0 | A=0,B=1 -> 1 | A=1,B=0 -> 1 | A=1,B=1 -> 0",
        "option_a": "$A \\cdot B + \\overline{A} \\cdot \\overline{B}$",
        "option_b": "$A \\cdot \\overline{B} + \\overline{A} \\cdot B$",
        "option_c": "$\\overline{A + B}$",
        "option_d": "$A + B$",
        "correct_option": AnswerOption.B,
        "explanation": "XOR outputs `1` strictly when inputs differ: either $A=1, B=0$ ($A\\overline{B}$) or $A=0, B=1$ ($\\overline{A}B$).",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-computer-architecture",
        "question_text": "What is the primary distinction between **combinational** logic circuits (e.g., MUX, Adder) and **sequential** logic circuits (e.g., D Flip-Flop, Register)?",
        "code_snippet": "Combinational: y = f(x)   vs   Sequential: Q_next = f(x, Q_curr, clk)",
        "option_a": "Combinational circuits use clock signals while sequential circuits do not",
        "option_b": "Combinational outputs depend ONLY on current inputs, whereas sequential circuits store state/memory synchronized by a clock",
        "option_c": "Sequential circuits cannot contain AND/OR gates",
        "option_d": "Combinational circuits are slower than main DRAM",
        "correct_option": AnswerOption.B,
        "explanation": "Combinational logic is memoryless ($y = f(\\text{inputs})$), whereas sequential circuits contain feedback storage elements (latches/flip-flops) whose state transitions on clock edges.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-computer-architecture",
        "question_text": "In a classic 5-stage RISC pipeline (`IF -> ID -> EX -> MEM -> WB`), why is a **Load-Use Data Hazard** (`LW x1, 0(x2)` immediately followed by `ADD x3, x1, x4`) impossible to resolve with forwarding alone without a 1-cycle stall?",
        "code_snippet": "Cycle:  1   2   3   4   5\nLW:    IF  ID  EX  MEM WB   (data ready after MEM!)\nADD:       IF  ID  EX  ...  (needs x1 at start of EX!)",
        "option_a": "`LW` produces the loaded value at the end of the `MEM` stage (cycle 4), but the immediately following `ADD` needs it at the start of `EX` (cycle 4)",
        "option_b": "`ADD` cannot read registers during `ID`",
        "option_c": "Forwarding paths do not exist from `MEM` to `EX`",
        "option_d": "Register `x1` is read-only",
        "correct_option": AnswerOption.A,
        "explanation": "Because memory data only emerges at the end of `MEM` while the next instruction's `EX` stage starts at that same cycle boundary, hardware inserts 1 bubble/stall cycle and then forwards `MEM -> EX`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-computer-architecture",
        "question_text": "A byte-addressable CPU uses 32-bit addresses and has a **64 KB direct-mapped cache** with **64-byte blocks**. How many bits are used for `Offset`, `Index`, and `Tag`?",
        "code_snippet": "Cache size = 64 KB = 2^16 B\nBlock size = 64 B  = 2^6 B\nAddress width = 32 bits",
        "option_a": "Tag = `16`, Index = `10`, Offset = `6`",
        "option_b": "Tag = `20`, Index = `6`, Offset = `6`",
        "option_c": "Tag = `18`, Index = `8`, Offset = `6`",
        "option_d": "Tag = `14`, Index = `12`, Offset = `6`",
        "correct_option": AnswerOption.A,
        "explanation": "Block size $2^6$ bytes gives `6` Offset bits. Number of cache lines = $2^{16} / 2^6 = 2^{10} = 1024$, giving `10` Index bits. Remaining Tag bits = $32 - 10 - 6 = 16$.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come-computer-architecture",
        "question_text": "Given a cache with a **95% hit rate**, **1 cycle hit time**, and **40 cycle miss penalty**, what is the Average Memory Access Time (`AMAT`)?",
        "code_snippet": "AMAT = Hit_Time + (Miss_Rate * Miss_Penalty)",
        "option_a": "`2.0` cycles",
        "option_b": "`3.0` cycles",
        "option_c": "`39.0` cycles",
        "option_d": "`4.95` cycles",
        "correct_option": AnswerOption.B,
        "explanation": "With Miss Rate $= 1 - 0.95 = 0.05$, $\\text{AMAT} = 1 + (0.05 \\times 40) = 1 + 2.0 = 3.0$ cycles.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 23. COME 361: OPERATING SYSTEMS (6 questions)
    # =========================================================================
    {
        "topic_slug": "come-operating-systems",
        "question_text": "Why is switching between two **threads** of the same process much faster than switching between two separate **processes**?",
        "code_snippet": "Process A (Thread 1, Thread 2)  vs  Process B",
        "option_a": "Threads bypass the CPU scheduler completely",
        "option_b": "Threads of the same process share the same virtual address space (page tables/TLB) and open file descriptors, avoiding address-space teardown",
        "option_c": "Threads do not have their own stack or registers",
        "option_d": "Processes cannot execute on multi-core CPUs",
        "correct_option": AnswerOption.B,
        "explanation": "Each thread has its own stack, PC, and registers, but shares heap, code, and page tables with sibling threads—so switching avoids flushing the TLB and swapping CR3/page directories.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-operating-systems",
        "question_text": "In `COME 361`, why do interactive operating systems favor **Round Robin** or **MLFQ** scheduling over non-preemptive **First-Come First-Served (`FCFS`)**?",
        "code_snippet": "FCFS convoy effect: [CPU-bound 100ms] -> [Interactive I/O 2ms]",
        "option_a": "FCFS requires exponential burst prediction",
        "option_b": "Preemptive time-slicing prevents long CPU-bound jobs from starving short interactive tasks (avoiding the FCFS convoy effect and improving response time)",
        "option_c": "Round Robin always minimizes total turnaround time below SJF",
        "option_d": "FCFS cannot run on x86 hardware",
        "correct_option": AnswerOption.B,
        "explanation": "Non-preemptive FCFS suffers from the convoy effect when a long CPU burst holds the core while short interactive tasks wait; Round Robin / MLFQ bounds response latency via timer interrupts.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-operating-systems",
        "question_text": "Which four **Coffman conditions** must hold **simultaneously** for a resource deadlock to occur?",
        "code_snippet": "Thread 1 holds Mutex A, waits for Mutex B\nThread 2 holds Mutex B, waits for Mutex A",
        "option_a": "Mutual Exclusion, Hold and Wait, No Preemption, Circular Wait",
        "option_b": "Starvation, Context Switch, Paging, Thrashing",
        "option_c": "Mutual Exclusion, Preemption, Fairness, Atomicity",
        "option_d": "Busy Waiting, Spinlock, Priority Inversion, Reentrancy",
        "correct_option": AnswerOption.A,
        "explanation": "Deadlock requires all four Coffman conditions: (1) Mutual Exclusion, (2) Hold and Wait, (3) No Preemption, and (4) Circular Wait. Ordering lock acquisitions globally breaks Circular Wait.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-operating-systems",
        "question_text": "In the Producer-Consumer problem using counting semaphores `empty = N` and `full = 0` plus `mutex = 1`, what critical bug occurs if a producer calls `wait(mutex)` **BEFORE** `wait(empty)`?",
        "code_snippet": "// Buggy Producer:\nwait(mutex);\nwait(empty);  // Buffer is FULL (empty == 0)!",
        "option_a": "The buffer doubles in size automatically",
        "option_b": "Deadlock: if the buffer is full, the producer sleeps inside `wait(empty)` while still holding `mutex`, blocking any consumer from calling `wait(mutex)` to free a slot",
        "option_c": "A segmentation fault occurs in `mutex`",
        "option_d": "The consumer skips `wait(full)`",
        "correct_option": AnswerOption.B,
        "explanation": "Always acquire the resource-counting semaphore (`wait(empty)` / `wait(full)`) BEFORE locking `mutex`, otherwise a sleeping producer holding `mutex` prevents consumers from draining the buffer.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-operating-systems",
        "question_text": "A 32-bit virtual memory system uses **4 KB (`2^12` byte) pages**. What are the Page Number and Offset for virtual address `0x00003A14`?",
        "code_snippet": "Page size = 4 KB = 4096 B = 0x1000 (lowest 3 hex digits = 12 offset bits)",
        "option_a": "Page `0x00003`, Offset `0xA14`",
        "option_b": "Page `0x00003A`, Offset `0x14`",
        "option_c": "Page `0xA14`, Offset `0x00003`",
        "option_d": "Page `0x00004`, Offset `0xA14`",
        "correct_option": AnswerOption.A,
        "explanation": "With 4 KB ($2^{12}$) pages, the low 12 bits (3 hexadecimal digits) form the page offset (`0xA14`), and the upper bits form the virtual page number (`0x00003`).",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come-operating-systems",
        "question_text": "What causes **virtual memory thrashing** when too many active processes compete for limited physical RAM frames?",
        "code_snippet": "Total working sets > Available physical frames -> CPU utilization collapses",
        "option_a": "CPU clock frequency drops to 0 Hz",
        "option_b": "Processes constantly suffer page faults and spend nearly all time swapping pages to/from disk instead of executing useful instructions",
        "option_c": "The TLB caches too many pages",
        "option_d": "All semaphores become unlocked simultaneously",
        "correct_option": AnswerOption.B,
        "explanation": "When the sum of active working sets exceeds physical memory frames, every memory reference triggers page eviction and disk I/O, causing page-fault rate to spike and CPU utilization to plummet.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 24. COME SOFTWARE ENGINEERING & TESTING (6 questions)
    # =========================================================================
    {
        "topic_slug": "come-software-engineering",
        "question_text": "In Software Requirements Engineering (such as a `RAD`), which statement represents a **Nonfunctional Requirement (`NFR`)** rather than a Functional Requirement (`FR`)?",
        "code_snippet": "Classify requirement specs:\n1) 'Students can bookmark recommended resources.'\n2) 'Grading + recommendation response time must stay under 2.0 seconds at p95.'",
        "option_a": "Students can bookmark recommended resources",
        "option_b": "Grading and recommendation turnaround must stay under `2.0` seconds at p95 (`NFR-05`)",
        "option_c": "Admins can deactivate obsolete resources",
        "option_d": "Students can filter wrong answers on the review screen",
        "correct_option": AnswerOption.B,
        "explanation": "Functional requirements specify *what* behaviors/features the system performs, whereas nonfunctional requirements specify *quality attributes and constraints* such as latency, security, accessibility, and persistence.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-software-engineering",
        "question_text": "In the **Testing Pyramid**, why should a software project maintain many fast **unit tests**, fewer **integration tests**, and a focused set of **end-to-end UI tests**?",
        "code_snippet": "      /\\      E2E UI Tests (few, slow, broad)\n     /  \\     Integration Tests (API + DB)\n    /____\\    Unit Tests (many, <1ms, isolated)",
        "option_a": "Unit tests do not verify any code logic",
        "option_b": "Unit tests run in milliseconds and pinpoint exact failing functions, whereas heavy E2E suites are slower and more brittle at scale",
        "option_c": "Integration tests cannot use databases",
        "option_d": "E2E tests eliminate the need for type checking",
        "correct_option": AnswerOption.B,
        "explanation": "Balancing the pyramid gives rapid developer feedback from isolated unit tests while still verifying real database transactions/API contracts via integration tests and critical flows via E2E tests.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come-software-engineering",
        "question_text": "Why do production REST APIs design state-changing endpoints like `POST /assessments/submit` to be **idempotent** on a client-generated `attempt_id`?",
        "code_snippet": "User clicks Submit twice or retries after mobile network drop with same attempt_id",
        "option_a": "To force the client to create a brand-new row on every network retry",
        "option_b": "To guarantee duplicate clicks or network retries return the existing committed result without creating duplicate rows or corrupting scores",
        "option_c": "To bypass JWT authentication on retries",
        "option_d": "To cache responses inside `localStorage` indefinitely",
        "correct_option": AnswerOption.B,
        "explanation": "Idempotent submission (enforced via unique PK `attempt_id` and `IntegrityError` recovery) makes retries safe under double-clicks and transient network drops.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-software-engineering",
        "question_text": "In UML diagrams, what is the primary difference between a **Class Diagram** and a **Sequence Diagram**?",
        "code_snippet": "Static Structure (Classes, Attributes, Associations)\nvs\nDynamic Runtime Interactions (Lifelines & Chronological Messages)",
        "option_a": "A Class Diagram models static types and relationships; a Sequence Diagram models chronological message exchanges between objects for a scenario",
        "option_b": "A Sequence Diagram defines PostgreSQL table columns only",
        "option_c": "A Class Diagram shows runtime HTTP latency",
        "option_d": "They represent the exact same information",
        "correct_option": AnswerOption.A,
        "explanation": "Class diagrams are structural views of classes, fields, and inheritance/composition links, while sequence diagrams are behavioral views showing the time-ordered call flow of a specific use case.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come-software-engineering",
        "question_text": "Why should database schema changes in a team repository use ordered **migration scripts** (e.g., Alembic revisions) rather than ad-hoc `CREATE TABLE` / `ALTER TABLE` commands run manually on production?",
        "code_snippet": "alembic upgrade head  # Deterministic, version-controlled DDL history",
        "option_a": "Manual SQL commands cannot create indexes",
        "option_b": "Versioned migrations keep schema state reproducible, reviewable in Git, and consistent across local, CI, and production environments",
        "option_c": "Migrations automatically delete old rows",
        "option_d": "Alembic replaces PostgreSQL with SQLite",
        "correct_option": AnswerOption.B,
        "explanation": "Linear versioned migrations track exact schema history in code review and apply identical DDL transitions across developer machines, CI tests, and production deployments.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come-software-engineering",
        "question_text": "When automating CI quality gates before merging `develop` into `main`, which combination best prevents broken builds and silent regressions from reaching production?",
        "code_snippet": "# CI Pipeline\nruff check . && alembic upgrade head --sql && pytest -v && npm run build",
        "option_a": "Skipping tests and pushing directly to `main` for speed",
        "option_b": "Running static linting/typecheck (`ruff`, `tsc`), migration DDL verification, automated backend tests (`pytest`), and production bundle build on every PR",
        "option_c": "Only checking CSS formatting",
        "option_d": "Running unit tests with mocked assertions removed",
        "correct_option": AnswerOption.B,
        "explanation": "Combining static analysis, schema validation, behavioral automated tests, and production compilation on pull requests catches syntax, type, migration, and logic regressions before release.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
