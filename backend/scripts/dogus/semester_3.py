"""Semester 3 Doğuş University Computer Engineering curriculum seed data.

Covers the five Semester 3 technical compulsory courses in the `curYil=3146` plan:
  - COME 207 Advanced Object Oriented Programming (C++: classes/RAII, virtual polymorphism, templates/STL/exceptions)
  - COME 211 Discrete Computational Structures (logic & proofs, sets/relations/counting, graphs/trees/recurrences)
  - EEE 201 Electrical Circuits (KCL/KVL/nodal/mesh, Thevenin/Norton/superposition, RC/RL transients & AC phasors)
  - EEE 231 Digital Design (Mealy/Moore FSMs, registers/counters/memories, Verilog RTL & FPGA datapaths)
  - MATH 214 Differential Equations (first-order ODEs, second-order linear ODEs, Laplace transforms & linear systems)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 207: Advanced Object Oriented Programming (C++, 1311..1313) ---
    {
        "slug": "come207-cpp-classes-raii",
        "name": "COME 207: C++ Classes, Constructors, Destructors & RAII",
        "description": (
            "C++ class encapsulation, member initializer lists, const member functions, operator "
            "overloading, stack vs heap lifetimes, Rule of Three/Five, and RAII smart pointers."
        ),
        "display_order": 1311,
        "prereqs": ["come107-java-methods-arrays"],
    },
    {
        "slug": "come207-cpp-inheritance-polymorphism",
        "name": "COME 207: C++ Inheritance, Virtual Functions & Polymorphism",
        "description": (
            "Public/protected/private inheritance, constructor/destructor chaining, vtable dynamic "
            "dispatch, override/final, pure virtual abstract interfaces, virtual destructors, and slicing."
        ),
        "display_order": 1312,
        "prereqs": ["come207-cpp-classes-raii"],
    },
    {
        "slug": "come207-cpp-templates-stl-exceptions",
        "name": "COME 207: C++ Templates, STL Containers & Exception Safety",
        "description": (
            "Function and class templates, STL containers (vector, map, unordered_map), iterators "
            "and lambda algorithms, RAII stack unwinding, and strong/noexcept exception safety."
        ),
        "display_order": 1313,
        "prereqs": ["come207-cpp-inheritance-polymorphism"],
    },
    # --- COME 211: Discrete Computational Structures (1321..1323) ---
    {
        "slug": "come211-logic-proofs",
        "name": "COME 211: Propositional & Predicate Logic and Proof Techniques",
        "description": (
            "Truth tables, logical equivalences, quantifiers and De Morgan negations, rules of "
            "inference, direct/contrapositive/contradiction proofs, and weak/strong mathematical induction."
        ),
        "display_order": 1321,
        "prereqs": [],
    },
    {
        "slug": "come211-sets-relations-counting",
        "name": "COME 211: Sets, Relations, Functions & Combinatorial Counting",
        "description": (
            "Power sets, inclusion-exclusion, injective/surjective/bijective functions, equivalence "
            "relations and partial orders, permutations/combinations, stars-and-bars, and pigeonhole principle."
        ),
        "display_order": 1322,
        "prereqs": ["come211-logic-proofs"],
    },
    {
        "slug": "come211-graphs-trees-recurrences",
        "name": "COME 211: Graphs, Trees & Recurrence Relations",
        "description": (
            "Handshaking lemma, bipartite and planar graphs, Euler/Hamilton paths, spanning trees, "
            "characteristic-root linear recurrences, and Master-theorem divide-and-conquer recurrences."
        ),
        "display_order": 1323,
        "prereqs": ["come211-sets-relations-counting"],
    },
    # --- EEE 201: Electrical Circuits (1331..1333) ---
    {
        "slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "name": "EEE 201: KCL/KVL, Nodal Voltage & Mesh Current Analysis",
        "description": (
            "Passive sign convention, power absorption vs delivery, Kirchhoff's current and voltage "
            "laws, voltage/current dividers, systematic nodal/supernode analysis, and mesh/supermesh analysis."
        ),
        "display_order": 1331,
        "prereqs": ["phys102-potential-capacitance-dc"],
    },
    {
        "slug": "eee201-thevenin-norton-superposition",
        "name": "EEE 201: Superposition, Thevenin/Norton & Maximum Power",
        "description": (
            "Linearity and superposition, source transformations, Thevenin and Norton equivalents "
            "with independent and dependent sources, and maximum power transfer theorem."
        ),
        "display_order": 1332,
        "prereqs": ["eee201-ohm-kcl-kvl-nodal-mesh"],
    },
    {
        "slug": "eee201-rc-rl-transients-phasors",
        "name": "EEE 201: First-Order RC/RL Transients & AC Phasor Analysis",
        "description": (
            "Capacitor and inductor continuity laws, natural and step responses of RC/RL circuits, "
            "sinusoidal steady-state phasors, complex impedance, resonance, and AC real/apparent power."
        ),
        "display_order": 1333,
        "prereqs": ["eee201-thevenin-norton-superposition"],
    },
    # --- EEE 231: Digital Design (1341..1343) ---
    {
        "slug": "eee231-synchronous-sequential-fsms",
        "name": "EEE 231: Synchronous Sequential Analysis & Mealy/Moore FSMs",
        "description": (
            "Synchronous state-transition tables, Mealy vs Moore finite state machines, overlapping "
            "sequence detectors, binary vs one-hot state encoding, and unused-state recovery."
        ),
        "display_order": 1341,
        "prereqs": ["eee102-latches-flipflops"],
    },
    {
        "slug": "eee231-registers-counters-memories",
        "name": "EEE 231: Shift Registers, Synchronous Counters & ROM/SRAM/DRAM",
        "description": (
            "Universal shift registers, LFSRs, synchronous vs ripple modulo-N counters, tri-state "
            "buses, and ROM, 6T SRAM, and 1T1C DRAM memory array architectures."
        ),
        "display_order": 1342,
        "prereqs": ["eee231-synchronous-sequential-fsms"],
    },
    {
        "slug": "eee231-rtl-hdl-datapath-design",
        "name": "EEE 231: Verilog RTL, ALU/Datapath & FPGA Synthesis",
        "description": (
            "Synthesizable Verilog RTL, blocking vs non-blocking assignments, avoiding unintended "
            "latches, arithmetic/logic datapaths, and LUT/CLB-based FPGA implementation."
        ),
        "display_order": 1343,
        "prereqs": ["eee231-registers-counters-memories"],
    },
    # --- MATH 214: Differential Equations (1351..1353) ---
    {
        "slug": "math214-first-order-odes",
        "name": "MATH 214: Separable, Linear, Exact & Bernoulli First-Order ODEs",
        "description": (
            "Direction fields, autonomous equilibrium stability, separable equations, integrating "
            "factors for linear first-order ODEs, exact differentials, and Bernoulli substitutions."
        ),
        "display_order": 1351,
        "prereqs": ["math112-integration-techniques"],
    },
    {
        "slug": "math214-second-order-linear-odes",
        "name": "MATH 214: Second-Order Linear ODEs & Undetermined Coefficients",
        "description": (
            "Wronskian linear independence, characteristic roots (real, repeated, complex), damped "
            "oscillators, Cauchy-Euler equations, undetermined coefficients, and variation of parameters."
        ),
        "display_order": 1352,
        "prereqs": ["math214-first-order-odes"],
    },
    {
        "slug": "math214-laplace-systems",
        "name": "MATH 214: Laplace Transforms & Linear Differential Systems",
        "description": (
            "Laplace and inverse Laplace transforms, shifting theorems, Heaviside step and Dirac "
            "impulse IVPs, convolution, and eigenvalue phase-portrait solutions of x' = A x."
        ),
        "display_order": 1353,
        "prereqs": ["math214-second-order-linear-odes"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 207 Unit 1: come207-cpp-classes-raii (5 EN + 2 TR) ---
    {
        "topic_slug": "come207-cpp-classes-raii",
        "title": "The Cherno C++ Series: Constructors & Member Initialization",
        "description": (
            "Explains C++ object construction, why uninitialized primitive members hold indeterminate "
            "values, and initializer-list ordering."
        ),
        "external_url": "https://www.youtube.com/watch?v=FXhALMsHwEY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "title": "The Cherno C++ Series: Destructors & Deterministic Cleanup",
        "description": (
            "Shows how stack-allocated and heap-allocated C++ objects invoke destructors and "
            "prevent memory/handle leaks."
        ),
        "external_url": "https://www.youtube.com/watch?v=D8cWquReFqw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "title": "cppreference Reference: Resource Acquisition Is Initialization (RAII)",
        "description": (
            "Canonical C++ reference detailing scope-bound resource ownership, Rule of Five, "
            "and exception-safe cleanup."
        ),
        "external_url": "https://en.cppreference.com/w/cpp/language/raii",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "title": "cppreference Reference: `std::unique_ptr` Exclusive-Ownership Smart Pointer",
        "description": (
            "Documents `std::make_unique`, move-only ownership transfer, custom deleters, "
            "and zero-overhead RAII pointer semantics."
        ),
        "external_url": "https://en.cppreference.com/w/cpp/memory/unique_ptr",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "title": "C++ Insights Interactive Compiler Transformation Tool",
        "description": (
            "Paste C++ classes into the browser to inspect compiler-generated constructors, "
            "destructors, operator overloads, and RAII temporaries."
        ),
        "external_url": "https://cppinsights.io/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "title": "C++ ile Nesne Yönelimli Programlama: Yapılar (Structs) ve Sınıflara Giriş",
        "description": (
            "C++'ta sınıf ve yapı tanımlama, üye değişkenler ve kapsülleme temellerini "
            "örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=FN_UBNOpHoY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "title": "C++ ile OOP: Nesne Göstericileri (Pointers) ve Bellek Yönetimi",
        "description": (
            "C++ nesnelerinin göstericiler (`->`) üzerinden erişimini ve bellek yönetimini "
            "uygulamalı anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=AEnf5YGclXM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- COME 207 Unit 2: come207-cpp-inheritance-polymorphism (5 EN + 2 TR) ---
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "title": "The Cherno C++ Series: Virtual Functions, vtables & Runtime Polymorphism",
        "description": (
            "Illustrates how `virtual` and `override` enable dynamic dispatch through base "
            "pointers and references in C++."
        ),
        "external_url": "https://www.youtube.com/watch?v=oIV2KchSyGQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "title": "cppreference Reference: `virtual` Function Specifier & Dynamic Dispatch",
        "description": (
            "Covers virtual call resolution, covariant return types, virtual destructors, "
            "and behavior inside constructors/destructors."
        ),
        "external_url": "https://en.cppreference.com/w/cpp/language/virtual",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "title": "cppreference Reference: Abstract Classes & Pure Virtual (`= 0`) Interfaces",
        "description": (
            "Defines C++ abstract base classes, pure virtual functions, and interface-driven "
            "polymorphic hierarchies."
        ),
        "external_url": "https://en.cppreference.com/w/cpp/language/abstract_class",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "title": "MIT 6.096 Introduction to C++: OOP, Inheritance & Polymorphism Lecture Notes",
        "description": (
            "MIT OpenCourseWare C++ lecture notes covering inheritance hierarchies, object "
            "slicing pitfalls, and polymorphic memory ownership."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-096-introduction-to-c-january-iap-2011/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "title": "Compiler Explorer (Godbolt): Inspecting C++ vtables & Virtual Calls Live",
        "description": (
            "Interactive C++ compiler lab where you can write polymorphic hierarchies and "
            "inspect the emitted vtable layout and assembly instructions."
        ),
        "external_url": "https://godbolt.org/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "title": "C++ Nesne Yönelimli Programlama: Kalıtım (Inheritance) Tasarımı",
        "description": (
            "Taban ve türetilmiş sınıflar arasındaki erişim belirleyicilerini ve kalıtım "
            "felsefesini anlatan Türkçe C++ ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=SdrU8IaRVQI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "title": "C++ Nesne Yönelimli Programlama: İsim Gizleme (Name Hiding) ve Ezme (Overriding)",
        "description": (
            "Türetilmiş sınıflarda isim gizleme ile sanal fonksiyon ezme arasındaki kritik "
            "farkları inceleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=Th9UalIefRQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    # --- COME 207 Unit 3: come207-cpp-templates-stl-exceptions (5 EN + 2 TR) ---
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "title": "The Cherno C++ Series: Function and Class Templates",
        "description": (
            "Explains compile-time template instantiation, type and non-type template parameters, "
            "and avoiding code bloat in C++."
        ),
        "external_url": "https://www.youtube.com/watch?v=I-hZkUa9mIs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "title": "cppreference Reference: C++ Standard Containers Library (`vector`, `map`, `unordered_map`)",
        "description": (
            "Compares sequence, ordered associative, and hash-based STL containers alongside "
            "iterator invalidation and complexity guarantees."
        ),
        "external_url": "https://en.cppreference.com/w/cpp/container",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "title": "cppreference Reference: C++ Exceptions, Stack Unwinding & `noexcept`",
        "description": (
            "Details `try`/`catch` matching order, RAII destructor invocation during stack "
            "unwinding, and basic/strong/no-throw exception guarantees."
        ),
        "external_url": "https://en.cppreference.com/w/cpp/language/exceptions",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "title": "cppreference Reference: C++ `<algorithm>` Library & Lambda Predicates",
        "description": (
            "Reference guide to `std::sort`, `std::find_if`, `std::transform`, and iterator-range "
            "generic programming."
        ),
        "external_url": "https://en.cppreference.com/w/cpp/algorithm",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "title": "MIT 6.096 Introduction to C++: Templates, STL & Graph Problem Sets",
        "description": (
            "Hands-on MIT C++ programming assignments building templated data structures, "
            "STL container pipelines, and exception-safe classes."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-096-introduction-to-c-january-iap-2011/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "title": "C++ Standard Template Library (STL): Mimarisi ve Konteynerlere Giriş",
        "description": (
            "C++ şablon (template) mekanizması ile STL konteyner, iteratör ve algoritma "
            "üçlüsünü anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=wEbBE3YNbbE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "title": "C++ STL Bileşenleri: `vector`, `list`, `map` ve İteratör Kullanımı",
        "description": (
            "STL konteynerlerinin zaman karmaşıklıklarını ve iteratörlerle gezinmeyi "
            "örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=k0LaEWbOH50",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- COME 211 Unit 1: come211-logic-proofs (5 EN + 2 TR) ---
    {
        "topic_slug": "come211-logic-proofs",
        "title": "Dr. Trefor Bazett: Introduction to Mathematical Induction",
        "description": (
            "Step-by-step video deriving base cases, inductive hypotheses, and algebraic "
            "inductive steps for summation and divisibility theorems."
        ),
        "external_url": "https://www.youtube.com/watch?v=GdM_iA1Zek4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "title": "MIT 6.042J Mathematics for Computer Science: Chapter 1 — What Is a Proof?",
        "description": (
            "MIT textbook chapter covering propositions, predicates, direct proofs, contrapositive "
            "proofs, and proofs by contradiction."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "title": "MIT 6.042J Mathematics for Computer Science: Chapter 3 — Logical Formulas & Quantifiers",
        "description": (
            "Covers truth tables, De Morgan's laws, conjunctive/disjunctive normal forms, "
            "and nested universal/existential quantifiers."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session4/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "title": "MIT 6.042J Mathematics for Computer Science: Chapter 5 — Induction & Strong Induction",
        "description": (
            "Rigorous study session with in-class proof problems on ordinary induction, "
            "strong induction, and state-machine invariants."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session8/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "title": "Discrete Mathematics Open Textbook (DMOI 4e): Logic, Proofs & Induction",
        "description": (
            "Interactive open-access textbook with embedded self-check exercises on "
            "implications, converses, contrapositives, and induction."
        ),
        "external_url": "https://discrete.openmathbooks.org/dmoi4/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "title": "BUders Ayrık Matematik: Önermeler Mantığı ve İspat Yöntemleri",
        "description": (
            "Doğrudan ispat, olmayana ergi ve çelişkiyle ispat yöntemlerini örneklerle "
            "açıklayan Türkçe üniversite ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=MsSoTPC_7L0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "title": "BUders Ayrık Matematik: Matematiksel Tümevarım (Induction) ile İspat",
        "description": (
            "Tümevarım başlangıç adımı ve hipotez kurulumunu toplam ve bölünebilme "
            "sorularıyla çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=MdQ9yqyf88o",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- COME 211 Unit 2: come211-sets-relations-counting (5 EN + 2 TR) ---
    {
        "topic_slug": "come211-sets-relations-counting",
        "title": "TrevTutor Discrete Mathematics: Partial Orders, Hasse Diagrams & Relations",
        "description": (
            "Explains reflexive, symmetric, antisymmetric, and transitive binary relations "
            "and distinguishes equivalence classes from posets."
        ),
        "external_url": "https://www.youtube.com/watch?v=R36F8CWAi2k",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "title": "MIT 6.042J Mathematics for Computer Science: Chapter 4 — Sets, Functions & Bijections",
        "description": (
            "Covers power sets, Cartesian products, injective/surjective/bijective mappings, "
            "and cardinality comparisons."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session6/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "title": "MIT 6.042J Mathematics for Computer Science: Partial Orders & Equivalence Relations",
        "description": (
            "Analyzes topological sorting on DAGs, strict vs weak partial orders, and "
            "modular congruence equivalence partitions."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session18/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "title": "MIT 6.042J Mathematics for Computer Science: Counting Rules, Pigeonhole & Inclusion-Exclusion",
        "description": (
            "Session notes and counting exercises on permutations, combinations with repetition "
            "(stars and bars), and generalized pigeonhole bounds."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session25/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "title": "Harvard Stat 110 Lecture 1: Combinatorial Counting & Naive Probability",
        "description": (
            "Classic university lecture demonstrating multiplication rule, binomial coefficients, "
            "and overcounting corrections."
        ),
        "external_url": "https://www.youtube.com/watch?v=KbB0FjPg0mw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 48,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "title": "BUders Ayrık Matematik: Güvercin Yuvası İlkesi (Pigeonhole Principle)",
        "description": (
            "Güvercin yuvası ve genelleştirilmiş güvercin yuvası ilkelerini ayrık matematik "
            "problemleriyle anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=esmvt1prnc4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "title": "Khan Academy Türkçe: Modüler Aritmetik ve Denklik Sınıfları",
        "description": (
            "Modüler denklik bağıntısının yansıma, simetri ve geçişme özelliklerini "
            "etkileşimli örneklerle açıklayan Türkçe kaynak."
        ),
        "external_url": "https://tr.khanacademy.org/computing/computer-science/cryptography/modarithmetic/a/what-is-modular-arithmetic",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- COME 211 Unit 3: come211-graphs-trees-recurrences (5 EN + 2 TR) ---
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "title": "MIT 6.042J Video Lesson: Graph Connectivity, Walks & Cycles",
        "description": (
            "MIT OpenCourseWare video introducing connected components, shortest walks, "
            "and tree characterizations."
        ),
        "external_url": "https://www.youtube.com/watch?v=TIQ3xN38jgM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "title": "MIT 6.042J Mathematics for Computer Science: Simple Graphs, Degree & Bipartiteness",
        "description": (
            "Proves the Handshaking Lemma, chromatic coloring bounds, and the odd-cycle "
            "characterization of bipartite graphs."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session19/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "title": "MIT 6.042J Mathematics for Computer Science: Trees & Spanning Trees",
        "description": (
            "Proves the |E| = |V| - 1 tree equivalence theorems and minimum-weight spanning "
            "tree cut properties."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session20/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "title": "MIT 6.042J Mathematics for Computer Science: Linear & Divide-and-Conquer Recurrences",
        "description": (
            "Solves homogeneous/nonhomogeneous linear recurrences and Akra-Bazzi / Master "
            "theorem divide-and-conquer recurrences with practice problems."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_session22/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "title": "MIT 6.042J Complete Open Textbook Reference (Lehman, Leighton & Meyer)",
        "description": (
            "Full open-access discrete mathematics reference covering Euler tours, planar "
            "graphs (V - E + F = 2), and generating functions."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/resources/mit6_042js15_textbook/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "title": "BUders Ayrık Matematik: Graf Teorisine Giriş, Derece ve El Sıkışma Özelliği",
        "description": (
            "Basit graflar, komşuluk, düğüm dereceleri toplamı (2|E|) ve özel graf ailelerini "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=PYAxAUUKZ84",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "title": "BUders Ayrık Matematik: Ağaç Graflar (Trees) ve Kenar Sayısı Özellikleri",
        "description": (
            "Ağaçların çevrimsiz ve bağlantılı yapısını, yaprak düğümleri ve n - 1 kenar "
            "kuralını açıklayan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=vnjgq7HQ19M",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    # --- EEE 201 Unit 1: eee201-ohm-kcl-kvl-nodal-mesh (5 EN + 2 TR) ---
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "title": "Neso Academy: Nodal Voltage Analysis Step-by-Step",
        "description": (
            "Demonstrates selecting a reference ground node and writing KCL node-voltage "
            "equations systematically."
        ),
        "external_url": "https://www.youtube.com/watch?v=fHj2RdOnTqg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "title": "Lessons in Electric Circuits (DC Ch. 6): Divider Circuits and Kirchhoff's Laws",
        "description": (
            "Open textbook chapter deriving voltage dividers, current dividers, KVL loop "
            "polarity walks, and KCL node sums."
        ),
        "external_url": "https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_6.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "title": "Lessons in Electric Circuits (DC Ch. 10): Mesh Current & Nodal Network Analysis",
        "description": (
            "Solves multi-source resistive bridge networks via simultaneous branch, mesh, "
            "and node equations."
        ),
        "external_url": "https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_10.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "title": "MIT 6.002 Circuits and Electronics: Lumped-Element & KCL/KVL Assignments",
        "description": (
            "MIT circuit-analysis problem sets covering passive sign convention, dependent "
            "sources, supernodes, and supermeshes."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "title": "Falstad Live Applet: Wheatstone Bridge & Multi-Loop Current Flow",
        "description": (
            "Adjust bridge resistances in real time to observe node voltages, branch currents, "
            "and balanced zero-current conditions."
        ),
        "external_url": "https://www.falstad.com/circuit/e-wheatstone.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "title": "OHM Akademi — Devre Analizi: Düğüm Gerilimleri Yöntemi (Nodal Analysis)",
        "description": (
            "Referans düğüm seçimi, KCL denklemleri ve süperdüğüm (supernode) çözümlerini "
            "adım adım anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=Rg80qVHNkLs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "title": "Khan Academy Türkçe: Doğru Akım Devre Analizi (Düğüm ve Çevre Yöntemleri)",
        "description": (
            "Ohm kanunu, Kirchhoff yasaları, düğüm gerilimleri ve çevre akımları yöntemlerini "
            "içeren Türkçe elektrik mühendisliği modülü."
        ),
        "external_url": "https://tr.khanacademy.org/science/electrical-engineering/ee-circuit-analysis-topic",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    # --- EEE 201 Unit 2: eee201-thevenin-norton-superposition (5 EN + 2 TR) ---
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "title": "Neso Academy: Thevenin's Theorem & Equivalent Circuit Reduction",
        "description": (
            "Explains how any linear two-terminal network simplifies to open-circuit voltage "
            "V_th in series with dead-network resistance R_th."
        ),
        "external_url": "https://www.youtube.com/watch?v=veAFVTIpKyM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "title": "MIT 6.002 Lecture 2: Linearity, Superposition & Thevenin/Norton Equivalents",
        "description": (
            "MIT OpenCourseWare video lecture proving superposition and Thevenin/Norton "
            "duality for linear resistive networks."
        ),
        "external_url": "https://www.youtube.com/watch?v=2vHGYdepKLw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 49,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "title": "MIT 6.002 Circuits and Electronics: Complete Lecture Notes",
        "description": (
            "Detailed MIT course notes covering source transformations, test-source R_th "
            "with dependent sources, and maximum power transfer."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "title": "Falstad Live Applet: Interactive Thevenin Equivalent Circuit",
        "description": (
            "Compare a complex multi-resistor source network side-by-side against its "
            "single-source V_th + R_th equivalent under varying loads."
        ),
        "external_url": "https://www.falstad.com/circuit/e-thevenin.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "title": "Falstad Live Applet: Interactive Norton Equivalent Circuit",
        "description": (
            "Verify short-circuit current I_N and parallel conductance equivalence across "
            "interactive load sweeps."
        ),
        "external_url": "https://www.falstad.com/circuit/e-norton.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "title": "Devre Analizi: Süperpozisyon Teoremi ve Kaynak Öldürme Kuralları",
        "description": (
            "Bağımsız gerilim kaynaklarının kısa devre, akım kaynaklarının açık devre "
            "yapılarak süperpozisyonla çözülmesini anlatan Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=B4Kma3aNc54",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "title": "Devre Analizi: Thevenin Eşdeğer Devresini Anlamak ve Soru Çözümü",
        "description": (
            "Açık devre gerilimi V_th ve eşdeğer direnç R_th hesabı ile maksimum güç "
            "aktarımını örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=7bo_745aaqw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- EEE 201 Unit 3: eee201-rc-rl-transients-phasors (5 EN + 2 TR) ---
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "title": "Lessons in Electric Circuits (DC Ch. 16): RC and L/R Time Constants",
        "description": (
            "Covers natural decay and step charging transients `x(t) = x(inf) + [x(0+) - x(inf)] e^(-t/tau)` "
            "across switched RC and RL circuits."
        ),
        "external_url": "https://www.ibiblio.org/kuphaldt/electricCircuits/DC/DC_16.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "title": "Lessons in Electric Circuits (AC Ch. 5): Complex Impedance of R, L, and C",
        "description": (
            "Derives phasor notation, `Z_L = j*omega*L`, `Z_C = 1/(j*omega*C)`, impedance "
            "triangles, and AC KVL/KCL steady-state analysis."
        ),
        "external_url": "https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_5.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "title": "Lessons in Electric Circuits (AC Ch. 6 & 11): Series/Parallel Resonance & Power Factor",
        "description": (
            "Analyzes resonant frequency `omega_0 = 1/sqrt(LC)`, quality factor Q, bandwidth, "
            "and real/reactive/apparent AC power."
        ),
        "external_url": "https://www.ibiblio.org/kuphaldt/electricCircuits/AC/AC_6.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "title": "Falstad Live Applet: RLC Transient & Resonance Oscilloscope",
        "description": (
            "Interactive RLC circuit simulator displaying underdamped/overdamped transients "
            "and sinusoidal impedance phase shifts."
        ),
        "external_url": "https://www.falstad.com/circuit/e-lrc.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "title": "PhET Interactive Simulation: Circuit Construction Kit (AC + Virtual Oscilloscope)",
        "description": (
            "Wire AC voltage sources, inductors, capacitors, and resistors with live voltage "
            "and current phase-chart probes."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/circuit-construction-kit-ac",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "title": "OHM Akademi — Devre Analizi: Birinci Dereceden RL ve RC Devre Tepkileri",
        "description": (
            "Anahtarlamalı RC ve RL devrelerinde başlangıç koşulları `v_C(0+)`, `i_L(0+)` ve "
            "zaman sabiti `tau` hesabını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=fX2vnyiw9DI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "title": "PhET Türkçe Simülasyon: AC Devre Yapım Aracı ( Alternatif Akım ve Empedans )",
        "description": (
            "AC kaynak frekansı değiştiğinde kapasitif ve endüktif reaktans ile faz farkını "
            "gözlemleyebileceğiniz Türkçe laboratuvar."
        ),
        "external_url": "https://phet.colorado.edu/tr/simulations/circuit-construction-kit-ac",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- EEE 231 Unit 1: eee231-synchronous-sequential-fsms (5 EN + 2 TR) ---
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "title": "Neso Academy: Finite Automata With Outputs (Moore vs Mealy Machines)",
        "description": (
            "Compares state-output Moore machines against transition-output Mealy machines "
            "with timing and state-count trade-offs."
        ),
        "external_url": "https://www.youtube.com/watch?v=EzMWYmRkHFQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "title": "CircuitVerse Digital Logic Book: Finite State Machines (Mealy & Moore)",
        "description": (
            "Walks through state diagrams, state-transition tables, binary vs one-hot "
            "encoding, and next-state K-map synthesis."
        ),
        "external_url": "https://learn.circuitverse.org/docs/seq-design/fsm.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "title": "CircuitVerse Digital Logic Book: Sequential Synthesis & State Minimization",
        "description": (
            "Covers excitation-table synthesis across D/JK/T flip-flops, equivalent-state "
            "partitioning, and safe recovery from unused states."
        ),
        "external_url": "https://learn.circuitverse.org/docs/seq-design/seq-synth.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "title": "MIT 6.004 Computation Structures: Chapter 6 Finite State Machines Worksheet",
        "description": (
            "University FSM design exercises testing sequence recognizers, state reduction, "
            "and Moore/Mealy conversions."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c6/c6s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "title": "HDLBits Interactive Lab: One-Hot Finite State Machine Transitions",
        "description": (
            "Synthesize and simulate next-state and output equations directly from a one-hot "
            "state transition diagram."
        ),
        "external_url": "https://hdlbits.01xz.net/wiki/fsm_onehot",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "title": "Sayısal Tasarım: Mealy ve Moore Durum Diyagramları Konu Anlatımı",
        "description": (
            "Dizi yakalayıcı (sequence detector) devrelerde Mealy ve Moore durum diyagramlarının "
            "çizimini anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=B_AbWjeBOLY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "title": "Mealy ve Moore Durum Makineleri Arasındaki Farklar ve Zamanlama Etkisi",
        "description": (
            "Çıkışların durumla mı yoksa girişle mi değiştiğini ve senkron tasarımda "
            "glitch riskini açıklayan Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=OKWX0RN9w68",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    # --- EEE 231 Unit 2: eee231-registers-counters-memories (5 EN + 2 TR) ---
    {
        "topic_slug": "eee231-registers-counters-memories",
        "title": "Neso Academy: SISO, SIPO, PISO & Universal Shift Registers",
        "description": (
            "Introduces serial/parallel data movement, bidirectional shifting, and parallel "
            "load control in digital registers."
        ),
        "external_url": "https://www.youtube.com/watch?v=-paFaxtTCkI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "title": "CircuitVerse Digital Logic Book: Synchronous & Ripple Counters",
        "description": (
            "Compares asynchronous ripple counters against synchronous parallel-carry "
            "modulo-N, decade, ring, and Johnson counters."
        ),
        "external_url": "https://learn.circuitverse.org/docs/seq-msi/counters.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "title": "CircuitVerse Digital Logic Book: Read-Only Memory (ROM) & Address Decoding",
        "description": (
            "Explains `2^k x m` memory organization, word-line row decoders, bit-line planes, "
            "and LUT truth-table storage."
        ),
        "external_url": "https://learn.circuitverse.org/docs/comb-lsi/rom.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "title": "HDLBits Interactive Lab: Synchronous Decade Counter (`count10`)",
        "description": (
            "Design and waveform-test a synchronous modulo-10 counter with active-high "
            "synchronous reset."
        ),
        "external_url": "https://hdlbits.01xz.net/wiki/count10",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "title": "HDLBits Interactive Lab: Galois 5-Bit Linear Feedback Shift Register (`lfsr5`)",
        "description": (
            "Hardware exercise building a maximal-length pseudo-random sequence generator "
            "with XOR feedback taps."
        ),
        "external_url": "https://hdlbits.01xz.net/wiki/lfsr5",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "title": "Sayısal Elektronik Dersleri: Senkron Sayıcılar (Synchronous Counters)",
        "description": (
            "Ortak saat darbesiyle çalışan senkron yukarı/aşağı sayıcıların uyarma tablosuyla "
            "tasarımını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=JwdGaJw8uW4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 21,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "title": "Sayısal Elektronik Dersleri: Kaydediciler (Shift Registers) ve Veri Aktarımı",
        "description": (
            "Seri giriş/seri çıkış ve paralel yüklemeli kaydedici devrelerin zamanlama "
            "diyagramlarını gösteren Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=8fX65cHh6J8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- EEE 231 Unit 3: eee231-rtl-hdl-datapath-design (5 EN + 2 TR) ---
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "title": "Verilog State Machines, Testbenches & FPGA Synthesis Walkthrough",
        "description": (
            "Practical video coding a synthesizable two-always-block FSM in Verilog, "
            "verifying it in a testbench, and mapping it onto FPGA fabric."
        ),
        "external_url": "https://www.youtube.com/watch?v=tzxaf-CNU3Q",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "title": "CircuitVerse Digital Logic Book: Arithmetic Logic Unit (ALU) Design",
        "description": (
            "Details multi-operation ALU datapath multiplexing, arithmetic/logic select "
            "encoding, and Z/N/C/V condition flags."
        ),
        "external_url": "https://learn.circuitverse.org/docs/comb-lsi/alu.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "title": "CircuitVerse Digital Logic Book: CPLD and FPGA LUT/CLB Architecture",
        "description": (
            "Explains how SRAM Look-Up Tables (LUTs), flip-flops, carry chains, and "
            "switch matrices implement RTL designs on FPGAs."
        ),
        "external_url": "https://learn.circuitverse.org/docs/seq-lsi/fpga.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "title": "HDLBits Interactive Lab: Serial Receiver FSM + Datapath (`fsm_serialdata`)",
        "description": (
            "Advanced Verilog RTL exercise coupling a control FSM with a shift-register "
            "datapath to frame and capture 8-bit serial bytes."
        ),
        "external_url": "https://hdlbits.01xz.net/wiki/fsm_serialdata",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "title": "HDLBits Interactive Lab: Left/Right Arithmetic Shifter (`shift18`)",
        "description": (
            "Synthesize a 64-bit synchronous barrel/shift register supporting sign-extending "
            "arithmetic right shifts in Verilog."
        ),
        "external_url": "https://hdlbits.01xz.net/wiki/shift18",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "title": "SUBU ASIC — Doç. Dr. Serkan Dereli: Verilog Tasarım ve Doğrulama Temelleri 1",
        "description": (
            "Donanım tanımlama dillerinde (Verilog) modül yapısı, atama türleri ve testbench "
            "benzetimini anlatan Türkçe üniversite semineri."
        ),
        "external_url": "https://www.youtube.com/watch?v=1fV7H1KCDUA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "title": "SUBU ASIC — Doç. Dr. Serkan Dereli: Verilog RTL Doğrulama 2",
        "description": (
            "Sentezlenebilir RTL kodlama kuralları, zamanlama kontrolleri ve dalga şekli "
            "analizini içeren Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=orJvp-9p0p8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- MATH 214 Unit 1: math214-first-order-odes (5 EN + 2 TR) ---
    {
        "topic_slug": "math214-first-order-odes",
        "title": "MIT 18.03SC Differential Equations: Separable Equations Video",
        "description": (
            "MIT lecture separating variables `dy/g(y) = f(x) dx`, enforcing initial values, "
            "and checking lost constant equilibrium solutions."
        ),
        "external_url": "https://www.youtube.com/watch?v=76WdBlGpxVw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "title": "Paul's Online Math Notes: Linear First-Order ODEs & Integrating Factors",
        "description": (
            "Step-by-step derivation of `mu(x) = exp(∫ P(x) dx)` for standard-form `y' + P(x)y = Q(x)` "
            "with intervals of validity."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/Linear.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "title": "Paul's Online Math Notes: Exact Differential Equations",
        "description": (
            "Tests `dM/dy = dN/dx` exactness and reconstructs implicit potential functions "
            "`Psi(x, y) = C`."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/Exact.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "title": "Paul's Online Math Notes: Bernoulli Differential Equations (`y' + P(x)y = Q(x)y^n`)",
        "description": (
            "Reduces nonlinear Bernoulli equations to linear ODEs via the substitution "
            "`v = y^(1 - n)`."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/Bernoulli.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "title": "MIT 18.03SC Differential Equations: Unit I Exam & Practice Problems",
        "description": (
            "MIT practice problems and exam questions covering direction fields, autonomous "
            "phase lines, integrating factors, and mixing models."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-i-first-order-differential-equations/exam-1/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "title": "BUders Diferansiyel Denklemler: Mertebe, Derece ve Sınıflandırma",
        "description": (
            "Adi ve kısmi diferansiyel denklemlerin mertebe, lineerlik ve homojenlik "
            "sınıflandırmasını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=uHp0KTk0PcM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "title": "Khan Academy Türkçe: Birinci Mertebeden Diferansiyel Denklemler",
        "description": (
            "Eğim alanları, ayrılabilir denklemler, Euler yöntemi ve üstel büyüme/bozunma "
            "modelleri üzerine Türkçe konu ve soru setleri."
        ),
        "external_url": "https://tr.khanacademy.org/math/differential-equations/first-order-differential-equations",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- MATH 214 Unit 2: math214-second-order-linear-odes (5 EN + 2 TR) ---
    {
        "topic_slug": "math214-second-order-linear-odes",
        "title": "3Blue1Brown Differential Equations: Phase Space & Harmonic Oscillators",
        "description": (
            "Visualizes second-order ODE trajectories, damping regimes, and why linear "
            "superposition unlocks closed-form solutions."
        ),
        "external_url": "https://www.youtube.com/watch?v=p_di4Zn4wz4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 28,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "title": "Paul's Online Math Notes:Undetermined Coefficients & Resonance Multiplicity",
        "description": (
            "Covers trial particular solutions `y_p` for polynomial, exponential, and sinusoidal "
            "forcing, including `t^s` multiplication under root resonance."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/UndeterminedCoefficients.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "title": "Paul's Online Math Notes: Variation of Parameters",
        "description": (
            "Derives Wronskian-based variation of parameters `y_p = u_1 y_1 + u_2 y_2` for "
            "nonhomogeneous equations where undetermined coefficients do not apply."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/VariationofParameters.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "title": "Paul's Online Math Notes: Cauchy-Euler Equidimensional Equations",
        "description": (
            "Solves `a x^2 y'' + b x y' + c y = 0` via `y = x^m` across distinct, repeated "
            "`x^m ln(x)`, and complex `x^alpha cos(beta ln x)` roots."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/EulerEquations.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "title": "MIT 18.03SC Differential Equations: Unit II Constant-Coefficient ODEs Exam",
        "description": (
            "MIT exam and worked solutions testing characteristic polynomials, damped RLC/spring "
            "oscillators, and undetermined coefficients."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/exam-2/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "title": "BUders Diferansiyel Denklemler: Sabit Katsayılı Homojen Denklemler",
        "description": (
            "Karakteristik denklem köklerinin reel farklı, çakışık ve karmaşık eşlenik "
            "olduğu durumlarda genel çözümü anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=7vqTy1Ol1Mc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "title": "Khan Academy Türkçe: İkinci Mertebeden Lineer Diferansiyel Denklemler",
        "description": (
            "Karakteristik kökler, Wronskian determinantı, belirsiz katsayılar ve parametrelerin "
            "değişimi üzerine Türkçe konu anlatımı ve alıştırmalar."
        ),
        "external_url": "https://tr.khanacademy.org/math/differential-equations/second-order-differential-equations",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- MATH 214 Unit 3: math214-laplace-systems (5 EN + 2 TR) ---
    {
        "topic_slug": "math214-laplace-systems",
        "title": "Prof. Steve Brunton: Laplace Transforms and Differential Equations",
        "description": (
            "Engineering lecture connecting unilateral Laplace integrals, s-domain poles, "
            "and initial-value differential equations."
        ),
        "external_url": "https://www.youtube.com/watch?v=iBde8qOW0h0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "title": "Paul's Online Math Notes: Solving IVPs with Laplace & Heaviside Step Functions",
        "description": (
            "Solves discontinuous piecewise-forced initial value problems using `u_c(t)` "
            "and the second shifting theorem."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/IVPWithStepFunction.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "title": "Paul's Online Math Notes: Linear Systems `x' = A x` via Real & Complex Eigenvalues",
        "description": (
            "Constructs vector solutions `x(t) = c_1 v_1 e^(lambda_1 t) + c_2 v_2 e^(lambda_2 t)` "
            "and classifies nodal/spiral/saddle phase portraits."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/DE/RealEigenvalues.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "title": "MIT 18.03SC Differential Equations: Laplace Transform & Convolution Exam",
        "description": (
            "MIT exam problems and full solutions on partial-fraction inverse Laplace "
            "transforms, Dirac delta impulses, and transfer functions."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iii-fourier-series-and-laplace-transform/exam-3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "title": "MIT 18.03SC Differential Equations: Matrix Eigenvalue Systems & Phase Portraits",
        "description": (
            "Guided notes and practice exercises mapping trace-determinant eigenvalues "
            "to sinks, sources, spirals, and saddles."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iv-first-order-systems/qualitative-behavior-phase-portraits/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "title": "BUders Diferansiyel Denklemler: Laplace Dönüşüm Kuralları ve Özellikleri",
        "description": (
            "Temel fonksiyonların Laplace dönüşüm tablosunu, doğrusallık ve türev/kaydırma "
            "kurallarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=vyubVVzA7Zo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "title": "Khan Academy Türkçe: Laplace Dönüşümü, Birim Basamak ve Konvolüsyon",
        "description": (
            "Laplace ve ters Laplace dönüşümü, Dirac delta dürtüsü ve başlangıç değer "
            "problemleri üzerine Türkçe konu modülü ve alıştırmalar."
        ),
        "external_url": "https://tr.khanacademy.org/math/differential-equations/laplace-transform",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 207 Unit 1: come207-cpp-classes-raii (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "come207-cpp-classes-raii",
        "question_text": "In what order are stack-allocated C++ objects `a` and `b` constructed and destroyed when `run()` executes?",
        "code_snippet": (
            "struct Logger {\n"
            "    std::string tag;\n"
            "    Logger(std::string t) : tag(t) { std::cout << \"+\" << tag << \" \"; }\n"
            "    ~Logger() { std::cout << \"-\" << tag << \" \"; }\n"
            "};\n"
            "void run() {\n"
            "    Logger a(\"A\");\n"
            "    Logger b(\"B\");\n"
            "}"
        ),
        "option_a": "+A +B -B -A",
        "option_b": "+A +B -A -B",
        "option_c": "+B +A -A -B",
        "option_d": "+A +B (destructors run only when delete is called)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Local C++ automatic objects are constructed in declaration order (`+A` then `+B`) and deterministically "
            "destroyed in exact reverse LIFO order (`-B` then `-A`) when leaving scope."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "question_text": "What does `main` print after calling `update(x, y)` in C++?",
        "code_snippet": (
            "void update(int a, int& b) {\n"
            "    a += 10;\n"
            "    b += 10;\n"
            "}\n"
            "int main() {\n"
            "    int x = 5, y = 5;\n"
            "    update(x, y);\n"
            "    std::cout << x << \" \" << y;\n"
            "}"
        ),
        "option_a": "15 15",
        "option_b": "5 15",
        "option_c": "5 5",
        "option_d": "15 5",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`int a` is passed by value (modifying only a local copy, so `x` stays `5`), whereas `int& b` is an lvalue "
            "reference bound directly to `y`, updating `y` to `15`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "question_text": "What does the overloaded `operator+` on `Vec2` output?",
        "code_snippet": (
            "struct Vec2 {\n"
            "    int x, y;\n"
            "    Vec2 operator+(const Vec2& rhs) const {\n"
            "        return Vec2{x + rhs.x, y + rhs.y};\n"
            "    }\n"
            "};\n"
            "Vec2 p{2, 5}, q{4, -1};\n"
            "Vec2 r = p + q;\n"
            "std::cout << r.x << \",\" << r.y;"
        ),
        "option_a": "8,-5",
        "option_b": "2,5",
        "option_c": "6,4",
        "option_d": "Compilation error because `operator+` is marked `const`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`p + q` invokes `p.operator+(q)` (whose trailing `const` promises not to mutate `*this`), returning "
            "`Vec2{2 + 4, 5 + (-1)} = Vec2{6, 4}`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "question_text": "Why does the member initializer list in `Counter` below exhibit a classic C++ initialization trap?",
        "code_snippet": (
            "class Counter {\n"
            "    int doubled;\n"
            "    int base;\n"
            "public:\n"
            "    Counter(int v) : base(v), doubled(base * 2) {}\n"
            "};"
        ),
        "option_a": "C++ forbids arithmetic expressions inside member initializer lists",
        "option_b": "`base` and `doubled` are `private`, so the constructor cannot initialize them",
        "option_c": "It works safely and always sets `doubled = 2 * v`",
        "option_d": "Non-static data members initialize in class declaration order (`doubled` before `base`), so `doubled` reads uninitialized `base`",
        "correct_option": AnswerOption.D,
        "explanation": (
            "In C++, non-static data members are ALWAYS initialized in the order they are declared in the class body "
            "(`doubled` first, `base` second), regardless of their order in `: base(v), doubled(base * 2)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "question_text": "What bug occurs when `Buffer b = a;` executes and `leakOrCrash()` returns?",
        "code_snippet": (
            "class Buffer {\n"
            "    int* data;\n"
            "public:\n"
            "    explicit Buffer(int n) : data(new int[n]) {}\n"
            "    ~Buffer() { delete[] data; }\n"
            "};\n"
            "void leakOrCrash() {\n"
            "    Buffer a(8);\n"
            "    Buffer b = a;\n"
            "}"
        ),
        "option_a": "Memory leak because neither destructor runs",
        "option_b": "Shallow-copy double `delete[]` (undefined behavior) because the compiler-generated copy constructor copies the raw `data` pointer",
        "option_c": "Compile-time error because C++ deletes copy constructors whenever a destructor is declared",
        "option_d": "Deep copy of all 8 integers with zero errors",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Violating the Rule of Three/Five leaves the implicitly generated memberwise copy constructor active, "
            "so `b.data == a.data` and both `~Buffer()` calls `delete[]` the same heap block."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come207-cpp-classes-raii",
        "question_text": "Which statement accurately describes `std::unique_ptr<Widget>` ownership in modern C++?",
        "code_snippet": (
            "auto p1 = std::make_unique<Widget>(42);\n"
            "// Line A: auto p2 = p1;\n"
            "auto p3 = std::move(p1);"
        ),
        "option_a": "Both Line A and `std::move(p1)` compile and share reference-counted ownership",
        "option_b": "`std::move(p1)` deep-clones `Widget(42)` so both `p1` and `p3` remain non-null",
        "option_c": "Line A fails to compile (copying is deleted), while `std::move(p1)` transfers ownership to `p3` and sets `p1` to `nullptr`",
        "option_d": "`std::unique_ptr` requires manual `delete p3.get();` before leaving scope",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`std::unique_ptr` enforces exclusive RAII ownership by deleting its copy constructor/assignment (`Line A` "
            "is a compile error) while transferring pointer ownership in `O(1)` via move semantics (`p1 == nullptr`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 207 Unit 2: come207-cpp-inheritance-polymorphism (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "question_text": "What does the C++ program below print (note whether `speak()` is `virtual`)?",
        "code_snippet": (
            "struct Animal { void speak() const { std::cout << \"Animal\"; } };\n"
            "struct Dog : public Animal { void speak() const { std::cout << \"Bark\"; } };\n"
            "int main() {\n"
            "    Dog d;\n"
            "    const Animal& ref = d;\n"
            "    ref.speak();\n"
            "}"
        ),
        "option_a": "Bark",
        "option_b": "AnimalBark",
        "option_c": "Compilation error: cannot bind `const Animal&` to `Dog`",
        "option_d": "Animal",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Unlike Java, C++ member functions use static compile-time binding by default unless marked `virtual` in "
            "`Animal`. Because `Animal::speak()` is non-virtual, `ref.speak()` resolves statically to `Animal`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "question_text": "What effect does declaring `virtual double area() const = 0;` inside `class Shape` have in C++?",
        "code_snippet": None,
        "option_a": "`Shape` becomes an abstract class that cannot be instantiated directly, and concrete subclasses must override `area()`",
        "option_b": "`Shape::area()` is implemented automatically to return `0.0`",
        "option_c": "`Shape` cannot have pointers or references of type `Shape*` or `const Shape&`",
        "option_d": "`Shape` cannot declare any constructors or data members",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`= 0` declares a pure virtual function, making `Shape` abstract (`Shape s;` is ill-formed) while still "
            "allowing polymorphic `Shape*` / `Shape&` pointers and references to concrete derived objects."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "question_text": "Why must a polymorphic C++ base class declare `virtual ~Base() = default;`?",
        "code_snippet": (
            "Base* ptr = new Derived();\n"
            "delete ptr;"
        ),
        "option_a": "Without `virtual`, `new Derived()` fails to compile",
        "option_b": "Without a `virtual` destructor in `Base`, `delete ptr;` causes undefined behavior and fails to run `~Derived()`",
        "option_c": "To prevent `Base` constructors from running when `Derived` is created",
        "option_d": "Because C++ destructors are pure virtual by default",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Deleting a derived instance through a `Base*` pointer when `~Base()` is non-virtual is undefined behavior "
            "in C++ and typically invokes only `~Base()`, leaking any resources owned by `Derived`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "question_text": "What is printed when `printTag` accepts `Base` **by value** instead of `const Base&`?",
        "code_snippet": (
            "struct Base {\n"
            "    virtual void tag() const { std::cout << \"Base\"; }\n"
            "    virtual ~Base() = default;\n"
            "};\n"
            "struct Sub : Base {\n"
            "    void tag() const override { std::cout << \"Sub\"; }\n"
            "};\n"
            "void printTag(Base b) { b.tag(); }\n"
            "int main() { Sub s; printTag(s); }"
        ),
        "option_a": "Sub",
        "option_b": "Throws `std::bad_cast` at runtime",
        "option_c": "Base (due to object slicing when copying `Sub` into value parameter `Base b`)",
        "option_d": "Compilation error because classes with `virtual` functions cannot be copied",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Passing `s` by value constructs a brand-new `Base` object `b` via `Base`'s copy constructor, slicing off "
            "the `Sub` part and resetting `b`'s vptr to `Base`, so `b.tag()` prints `Base`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "question_text": "What problem does the C++11 `override` specifier catch at compile time in the code below?",
        "code_snippet": (
            "struct Sensor {\n"
            "    virtual double read() const;\n"
            "};\n"
            "struct Lidar : Sensor {\n"
            "    double read() override; // missing const!\n"
            "};"
        ),
        "option_a": "It triggers a compile-time error because `Lidar::read()` omits `const` and therefore does not match `Sensor::read() const`",
        "option_b": "It automatically adds `const` to `Lidar::read()` so overriding succeeds",
        "option_c": "It converts `Sensor::read()` into a `static` function",
        "option_d": "It throws an exception at runtime on the first call to `read()`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Without `override`, `double read()` silently hides `Sensor::read() const` instead of overriding it. "
            "Adding `override` forces the compiler to verify an exact base `virtual` signature match."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come207-cpp-inheritance-polymorphism",
        "question_text": "What exact sequence is printed when constructing and deleting a `Derived` object via `Base*`?",
        "code_snippet": (
            "struct Base {\n"
            "    Base() { std::cout << \"B+ \"; }\n"
            "    virtual ~Base() { std::cout << \"B- \"; }\n"
            "};\n"
            "struct Derived : Base {\n"
            "    Derived() { std::cout << \"D+ \"; }\n"
            "    ~Derived() override { std::cout << \"D- \"; }\n"
            "};\n"
            "int main() { Base* p = new Derived(); delete p; }"
        ),
        "option_a": "D+ B+ D- B-",
        "option_b": "B+ D+ B- D-",
        "option_c": "B+ D+ B-",
        "option_d": "B+ D+ D- B-",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Constructors run base-to-derived (`B+` then `D+`), and with a `virtual` destructor on `Base`, `delete p` "
            "dispatches to `~Derived()` first (`D-`) which then chains to `~Base()` (`B-`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 207 Unit 3: come207-cpp-templates-stl-exceptions (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "question_text": "What happens when calling `maxVal(4, 7.5)` on the single-parameter C++ function template below?",
        "code_snippet": (
            "template <typename T>\n"
            "T maxVal(T a, T b) {\n"
            "    return (a > b) ? a : b;\n"
            "}"
        ),
        "option_a": "Deduces `T = double` automatically and returns `7.5`",
        "option_b": "Deduces `T = int` automatically and returns `7`",
        "option_c": "Fails template argument deduction at compile time (`int` vs `double`) unless called as `maxVal<double>(4, 7.5)`",
        "option_d": "Throws `std::bad_typeid` at runtime",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Template argument deduction does not perform implicit arithmetic promotions between two parameters sharing "
            "the same template type `T`: `a` deduces `T = int` while `b` deduces `T = double`, causing a compile error."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "question_text": "How does `vec.at(5)` differ from `vec[5]` on `std::vector<int> vec = {10, 20, 30};`?",
        "code_snippet": None,
        "option_a": "`vec.at(5)` resizes the vector to length 6 and returns `0`",
        "option_b": "`vec[5]` throws `std::out_of_range`, whereas `vec.at(5)` has undefined behavior",
        "option_c": "Both return `0` safely without throwing",
        "option_d": "`vec.at(5)` performs bounds checking and throws `std::out_of_range`, whereas `vec[5]` skips bounds checks (undefined behavior)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`std::vector::at` validates `pos < size()` and throws `std::out_of_range` on failure, whereas `operator[]` "
            "performs unchecked pointer indexing for zero-overhead speed."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "question_text": "What does the `std::map` snippet below print to `std::cout`?",
        "code_snippet": (
            "std::map<std::string, int> scores;\n"
            "scores[\"COME207\"] = 90;\n"
            "int x = scores[\"COME218\"];\n"
            "std::cout << x << \" \" << scores.size();"
        ),
        "option_a": "0 2",
        "option_b": "0 1",
        "option_c": "Throws `std::out_of_range` on missing key `\"COME218\"`",
        "option_d": "90 1",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`std::map::operator[]` inserts a default-initialized value (`0` for `int`) whenever the requested key does "
            "not exist, returning `0` and increasing `scores.size()` from `1` to `2` (use `.find()` or `.at()` to avoid insertion)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "question_text": "What element order is stored in `v` after `std::sort` runs with this lambda comparator?",
        "code_snippet": (
            "std::vector<int> v = {4, -7, 2, -1};\n"
            "std::sort(v.begin(), v.end(), [](int a, int b) {\n"
            "    return std::abs(a) < std::abs(b);\n"
            "});"
        ),
        "option_a": "{-7, -1, 2, 4}",
        "option_b": "{-1, 2, 4, -7}",
        "option_c": "{-7, 4, 2, -1}",
        "option_d": "{2, 4, -1, -7}",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Sorting by ascending absolute value `|x|` orders magnitudes `|-1| = 1 < |2| = 2 < |4| = 4 < |-7| = 7`, "
            "producing `{-1, 2, 4, -7}`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "question_text": "What is printed when `throw std::out_of_range(\"bad index\");` executes inside `try`?",
        "code_snippet": (
            "try {\n"
            "    throw std::out_of_range(\"bad index\");\n"
            "} catch (const std::exception& e) {\n"
            "    std::cout << \"BaseException\";\n"
            "} catch (const std::out_of_range& e) {\n"
            "    std::cout << \"OutOfRange\";\n"
            "}"
        ),
        "option_a": "OutOfRange",
        "option_b": "BaseExceptionOutOfRange",
        "option_c": "Program terminates via `std::terminate`",
        "option_d": "BaseException",
        "correct_option": AnswerOption.D,
        "explanation": (
            "C++ `catch` clauses are tested top-to-bottom on first match: because `std::out_of_range` inherits from "
            "`std::exception`, `catch (const std::exception&)` matches first and shadows the more specific handler below it."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come207-cpp-templates-stl-exceptions",
        "question_text": (
            "When `std::vector<T>` reallocates its buffer during `push_back`, why does it check whether `T`'s "
            "move constructor is marked `noexcept`?"
        ),
        "code_snippet": None,
        "option_a": "To preserve `push_back`'s strong exception guarantee: if moving could throw mid-reallocation, the original buffer would already be mutated, so `vector` copies instead unless `T` is non-copyable",
        "option_b": "Because C++ forbids calling any move constructor without `noexcept`",
        "option_c": "Because `noexcept` allocates elements on the stack instead of the heap",
        "option_d": "To sort elements automatically during reallocation",
        "correct_option": AnswerOption.A,
        "explanation": (
            "If the `k`-th move threw an exception while transferring elements to the new buffer, moving them back "
            "could also throw, destroying the strong guarantee; `std::move_if_noexcept` safely selects move only when `noexcept`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 211 Unit 1: come211-logic-proofs (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "come211-logic-proofs",
        "question_text": "For propositions `p` and `q`, under which truth assignment is the conditional `p -> q` FALSE?",
        "code_snippet": None,
        "option_a": "p = True, q = False",
        "option_b": "p = False, q = True",
        "option_c": "p = False, q = False",
        "option_d": "p = True, q = True",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`p -> q` (`~p v q`) asserts that whenever `p` holds, `q` must hold; it is violated only when `p` is `True` "
            "and `q` is `False` (vacuously `True` whenever `p` is `False`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "question_text": "What is the contrapositive of the statement `\"If n^2 is even, then n is even\"` (for integer `n`)?",
        "code_snippet": None,
        "option_a": "If n is even, then n^2 is even",
        "option_b": "If n is odd, then n^2 is odd",
        "option_c": "If n^2 is odd, then n is odd",
        "option_d": "n^2 is even and n is odd",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The contrapositive of `p -> q` is `~q -> ~p` (`\"If n is not even (odd), then n^2 is not even (odd)\"`), "
            "which is logically equivalent to `p -> q` (Option A is the converse `q -> p`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "question_text": "What is the logical negation of `forall x in Z, exists y in Z, (x + y == 0)`?",
        "code_snippet": None,
        "option_a": "forall x in Z, forall y in Z, (x + y != 0)",
        "option_b": "exists x in Z, exists y in Z, (x + y != 0)",
        "option_c": "exists x in Z, forall y in Z, (x + y != 0)",
        "option_d": "forall y in Z, exists x in Z, (x + y != 0)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Pushing `~` inward flips `forall` to `exists`, `exists` to `forall`, and negates the predicate `x + y == 0` "
            "to `x + y != 0`, producing `exists x in Z, forall y in Z, (x + y != 0)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "question_text": (
            "Given premises `(1) If the server cache is warm, latency is under 20 ms` (`p -> q`) and "
            "`(2) Latency is NOT under 20 ms` (`~q`), concluding `The server cache is NOT warm` (`~p`) uses which rule of inference?"
        ),
        "code_snippet": None,
        "option_a": "Modus Ponens",
        "option_b": "Disjunctive Syllogism",
        "option_c": "Fallacy of Denying the Antecedent",
        "option_d": "Modus Tollens",
        "correct_option": AnswerOption.D,
        "explanation": (
            "From `p -> q` and `~q`, deducing `~p` is the valid inference rule Modus Tollens."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "question_text": (
            "In an induction proof of `P(n): 1 + 3 + 5 + ... + (2n - 1) = n^2` for `n >= 1`, after assuming `P(k)` "
            "holds for `k >= 1`, what term is added to both sides to prove `P(k + 1)`?"
        ),
        "code_snippet": None,
        "option_a": "2k - 1",
        "option_b": "2k + 1",
        "option_c": "k + 1",
        "option_d": "(k + 1)^2",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The `(k + 1)`-th odd term is `2(k + 1) - 1 = 2k + 1`; adding `2k + 1` to the inductive hypothesis `k^2` "
            "gives `k^2 + 2k + 1 = (k + 1)^2`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come211-logic-proofs",
        "question_text": (
            "You prove by strong induction that every integer postage `n >= 12` cents can be formed using `4`-cent "
            "and `5`-cent stamps by stepping back `4` cents (`n = (n - 4) + 4`). Which exact set of base cases is required?"
        ),
        "code_snippet": None,
        "option_a": "Only n = 12",
        "option_b": "n = 12 and n = 13",
        "option_c": "n = 12, 13, 14, and 15 (four consecutive base cases)",
        "option_d": "n = 4 and n = 5",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Because the inductive step uses `P(n - 4)`, `n - 4 >= 12` holds only starting at `n = 16`. "
            "Therefore `n = 12` (`4+4+4`), `13` (`4+4+5`), `14` (`4+5+5`), and `15` (`5+5+5`) must all be verified directly."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 211 Unit 2: come211-sets-relations-counting (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "come211-sets-relations-counting",
        "question_text": "If finite set `A` has `|A| = 5` elements, how many NON-EMPTY subsets does its power set `P(A)` contain?",
        "code_snippet": None,
        "option_a": "25",
        "option_b": "32",
        "option_c": "30",
        "option_d": "31",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`|P(A)| = 2^5 = 32` total subsets; excluding only the empty set `{}` leaves `32 - 1 = 31` non-empty subsets."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "question_text": (
            "Among `100` engineering students, `60` have taken Java, `45` have taken C++, and `20` have taken both. "
            "How many students have taken NEITHER Java nor C++?"
        ),
        "code_snippet": None,
        "option_a": "15",
        "option_b": "85",
        "option_c": "5",
        "option_d": "25",
        "correct_option": AnswerOption.A,
        "explanation": (
            "By Inclusion-Exclusion, `|J union C| = 60 + 45 - 20 = 85`, leaving `100 - 85 = 15` students in neither set."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "question_text": "How many injective (one-to-one) functions exist from a domain `A` with `|A| = 3` to a codomain `B` with `|B| = 5`?",
        "code_snippet": None,
        "option_a": "125",
        "option_b": "60",
        "option_c": "10",
        "option_d": "15",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The first element of `A` has `5` choices in `B`, the second has `4` remaining distinct choices, and the "
            "third has `3`, giving `P(5, 3) = 5 * 4 * 3 = 60` injections (`5^3 = 125` counts all functions)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "question_text": "Which properties hold for the divisibility relation `a | b` (`a` divides `b`) on the set of POSITIVE integers `Z^+`?",
        "code_snippet": None,
        "option_a": "Reflexive, symmetric, and transitive (equivalence relation)",
        "option_b": "Irreflexive, symmetric, and transitive",
        "option_c": "Reflexive, antisymmetric, and transitive (partial order)",
        "option_d": "Symmetric and antisymmetric, but not transitive",
        "correct_option": AnswerOption.C,
        "explanation": (
            "On `Z^+`, `a | a` (reflexive), `a | b` and `b | a` implies `a = b` (antisymmetric, since integers are positive), "
            "and `a | b, b | c => a | c` (transitive), forming a poset `(Z^+, |)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "question_text": (
            "By the Generalized Pigeonhole Principle, what is the minimum number of students required in a hall to "
            "guarantee that at least `4` of them were born in the same month of the year?"
        ),
        "code_snippet": None,
        "option_a": "37",
        "option_b": "36",
        "option_c": "48",
        "option_d": "16",
        "correct_option": AnswerOption.A,
        "explanation": (
            "With `12` months (boxes), at most `12 * (4 - 1) = 36` students can have at most `3` per month; "
            "the `37`-th student forces `ceil(37 / 12) = 4` in at least one month."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come211-sets-relations-counting",
        "question_text": "How many non-negative integer triples `(x_1, x_2, x_3)` satisfy `x_1 + x_2 + x_3 = 8` (`x_i >= 0`)?",
        "code_snippet": None,
        "option_a": "21",
        "option_b": "56",
        "option_c": "24",
        "option_d": "45",
        "correct_option": AnswerOption.D,
        "explanation": (
            "By stars-and-bars (`8` identical stars and `3 - 1 = 2` divider bars), the count is `C(8 + 3 - 1, 2) = C(10, 2) = 45`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 211 Unit 3: come211-graphs-trees-recurrences (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "question_text": "An undirected simple graph has `6` vertices with degrees `2, 2, 3, 3, 4, 4`. How many edges `|E|` does it have?",
        "code_snippet": None,
        "option_a": "18",
        "option_b": "6",
        "option_c": "9",
        "option_d": "12",
        "correct_option": AnswerOption.C,
        "explanation": (
            "By the Handshaking Lemma, `sum deg(v) = 2 + 2 + 3 + 3 + 4 + 4 = 18 = 2 * |E|`, so `|E| = 9`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "question_text": "How many edges does an undirected forest on `15` vertices with exactly `3` connected components contain?",
        "code_snippet": None,
        "option_a": "14",
        "option_b": "15",
        "option_c": "13",
        "option_d": "12",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Each tree component `i` with `n_i` vertices has `n_i - 1` edges; summing across `k = 3` components gives "
            "`|E| = |V| - k = 15 - 3 = 12` edges."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "question_text": "Under what exact condition does a connected undirected multigraph (with at least one edge) possess an Eulerian circuit?",
        "code_snippet": None,
        "option_a": "Every vertex has even degree",
        "option_b": "Exactly two vertices have odd degree",
        "option_c": "The graph contains no cycles of odd length",
        "option_d": "Every vertex has degree at least |V| / 2",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Euler's theorem states that a connected undirected graph has a closed Eulerian circuit iff every vertex "
            "has even degree (`2` odd-degree vertices yield an open Eulerian trail; `>= |V|/2` is Dirac's Hamiltonian condition)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "question_text": "Which of the following undirected graphs is NOT bipartite?",
        "code_snippet": None,
        "option_a": "The complete bipartite graph K_{3,4}",
        "option_b": "The 5-vertex cycle graph C_5",
        "option_c": "The 6-vertex cycle graph C_6",
        "option_d": "Any finite tree on n >= 3 vertices",
        "correct_option": AnswerOption.B,
        "explanation": (
            "A graph is bipartite (2-colorable) iff it contains no odd-length cycle. `C_5` is a cycle of odd length `5` "
            "(requiring `3` colors), whereas `K_{3,4}`, `C_6`, and all trees contain zero odd cycles."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "question_text": "Using the Master Theorem, what is the asymptotic solution to `T(n) = 4 * T(n / 2) + n` (with `T(1) = 1`)?",
        "code_snippet": None,
        "option_a": "Theta(n log n)",
        "option_b": "Theta(n)",
        "option_c": "Theta(n^2 log n)",
        "option_d": "Theta(n^2)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Here `a = 4, b = 2`, so `n^(log_b a) = n^(log_2 4) = n^2`. Since `f(n) = n = O(n^(2 - 1))`, Case 1 of the "
            "Master Theorem applies and leaf work dominates: `T(n) = Theta(n^2)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come211-graphs-trees-recurrences",
        "question_text": "Solve the linear recurrence `a_n = 5 * a_{n-1} - 6 * a_{n-2}` (`n >= 2`) with initial conditions `a_0 = 2` and `a_1 = 5`.",
        "code_snippet": None,
        "option_a": "a_n = 2^n + 3^n",
        "option_b": "a_n = 2 * 3^n - 1",
        "option_c": "a_n = 3 * 2^n - 3^n",
        "option_d": "a_n = (1 + n) * 2^n",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Characteristic equation `r^2 - 5r + 6 = (r - 2)(r - 3) = 0` gives `a_n = c_1 2^n + c_2 3^n`. "
            "Enforcing `c_1 + c_2 = 2` and `2 c_1 + 3 c_2 = 5` yields `c_1 = 1, c_2 = 1`, so `a_n = 2^n + 3^n`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 201 Unit 1: eee201-ohm-kcl-kvl-nodal-mesh (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "question_text": (
            "A two-terminal circuit element has `V = +12 V` across its `+` and `-` terminals while `I = 2.5 A` "
            "exits its `+` terminal (entering `-`). Under the passive sign convention, what is its power behavior?"
        ),
        "code_snippet": None,
        "option_a": "It supplies (delivers) 30 W to the rest of the circuit (P_absorbed = -30 W)",
        "option_b": "It absorbs +30 W and dissipates it as heat",
        "option_c": "It supplies 4.8 W",
        "option_d": "Zero power is exchanged because current leaves the + terminal",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Under the passive sign convention, current entering the `-` terminal and leaving `+` means absorbed power is "
            "`p = -V * I = -12 * 2.5 = -30 W`, i.e., the element delivers `30 W`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "question_text": (
            "A total DC current `I_s = 12 A` splits between parallel resistors `R_1 = 6.0 Ohm` and `R_2 = 3.0 Ohm`. "
            "What current `I_1` flows through the `6.0 Ohm` resistor?"
        ),
        "code_snippet": None,
        "option_a": "8.0 A",
        "option_b": "4.0 A",
        "option_c": "6.0 A",
        "option_d": "2.0 A",
        "correct_option": AnswerOption.B,
        "explanation": (
            "By the current-divider formula, `I_1 = I_s * (R_2 / (R_1 + R_2)) = 12 * (3 / 9) = 4.0 A` "
            "(using `R_1 / (R_1 + R_2)` by mistake gives `8.0 A`, which flows through the smaller `3.0 Ohm` branch)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "question_text": (
            "In a nodal circuit, node `V_1` connects to a `+12 V` ideal source via `2.0 Ohm`, to ground (`0 V`) via `4.0 Ohm`, "
            "and receives `3.0 A` from an ideal current source entering node `V_1`. What is `V_1`?"
        ),
        "code_snippet": "KCL at node 1: (V_1 - 12) / 2 + V_1 / 4 = 3",
        "option_a": "8.0 V",
        "option_b": "6.0 V",
        "option_c": "12.0 V",
        "option_d": "16.0 V",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Multiplying `(V_1 - 12)/2 + V_1/4 = 3` by `4` gives `2 V_1 - 24 + V_1 = 12 => 3 V_1 = 36 => V_1 = 12.0 V`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "question_text": "Solve the two-mesh KVL system below for mesh current `I_2`.",
        "code_snippet": (
            "Mesh 1:  6 * I_1 - 2 * I_2 = 20\n"
            "Mesh 2: -2 * I_1 + 4 * I_2 = 0"
        ),
        "option_a": "4.0 A",
        "option_b": "5.0 A",
        "option_c": "1.0 A",
        "option_d": "2.0 A",
        "correct_option": AnswerOption.D,
        "explanation": (
            "From Mesh 2, `I_1 = 2 * I_2`. Substituting into Mesh 1 gives `6(2 I_2) - 2 I_2 = 10 I_2 = 20`, so `I_2 = 2.0 A` (and `I_1 = 4.0 A`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "question_text": "When is a **supernode** required during nodal voltage analysis?",
        "code_snippet": None,
        "option_a": "Whenever a resistor connects two non-reference nodes",
        "option_b": "Whenever an ideal independent or dependent voltage source connects two non-reference nodes",
        "option_c": "Whenever an ideal current source connects a node to reference ground",
        "option_d": "Whenever three or more resistors meet at reference ground",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The current through an ideal voltage source is not given by Ohm's Law; enclosing both non-reference "
            "terminals in a supernode supplies one KCL boundary equation plus the voltage constraint `V_+ - V_- = V_s`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee201-ohm-kcl-kvl-nodal-mesh",
        "question_text": (
            "A single series loop contains an independent `10 V` source (rise), a `2.0 Ohm` resistor, a current-controlled "
            "voltage source of drop `3 * i_x`, and a `3.0 Ohm` resistor, where `i_x` is the clockwise loop current. What is `i_x`?"
        ),
        "code_snippet": "KVL: 10 - 2*i_x - 3*i_x - 3*i_x = 0",
        "option_a": "2.0 A",
        "option_b": "5.0 A",
        "option_c": "1.25 A",
        "option_d": "2.5 A",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Summing drops around the loop gives `10 - (2 + 3 + 3) i_x = 0 => 8 i_x = 10 => i_x = 1.25 A`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 201 Unit 2: eee201-thevenin-norton-superposition (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "question_text": (
            "When turning off (zeroing) independent sources to apply Superposition or compute `R_th`, how are an "
            "ideal voltage source and an ideal current source replaced?"
        ),
        "code_snippet": None,
        "option_a": "Both are replaced by open circuits",
        "option_b": "Voltage source -> open circuit; Current source -> short circuit",
        "option_c": "Both are replaced by short circuits",
        "option_d": "Voltage source -> short circuit (0 V); Current source -> open circuit (0 A)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Setting `V_s = 0 V` across any current requires a short circuit, while setting `I_s = 0 A` across any "
            "voltage requires an open circuit (dependent sources must NEVER be turned off)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "question_text": "Transforming a `24 V` source in series with a `6.0 Ohm` resistor yields which Norton equivalent?",
        "code_snippet": None,
        "option_a": "I_N = 4.0 A in parallel with R_N = 6.0 Ohm",
        "option_b": "I_N = 4.0 A in series with R_N = 6.0 Ohm",
        "option_c": "I_N = 144 A in parallel with R_N = 6.0 Ohm",
        "option_d": "I_N = 4.0 A in parallel with R_N = 0.167 Ohm",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Source transformation converts `(V_s, R_s)` in series into `I_N = V_s / R_s = 24 / 6.0 = 4.0 A` "
            "in parallel with the identical resistance `R_N = 6.0 Ohm`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "question_text": (
            "An `18 V` source in series with `3.0 Ohm` feeds a shunt `6.0 Ohm` resistor to ground, and a `2.0 Ohm` "
            "resistor connects from that node to open output terminal `a` (with `b` at ground). What are `V_th` and `R_th` at `(a, b)`?"
        ),
        "code_snippet": None,
        "option_a": "V_th = 12 V,   R_th = 2.0 Ohm",
        "option_b": "V_th = 12 V,   R_th = 4.0 Ohm",
        "option_c": "V_th = 9 V,   R_th = 4.0 Ohm",
        "option_d": "V_th = 12 V,   R_th = 11.0 Ohm",
        "correct_option": AnswerOption.B,
        "explanation": (
            "With `(a, b)` open, zero current flows through the `2.0 Ohm` series output resistor, so `V_th = 18 * (6 / 9) = 12 V`. "
            "Shorting the `18 V` source gives `R_th = (3.0 || 6.0) + 2.0 = 2.0 + 2.0 = 4.0 Ohm`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "question_text": (
            "A linear DC circuit has Thevenin equivalent `V_th = 16 V` and `R_th = 4.0 Ohm`. What load resistance `R_L` "
            "extracts maximum DC power, and what is `P_max`?"
        ),
        "code_snippet": None,
        "option_a": "R_L = 4.0 Ohm,   P_max = 64 W",
        "option_b": "R_L = 0 Ohm,   P_max = 64 W",
        "option_c": "R_L = 4.0 Ohm,   P_max = 16 W",
        "option_d": "R_L = 8.0 Ohm,   P_max = 32 W",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Maximum power transfer occurs at `R_L = R_th = 4.0 Ohm`, delivering `P_max = V_th^2 / (4 * R_th) = 256 / 16 = 16 W`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "question_text": (
            "In a linear circuit with two DC sources, Source 1 alone sends `2.0 A` rightward through a `2.0 Ohm` resistor "
            "and Source 2 alone sends `3.0 A` rightward through the same `2.0 Ohm` resistor. What total power does the resistor dissipate?"
        ),
        "code_snippet": None,
        "option_a": "50 W (superpose currents first to 5.0 A, then compute I^2 * R)",
        "option_b": "26 W (sum P_1 = 8 W and P_2 = 18 W directly)",
        "option_c": "10 W",
        "option_d": "2.0 W",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Power `P = I^2 * R` is quadratic (nonlinear), so superposition applies to currents/voltages (`I = 2 + 3 = 5.0 A`), "
            "giving `P = 5.0^2 * 2.0 = 50 W` rather than `8 + 18 = 26 W`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee201-thevenin-norton-superposition",
        "question_text": (
            "How do you find the Thevenin equivalent of a two-terminal network that contains resistors and a "
            "dependent source, but ZERO independent sources?"
        ),
        "code_snippet": None,
        "option_a": "Turn off the dependent source and combine resistors in series/parallel",
        "option_b": "Measure V_oc and I_sc without applying any external source; R_th = V_oc / I_sc",
        "option_c": "Such a network cannot have a Thevenin equivalent",
        "option_d": "V_th = 0 V, and R_th = V_test / I_test is found by applying an external test source at the terminals while keeping the dependent source active",
        "correct_option": AnswerOption.D,
        "explanation": (
            "With no independent excitation, `V_oc = 0 V` and `I_sc = 0 A` (`0/0` indeterminate), so an external `V_test` "
            "(or `I_test`) must excite the dependent source to determine `R_th = V_test / I_test`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 201 Unit 3: eee201-rc-rl-transients-phasors (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "question_text": "What is the time constant `tau` of a first-order RL circuit with `L = 40 mH` and Thevenin resistance `R_th = 20 Ohm`?",
        "code_snippet": None,
        "option_a": "0.80 s",
        "option_b": "500 s",
        "option_c": "2.0 ms (0.0020 s)",
        "option_d": "20 ms (0.020 s)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "For an RL circuit, `tau = L / R_th = 0.040 H / 20 Ohm = 0.0020 s = 2.0 ms` (unlike RC where `tau = R * C`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "question_text": (
            "Across an instantaneous switch transition at `t = 0` (with finite circuit voltages and currents), "
            "which pair of state variables MUST remain continuous (`x(0+) = x(0-)`)?"
        ),
        "code_snippet": None,
        "option_a": "Resistor voltage v_R and resistor current i_R",
        "option_b": "Capacitor current i_C and inductor voltage v_L",
        "option_c": "Capacitor voltage v_C and capacitor current i_C",
        "option_d": "Capacitor voltage v_C and inductor current i_L",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Because `i_C = C dv_C/dt` and `v_L = L di_L/dt`, finite `i_C` and `v_L` forbid instantaneous jumps in "
            "stored energy variables `v_C` and `i_L`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "question_text": (
            "A capacitor with initial voltage `v_C(0-) = 2.0 V` is switched at `t = 0` onto a DC network whose steady-state "
            "open-circuit voltage is `10 V` and time constant is `tau = 0.50 s`. What is `v_C(t)` for `t >= 0`?"
        ),
        "code_snippet": "Formula: v(t) = v(infinity) + [v(0+) - v(infinity)] * e^(-t / tau)",
        "option_a": "v_C(t) = 10 - 8 * e^(-2t) V",
        "option_b": "v_C(t) = 2 + 10 * e^(-2t) V",
        "option_c": "v_C(t) = 10 - 8 * e^(-0.5t) V",
        "option_d": "v_C(t) = 8 * e^(-2t) V",
        "correct_option": AnswerOption.A,
        "explanation": (
            "With `v(0+) = 2 V`, `v(infinity) = 10 V`, and `1 / tau = 1 / 0.50 = 2 s^(-1)`, "
            "`v_C(t) = 10 + (2 - 10) e^(-2t) = 10 - 8 e^(-2t) V`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "question_text": (
            "At angular frequency `omega = 1000 rad/s`, what is the complex impedance `Z` and magnitude `|Z|` of a "
            "series branch containing `R = 30 Ohm`, `L = 60 mH`, and `C = 50 uF`?"
        ),
        "code_snippet": "Z = R + j*(omega*L - 1/(omega*C))",
        "option_a": "Z = 30 + j80 Ohm,   |Z| = 85.4 Ohm",
        "option_b": "Z = 30 + j40 Ohm,   |Z| = 50 Ohm",
        "option_c": "Z = 30 - j40 Ohm,   |Z| = 50 Ohm",
        "option_d": "Z = 70 Ohm,   |Z| = 70 Ohm",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`omega*L = 1000 * 0.060 = 60 Ohm` and `1/(omega*C) = 1 / (1000 * 50e-6) = 20 Ohm`, so "
            "`Z = 30 + j(60 - 20) = 30 + j40 Ohm` and `|Z| = sqrt(30^2 + 40^2) = 50 Ohm`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "question_text": "What is the resonant angular frequency `omega_0` of a series RLC circuit with `L = 10 mH` and `C = 1.0 uF`?",
        "code_snippet": None,
        "option_a": "10^8 rad/s",
        "option_b": "1592 rad/s",
        "option_c": "1000 rad/s",
        "option_d": "10000 rad/s (10^4 rad/s)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`omega_0 = 1 / sqrt(L * C) = 1 / sqrt(1.0e-2 * 1.0e-6) = 1 / sqrt(1.0e-8) = 10^4 rad/s`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee201-rc-rl-transients-phasors",
        "question_text": (
            "An AC load draws `I_rms = 4.0 A` from a `V_rms = 100 V` sinusoidal source, with current lagging voltage "
            "by `60 deg` (`cos 60 deg = 0.5`). What is the average real power `P` absorbed by the load?"
        ),
        "code_snippet": None,
        "option_a": "200 W",
        "option_b": "400 W",
        "option_c": "100 W",
        "option_d": "346 W",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Average real power is `P = V_rms * I_rms * cos(theta_v - theta_i) = 100 * 4.0 * 0.5 = 200 W` "
            "(`400 VA` is apparent power `S`, and `346 VAR` is reactive power `Q`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 231 Unit 1: eee231-synchronous-sequential-fsms (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "question_text": "How do the output equations of Moore and Mealy Finite State Machines differ?",
        "code_snippet": None,
        "option_a": "Moore outputs depend only on the current state, whereas Mealy outputs depend on both the current state and current inputs",
        "option_b": "Mealy outputs depend only on the current state, whereas Moore outputs depend on inputs",
        "option_c": "Moore machines require no clock signal whereas Mealy machines are clocked",
        "option_d": "Mealy machines always require twice as many flip-flops as Moore machines",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In a Moore FSM, outputs are functions `Z = g(S)` of state registers alone; in a Mealy FSM, `Z = g(S, X)` "
            "combines state registers with live external inputs."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "question_text": (
            "How many D flip-flops are needed to encode a `9`-state FSM using minimal binary encoding versus one-hot encoding?"
        ),
        "code_snippet": None,
        "option_a": "3 binary vs 9 one-hot",
        "option_b": "4 binary vs 9 one-hot",
        "option_c": "4 binary vs 8 one-hot",
        "option_d": "9 binary vs 4 one-hot",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`3` flip-flops encode at most `2^3 = 8 < 9` states, so minimal binary encoding requires `ceil(log_2 9) = 4` "
            "flip-flops, while one-hot dedicates `1` flip-flop per state (`9` total)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "question_text": (
            "An OVERLAPPING serial bit-sequence detector asserts `Z = 1` whenever the last three input bits equal `101`. "
            "For the 5-bit input stream `1, 0, 1, 0, 1`, what output sequence `Z` is produced?"
        ),
        "code_snippet": "Input X (cycle 1..5): 1   0   1   0   1",
        "option_a": "0, 0, 1, 0, 0",
        "option_b": "0, 1, 0, 1, 0",
        "option_c": "0, 0, 1, 0, 1",
        "option_d": "0, 0, 0, 1, 1",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Cycle 3 completes the first `101` (`Z = 1`), and because overlapping reuse keeps the trailing `1` as the "
            "prefix of the next match, cycles 3–5 (`1, 0, 1`) trigger a second `Z = 1` at cycle 5 (`0, 0, 1, 0, 1`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "question_text": (
            "A 2-bit synchronous FSM `(Q_1, Q_0)` with D flip-flops uses `D_1 = Q_0` and `D_0 = Q_1'`. "
            "Starting from `(Q_1, Q_0) = 00`, what state sequence occurs over the next four clock edges?"
        ),
        "code_snippet": "D_1 = Q_0,   D_0 = ~Q_1,   Initial state: Q_1 Q_0 = 00",
        "option_a": "00 -> 01 -> 10 -> 11 -> 00",
        "option_b": "00 -> 10 -> 11 -> 01 -> 00",
        "option_c": "00 -> 01 -> 00 -> 01 -> 00",
        "option_d": "00 -> 01 -> 11 -> 10 -> 00",
        "correct_option": AnswerOption.D,
        "explanation": (
            "From `00`: `(0, 1) -> 01`; from `01`: `(1, 1) -> 11`; from `11`: `(1, 0) -> 10`; "
            "from `10`: `(0, 0) -> 00` (a 4-state Johnson twisted-ring cycle)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "question_text": "When are two states `S_a` and `S_b` of a completely specified deterministic FSM equivalent (mergeable)?",
        "code_snippet": None,
        "option_a": "Whenever they have the same outgoing transitions for input X = 0",
        "option_b": "If and only if for every input combination they produce identical outputs AND transition to equivalent next states",
        "option_c": "Whenever their binary state codes differ in only 1 bit",
        "option_d": "Only in Moore machines, never in Mealy machines",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Partition refinement merges `S_a` and `S_b` iff no input sequence can distinguish their outputs, which "
            "holds iff immediate outputs match on every input and all successor pairs also lie in equivalent classes."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee231-synchronous-sequential-fsms",
        "question_text": (
            "A `5`-state controller is implemented with `3` D flip-flops (`8` physical state patterns) using don't-cares "
            "`X` on the `3` unused codes (`101, 110, 111`). What reliability hazard must be checked after K-map minimization?"
        ),
        "code_snippet": None,
        "option_a": "Setup time automatically doubles when fewer than 8 states are used",
        "option_b": "The 3 unused codes consume static short-circuit current",
        "option_c": "Power-up or single-event noise could enter `101..111` and become trapped in a dead lock-up cycle that never returns to a valid state",
        "option_d": "Don't-care minimization converts D flip-flops into SR latches",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Assigning `X` to unused state rows optimizes gate count, but if minimized transitions form a closed loop "
            "among `101, 110, 111`, a glitch can hang the controller permanently unless recovery transitions lead back to `RESET`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 231 Unit 2: eee231-registers-counters-memories (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "eee231-registers-counters-memories",
        "question_text": (
            "A 4-bit binary up-counter (`MOD-16`) is driven by a `32 MHz` clock. What is the toggling frequency of its MSB output `Q_3`?"
        ),
        "code_snippet": None,
        "option_a": "8.0 MHz",
        "option_b": "4.0 MHz",
        "option_c": "16.0 MHz",
        "option_d": "2.0 MHz",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Each binary counter bit divides the frequency by `2`, so `Q_3` (the 4th stage) completes one full period "
            "every `2^4 = 16` clock cycles: `32 MHz / 16 = 2.0 MHz`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "question_text": "How many address lines and data lines are required by a `64K x 16` (`65,536` words of `16` bits) SRAM chip?",
        "code_snippet": None,
        "option_a": "16 address lines and 16 data lines",
        "option_b": "10 address lines and 16 data lines",
        "option_c": "16 address lines and 8 data lines",
        "option_d": "20 address lines and 16 data lines",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Since `64K = 64 * 1024 = 2^6 * 2^10 = 2^16` addressable words, selecting a unique word requires `16` "
            "address lines (`A_15..A_0`), and each word transfers `16` parallel data bits."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "question_text": "Why are synchronous binary counters preferred over asynchronous ripple counters in high-speed digital systems?",
        "code_snippet": None,
        "option_a": "Ripple counters cannot count past 4 bits",
        "option_b": "In a ripple counter, flip-flop outputs clock subsequent stages sequentially, accumulating `N * t_cq` delay and transient decoding glitches",
        "option_c": "Synchronous counters require zero combinational gates between stages",
        "option_d": "Ripple counters require periodic DRAM refresh cycles",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Synchronous counters clock all flip-flops simultaneously (`1 * t_cq` output delay), whereas a ripple chain "
            "propagates carries sequentially through `N` flip-flops, limiting clock rate and creating transient false states."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "question_text": "What is the role of the high-impedance (`Hi-Z`) state in tri-state bus buffers sharing a common CPU data bus?",
        "code_snippet": None,
        "option_a": "It pulls the bus to half of VDD (`0.5 * VDD`) to save power",
        "option_b": "It latches the previous bit indefinitely without flip-flops",
        "option_c": "It electrically disconnects inactive drivers (`OE = 0`) so exactly one enabled device drives the shared bus without short-circuit contention",
        "option_d": "It doubles the clock frequency of SRAM reads",
        "correct_option": AnswerOption.C,
        "explanation": (
            "When `OE = 0`, both pull-up and pull-down transistors turn off (`Hi-Z`), allowing multiple registers/memories "
            "to share one wire bus safely as long as at most one `OE` is asserted per cycle."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "question_text": "Which architectural comparison between Static RAM (SRAM) and Dynamic RAM (DRAM) is accurate?",
        "code_snippet": None,
        "option_a": "SRAM uses cross-coupled 6T CMOS latches (fast, no refresh, used for caches), whereas DRAM stores charge on 1T1C cells requiring periodic refresh (dense, used for main memory)",
        "option_b": "DRAM uses 6 transistors per bit and is faster than L1 SRAM cache",
        "option_c": "SRAM is non-volatile like Flash ROM, whereas DRAM is volatile",
        "option_d": "SRAM requires destructive reads followed by write-back refresh every 64 ms",
        "correct_option": AnswerOption.A,
        "explanation": (
            "6T SRAM retains data statically while powered without refresh (ideal for fast CPU caches), whereas 1T1C "
            "DRAM achieves much higher bit density at the cost of capacitor leakage refresh and destructive sense-amp reads."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee231-registers-counters-memories",
        "question_text": "What is the maximum non-zero cycle length produced by an `n`-bit maximal-length Linear Feedback Shift Register (LFSR) with XOR taps?",
        "code_snippet": None,
        "option_a": "2^n",
        "option_b": "2 * n",
        "option_c": "n^2 - 1",
        "option_d": "2^n - 1 (all states except the all-zeros lock-up state)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "With pure XOR feedback, `00...0` feeds `0` back into itself forever, so a primitive-polynomial `n`-bit "
            "LFSR cycles through all `2^n - 1` non-zero bit patterns."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 231 Unit 3: eee231-rtl-hdl-datapath-design (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "question_text": "Which Verilog assignment coding rule prevents simulation/synthesis race conditions in RTL design?",
        "code_snippet": None,
        "option_a": "Use non-blocking `<=` in combinational `always @(*)` and blocking `=` in `always @(posedge clk)`",
        "option_b": "Use blocking `=` everywhere so statements execute sequentially",
        "option_c": "Use blocking `=` in combinational `always @(*)` blocks and non-blocking `<=` in clocked `always @(posedge clk)` sequential blocks",
        "option_d": "`assign` continuous statements can only be written inside `always @(posedge clk)`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Standard synthesizable RTL uses `=` for combinational logic and non-blocking `<=` for edge-triggered "
            "registers so all flip-flops sample pre-clock-edge inputs deterministically."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "question_text": "What hardware element does an FPGA synthesis tool infer from this incomplete combinational Verilog block?",
        "code_snippet": (
            "always @(*) begin\n"
            "    if (en)\n"
            "        y = d;\n"
            "end"
        ),
        "option_a": "A purely combinational AND gate `y = en & d`",
        "option_b": "A positive-edge-triggered D flip-flop",
        "option_c": "A tri-state buffer driving Hi-Z when `en == 0`",
        "option_d": "An unintended level-sensitive D latch (to remember `y` when `en == 0`)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Omitting `else` in `always @(*)` requires `y` to retain its previous value whenever `en == 0`, forcing "
            "synthesis to infer a transparent latch."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "question_text": "What 8-bit binary result is produced by an **arithmetic right shift** by `2` positions on signed `8'b11010000` (`-48`)?",
        "code_snippet": "signed [7:0] x = 8'sb1101_0000; // -48\nsigned [7:0] y = x >>> 2;",
        "option_a": "8'b11110100 (-12)",
        "option_b": "8'b00110100 (+52)",
        "option_c": "8'b01000000 (+64)",
        "option_d": "8'b10010100 (-108)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Arithmetic right shift (`>>>` on a `signed` vector) replicates the MSB sign bit (`1`), shifting `1101_0000` "
            "to `1111_0100` (`-48 / 4 = -12`), whereas logical `>>` zero-fills to `0011_0100`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "question_text": "How do modern SRAM-based FPGAs physically implement arbitrary 4-input or 6-input combinational logic functions?",
        "code_snippet": None,
        "option_a": "By blowing irreversible metal fuses on every compile",
        "option_b": "By storing the function's truth table inside programmable SRAM Look-Up Tables (LUTs) within Configurable Logic Blocks (CLBs)",
        "option_c": "By microcoding a single 8-bit CPU to emulate one gate per millisecond",
        "option_d": "By rewiring discrete external 7400-series TTL chips",
        "correct_option": AnswerOption.B,
        "explanation": (
            "A `k`-input FPGA LUT is a `2^k x 1` SRAM table indexed by the `k` logic inputs, capable of realizing any "
            "Boolean function of `k` variables with uniform LUT delay."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "question_text": (
            "Suppose registers initially hold `a = 8'd5` and `b = 8'd9` before a rising clock edge. What are `(a, b)` "
            "after one `posedge clk` in the two Verilog snippets below?"
        ),
        "code_snippet": (
            "// Snippet 1 (non-blocking):        // Snippet 2 (blocking):\n"
            "always @(posedge clk) begin         always @(posedge clk) begin\n"
            "    a <= b;                             a = b;\n"
            "    b <= a;                             b = a;\n"
            "end                                 end"
        ),
        "option_a": "Both snippets produce (9, 5)",
        "option_b": "Snippet 1 produces (9, 9); Snippet 2 produces (9, 5)",
        "option_c": "Both snippets produce (9, 9)",
        "option_d": "Snippet 1 swaps cleanly to (9, 5); Snippet 2 overwrites both to (9, 9)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Non-blocking `<=` evaluates both RHS values (`b=9, a=5`) before updating any LHS, swapping `(a, b)` to `(9, 5)`. "
            "Blocking `=` updates `a` to `9` immediately, so `b = a` also receives `9`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee231-rtl-hdl-datapath-design",
        "question_text": (
            "In a 4-bit two's-complement ALU computing `A - B` as `A + (~B) + 1`, `A = 4'b0110` (`+6`) and `B = 4'b0110` (`+6`). "
            "What are the 4-bit result and ALU flags `(Z, N, C_out, V)`?"
        ),
        "code_snippet": "0110 + 1001 + 1 = 1_0000 (carry-out = 1, 4-bit sum = 0000)",
        "option_a": "Result = 0000,   Z = 1, N = 0, C_out = 1, V = 0",
        "option_b": "Result = 0000,   Z = 0, N = 0, C_out = 1, V = 1",
        "option_c": "Result = 0001,   Z = 0, N = 0, C_out = 0, V = 0",
        "option_d": "Result = 0000,   Z = 1, N = 1, C_out = 0, V = 0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`0110 + 1001 + 1 = 1_0000`: the 4-bit sum is `0000` (`Z = 1`, `N = sum[3] = 0`), carry-out `C_out = 1` "
            "(indicating no borrow in `A - B`), and signed overflow `V = 0` (`+6 - (+6) = 0`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 214 Unit 1: math214-first-order-odes (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "math214-first-order-odes",
        "question_text": "How is the differential equation `x^2 * y'' + sin(x) * y' - 3y = e^x` classified?",
        "code_snippet": None,
        "option_a": "Second-order linear nonhomogeneous ODE",
        "option_b": "Second-order nonlinear ODE (because of sin(x) and x^2)",
        "option_c": "First-order linear ODE",
        "option_d": "Second-order linear homogeneous ODE",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The highest derivative is `y''` (order 2), the dependent variable `y` and its derivatives `y', y''` appear "
            "only to the first power without products (linear, regardless of `x^2` or `sin(x)`), and `e^x != 0` makes it nonhomogeneous."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "question_text": "Solve the separable initial value problem `dy/dx = 2x * y^2` with `y(0) = 1`, and evaluate `y(1/2)`.",
        "code_snippet": None,
        "option_a": "5/4",
        "option_b": "4/3",
        "option_c": "2",
        "option_d": "3/4",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Separating `y^(-2) dy = 2x dx` gives `-1/y = x^2 + C`. From `y(0) = 1`, `C = -1`, so `y(x) = 1 / (1 - x^2)` "
            "and `y(1/2) = 1 / (3/4) = 4/3`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "question_text": "What is the integrating factor `mu(x)` (for `x > 0`) after putting `x * y' + 3y = 5x^2` into standard linear form?",
        "code_snippet": None,
        "option_a": "e^(3x)",
        "option_b": "3 * ln(x)",
        "option_c": "x^3",
        "option_d": "x^(-3)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Dividing by `x` yields standard form `y' + (3/x) y = 5x`, so `mu(x) = exp(∫ (3/x) dx) = exp(3 ln x) = x^3` "
            "(forgetting to divide by `x` wrongly gives `e^(3x)`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "question_text": "For what constant `k` is `(3x^2 * y + 2) dx + (k * x^3 + 4y) dy = 0` an exact differential equation?",
        "code_snippet": None,
        "option_a": "k = 3",
        "option_b": "k = 0",
        "option_c": "k = 2",
        "option_d": "k = 1",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Exactness requires `dM/dy = dN/dx`: `d/dy(3x^2 y + 2) = 3x^2` and `d/dx(k x^3 + 4y) = 3 k x^2`, which match iff `k = 1`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "question_text": "Which change of dependent variable transforms the Bernoulli ODE `y' + P(x) * y = Q(x) * y^4` into a linear ODE?",
        "code_snippet": None,
        "option_a": "v = y^4",
        "option_b": "v = y^(-3)",
        "option_c": "v = y / x",
        "option_d": "v = ln(y)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "For `y' + P(x) y = Q(x) y^n` with `n = 4`, substituting `v = y^(1 - n) = y^(-3)` (`v' = -3 y^(-4) y'`) "
            "produces the linear equation `v' - 3 P(x) v = -3 Q(x)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math214-first-order-odes",
        "question_text": "For the autonomous logistic ODE `dy/dt = y * (4 - y)`, classify the two equilibrium solutions `y = 0` and `y = 4`.",
        "code_snippet": None,
        "option_a": "Both y = 0 and y = 4 are asymptotically stable",
        "option_b": "y = 0 is asymptotically stable and y = 4 is unstable",
        "option_c": "y = 0 is unstable and y = 4 is asymptotically stable",
        "option_d": "y = 0 is semi-stable and y = 4 is unstable",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`f(y) = y(4 - y)` is negative for `y < 0`, positive on `(0, 4)`, and negative for `y > 4`: trajectories "
            "diverge away from `y = 0` (unstable) and converge toward `y = 4` from both sides (asymptotically stable)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 214 Unit 2: math214-second-order-linear-odes (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "math214-second-order-linear-odes",
        "question_text": "What is the general solution of `y'' - 5y' + 6y = 0`?",
        "code_snippet": None,
        "option_a": "y(x) = c_1 e^(-2x) + c_2 e^(-3x)",
        "option_b": "y(x) = c_1 e^(6x) + c_2 e^(-x)",
        "option_c": "y(x) = (c_1 + c_2 x) e^(2x)",
        "option_d": "y(x) = c_1 e^(2x) + c_2 e^(3x)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "The characteristic equation `r^2 - 5r + 6 = (r - 2)(r - 3) = 0` has distinct real roots `r = 2, 3`, "
            "yielding `y(x) = c_1 e^(2x) + c_2 e^(3x)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "question_text": "What is the general solution of `y'' + 6y' + 9y = 0`?",
        "code_snippet": None,
        "option_a": "y(x) = c_1 e^(-3x) + c_2 x * e^(-3x)",
        "option_b": "y(x) = c_1 e^(-3x) + c_2 e^(3x)",
        "option_c": "y(x) = c_1 cos(3x) + c_2 sin(3x)",
        "option_d": "y(x) = c_1 e^(-3x)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`r^2 + 6r + 9 = (r + 3)^2 = 0` has a repeated root `r = -3`, so reduction of order supplies the second "
            "independent solution `x * e^(-3x)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "question_text": "What is the real-valued general solution of `y'' - 4y' + 13y = 0`?",
        "code_snippet": None,
        "option_a": "y(x) = e^(-2x) * (c_1 cos(3x) + c_2 sin(3x))",
        "option_b": "y(x) = e^(2x) * (c_1 cos(3x) + c_2 sin(3x))",
        "option_c": "y(x) = c_1 e^(2x) + c_2 e^(3x)",
        "option_d": "y(x) = e^(3x) * (c_1 cos(2x) + c_2 sin(2x))",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`r = (4 +- sqrt(16 - 52)) / 2 = 2 +- 3i` (`alpha = 2, beta = 3`), giving `e^(2x)(c_1 cos(3x) + c_2 sin(3x))`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "question_text": "What is the Wronskian `W(y_1, y_2)(x)` of `y_1(x) = e^x` and `y_2(x) = x * e^x`?",
        "code_snippet": None,
        "option_a": "0",
        "option_b": "e^x",
        "option_c": "e^(2x)",
        "option_d": "(2x + 1) * e^(2x)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`W = y_1 y_2' - y_1' y_2 = e^x * (x + 1)e^x - e^x * (x e^x) = e^(2x) != 0`, confirming linear independence for all `x`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "question_text": (
            "Using the Method of Undetermined Coefficients, what trial particular solution form `y_p(x)` is required "
            "for `y'' - 3y' + 2y = 5 * e^(2x)`?"
        ),
        "code_snippet": None,
        "option_a": "y_p(x) = A * x * e^(2x)",
        "option_b": "y_p(x) = A * e^(2x)",
        "option_c": "y_p(x) = (A * x + B) * e^(2x)",
        "option_d": "y_p(x) = A * x^2 * e^(2x)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Homogeneous roots of `r^2 - 3r + 2 = 0` are `r = 1` and `r = 2`. Because `e^(2x)` matches simple root `r = 2` "
            "(multiplicity `1`), `A e^(2x)` is annihilated by the LHS and must be multiplied by `x^1`: `y_p(x) = A * x * e^(2x)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math214-second-order-linear-odes",
        "question_text": "What is the general solution for `x > 0` of the Cauchy-Euler equation `x^2 * y'' - 2x * y' + 2y = 0`?",
        "code_snippet": "Trial: y = x^m   =>   m(m - 1) - 2m + 2 = 0",
        "option_a": "y(x) = c_1 e^x + c_2 e^(2x)",
        "option_b": "y(x) = c_1 x + c_2 x * ln(x)",
        "option_c": "y(x) = c_1 x^(-1) + c_2 x^2",
        "option_d": "y(x) = c_1 x + c_2 x^2",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Substituting `y = x^m` gives indicial equation `m^2 - 3m + 2 = (m - 1)(m - 2) = 0`, yielding `y(x) = c_1 x + c_2 x^2`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 214 Unit 3: math214-laplace-systems (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "math214-laplace-systems",
        "question_text": "What is the Laplace transform `L{3 * e^(4t) + 2}` for `s > 4`?",
        "code_snippet": None,
        "option_a": "3 / (s + 4) + 2 / s",
        "option_b": "3 / (s - 4) + 2",
        "option_c": "3 / (s - 4) + 2 / s",
        "option_d": "3 / (s - 4)^2 + 2 / s^2",
        "correct_option": AnswerOption.C,
        "explanation": (
            "By linearity, `L{e^(a*t)} = 1 / (s - a)` (`s > a`) and `L{1} = 1 / s` (`s > 0`), giving `3 / (s - 4) + 2 / s`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "question_text": "Using the First Shifting Theorem, what is `L{e^(-2t) * sin(5t)}`?",
        "code_snippet": None,
        "option_a": "s / ((s + 2)^2 + 25)",
        "option_b": "5 / ((s - 2)^2 + 25)",
        "option_c": "5 / (s^2 + 25)",
        "option_d": "5 / ((s + 2)^2 + 25)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Since `L{sin(5t)} = 5 / (s^2 + 25)`, multiplying by `e^(-2t)` shifts `s -> s + 2`, yielding `5 / ((s + 2)^2 + 25)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "question_text": "What is the inverse Laplace transform `f(t) = L^(-1){6 / (s * (s + 3))}` for `t >= 0`?",
        "code_snippet": "6 / (s * (s + 3)) = 2 / s - 2 / (s + 3)",
        "option_a": "2 - 2 * e^(-3t)",
        "option_b": "6 - 6 * e^(-3t)",
        "option_c": "2 + 2 * e^(-3t)",
        "option_d": "2 * e^(3t) - 2",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Inverting term-by-term from `2/s - 2/(s + 3)` gives `f(t) = 2 - 2 * e^(-3t)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "question_text": "Solving `y'' + 4y = 0` with `y(0) = 3` and `y'(0) = 0` via Laplace transform gives what algebraic expression for `Y(s)`?",
        "code_snippet": "Recall: L{y''} = s^2 * Y(s) - s * y(0) - y'(0)",
        "option_a": "Y(s) = 3 / (s^2 + 4)",
        "option_b": "Y(s) = 3s / (s^2 + 4)",
        "option_c": "Y(s) = 3s / (s^2 - 4)",
        "option_d": "Y(s) = (3s + 4) / (s^2 + 4)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`(s^2 Y(s) - 3s - 0) + 4 Y(s) = 0 => (s^2 + 4) Y(s) = 3s => Y(s) = 3s / (s^2 + 4)` (whose inverse is `3 cos(2t)`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "question_text": "Using the Second Shifting Theorem (`u(t - a)` Heaviside step), what is `L^(-1){e^(-3s) / s^2}`?",
        "code_snippet": None,
        "option_a": "t * u(t - 3)",
        "option_b": "e^(-3t) * t",
        "option_c": "(t + 3) * u(t - 3)",
        "option_d": "(t - 3) * u(t - 3)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`L^(-1){e^(-a*s) F(s)} = f(t - a) u(t - a)`. Since `L^(-1){1 / s^2} = t`, shifting by `a = 3` yields `(t - 3) * u(t - 3)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math214-laplace-systems",
        "question_text": "Classify the equilibrium `(0, 0)` of the planar linear ODE system `x' = A x` for `A = [[-1, 4], [0, -3]]`.",
        "code_snippet": None,
        "option_a": "Asymptotically stable nodal sink (eigenvalues lambda = -1 and lambda = -3)",
        "option_b": "Unstable saddle point",
        "option_c": "Stable spiral sink",
        "option_d": "Unstable nodal source",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Upper-triangular `A` has distinct negative real eigenvalues `lambda_1 = -1` and `lambda_2 = -3`, so every "
            "trajectory decays exponentially (`e^(-t)` and `e^(-3t)`) toward `(0, 0)` without spiraling — a nodal sink."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
