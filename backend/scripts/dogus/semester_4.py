"""Semester 4 Doğuş University Computer Engineering curriculum seed data.

Covers the five Semester 4 technical compulsory courses in the `curYil=3146` plan:
  - COME 214 Programming Language Concepts (BNF/parsing, binding/scope/types, subprograms & functional/logic paradigms)
  - COME 218 Data Structures and Algorithms (lists/stacks/queues, BST/AVL/heaps/hashing, graphs/MST/shortest paths/sorting)
  - COME 226 Computer Organization and Architecture (IEEE-754 & RISC-V/MIPS ISA, single-cycle & 5-stage pipelining, caches & virtual memory)
  - EEE 222 Electronic Circuits I (PN diodes & rectifiers/Zener, BJT DC biasing & hybrid-pi amplifiers, MOSFET biasing & CMOS)
  - STAT 208 Basic Engineering Probability and Statistics (axioms & Bayes, random variables & CLT, CIs/t-tests/MLE)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 214: Programming Language Concepts (1411..1413) ---
    {
        "slug": "come214-syntax-bnf-parsing",
        "name": "COME 214: Formal Syntax, BNF/EBNF Grammars & Parsing",
        "description": (
            "Lexical scanning vs syntax analysis, Backus-Naur Form (BNF/EBNF), parse trees and "
            "abstract syntax trees, operator precedence/associativity, grammar ambiguity, LL(1) "
            "recursive-descent parsing, and axiomatic weakest-precondition semantics."
        ),
        "display_order": 1411,
        "prereqs": ["come107-java-methods-arrays"],
    },
    {
        "slug": "come214-names-binding-scope-types",
        "name": "COME 214: Names, Binding Times, Scope Rules & Type Systems",
        "description": (
            "Identifier attributes (l-value vs r-value), static/stack-dynamic/heap-dynamic "
            "storage lifetimes, lexical (static) vs dynamic scoping, name vs structural type "
            "equivalence, row-major memory layout, dangling pointers, and garbage collection."
        ),
        "display_order": 1412,
        "prereqs": ["come214-syntax-bnf-parsing"],
    },
    {
        "slug": "come214-subprograms-paradigms",
        "name": "COME 214: Subprogram Activation Records, Closures & Paradigms",
        "description": (
            "Parameter-passing modes (value, reference, value-result, name), call-stack activation "
            "records with static and dynamic links, closures, tail-call optimization, pure "
            "functional higher-order pipelines, and Prolog unification/backtracking."
        ),
        "display_order": 1413,
        "prereqs": ["come214-names-binding-scope-types"],
    },
    # --- COME 218: Data Structures and Algorithms (1421..1423) ---
    {
        "slug": "come218-linear-structures",
        "name": "COME 218: Dynamic Arrays, Linked Lists, Stacks & Queues",
        "description": (
            "Amortized resizing-array analysis, singly and doubly linked list pointer invariants, "
            "LIFO stack expression evaluation and monotonic stacks, and circular-buffer FIFO "
            "queues and deques."
        ),
        "display_order": 1421,
        "prereqs": ["come108-java-searching-sorting"],
    },
    {
        "slug": "come218-trees-heaps-hashing",
        "name": "COME 218: Binary Search Trees, AVL Rotations, Heaps & Hashing",
        "description": (
            "Binary tree traversals, BST ordered operations, AVL balance factors and LL/RR/LR/RL "
            "rotations, O(n) binary heap construction and priority queues, and separate-chaining "
            "vs linear-probing hash tables."
        ),
        "display_order": 1422,
        "prereqs": ["come218-linear-structures"],
    },
    {
        "slug": "come218-graphs-sorting",
        "name": "COME 218: Graph Traversals, Shortest Paths, MSTs & Sorting Bounds",
        "description": (
            "Adjacency list vs matrix representations, BFS/DFS edge classification and cycle "
            "detection, DAG topological sorting, Dijkstra shortest paths, Kruskal/Prim MSTs, "
            "and Omega(n log n) comparison-sorting lower bounds."
        ),
        "display_order": 1423,
        "prereqs": ["come218-trees-heaps-hashing"],
    },
    # --- COME 226: Computer Organization and Architecture (RISC-V / MIPS, 1431..1433) ---
    {
        "slug": "come226-data-rep-isa",
        "name": "COME 226: IEEE-754 Arithmetic & RISC-V / MIPS Instruction Set Architecture",
        "description": (
            "Two's-complement overflow, IEEE-754 single/double floating-point encoding, endianness, "
            "RISC-V/MIPS register conventions, R/I/S/B/U/J instruction formats, load/store "
            "addressing, PC-relative branching, and stack-frame procedure calls."
        ),
        "display_order": 1431,
        "prereqs": ["eee231-rtl-hdl-datapath-design"],
    },
    {
        "slug": "come226-datapath-pipelining",
        "name": "COME 226: Single-Cycle Datapath, 5-Stage Pipelining & Hazard Forwarding",
        "description": (
            "CPU performance equation (IC * CPI * T_clk), single-cycle datapath and control truth "
            "tables, 5-stage IF/ID/EX/MEM/WB pipelining, structural/data/control hazards, ALU "
            "forwarding, load-use stalls, and 2-bit dynamic branch prediction."
        ),
        "display_order": 1432,
        "prereqs": ["come226-data-rep-isa"],
    },
    {
        "slug": "come226-memory-hierarchy-caches",
        "name": "COME 226: Cache Organization, AMAT & Virtual Memory Paging",
        "description": (
            "Temporal and spatial locality, direct-mapped and set-associative cache tag/index/offset "
            "geometry, LRU replacement, write-through vs write-back dirty bits, multi-level AMAT, "
            "hierarchical page tables, and TLB address translation."
        ),
        "display_order": 1433,
        "prereqs": ["come226-datapath-pipelining"],
    },
    # --- EEE 222: Electronic Circuits I (1441..1443) ---
    {
        "slug": "eee222-diodes-rectifiers",
        "name": "EEE 222: PN Junction Diodes, Rectifiers, Clippers & Zener Regulators",
        "description": (
            "PN-junction depletion physics, exponential Shockley vs constant-voltage-drop diode "
            "models, small-signal dynamic resistance, half-wave and full-wave bridge rectifiers "
            "with capacitive ripple filtering, clippers/clampers, and Zener shunt regulators."
        ),
        "display_order": 1441,
        "prereqs": ["eee201-thevenin-norton-superposition"],
    },
    {
        "slug": "eee222-bjt-biasing-amplifiers",
        "name": "EEE 222: BJT DC Q-Point Biasing & Small-Signal Hybrid-Pi Amplifiers",
        "description": (
            "NPN/PNP cutoff, forward-active, and saturation regimes, voltage-divider emitter-degenerated "
            "DC biasing, hybrid-pi transconductance (g_m, r_pi, r_o), and midband gain/impedance of "
            "common-emitter, common-base, and emitter-follower stages."
        ),
        "display_order": 1442,
        "prereqs": ["eee222-diodes-rectifiers"],
    },
    {
        "slug": "eee222-mosfet-biasing-amplifiers",
        "name": "EEE 222: MOSFET Characteristics, Biasing, CS Amplifiers & CMOS Logic",
        "description": (
            "Enhancement MOSFET threshold and overdrive voltage, cutoff/triode/saturation I-V "
            "laws, channel-length modulation, DC Q-point design, small-signal common-source and "
            "source-degenerated amplifiers, and complementary CMOS inverter operation."
        ),
        "display_order": 1443,
        "prereqs": ["eee222-bjt-biasing-amplifiers"],
    },
    # --- STAT 208: Basic Engineering Probability and Statistics (1451..1453) ---
    {
        "slug": "stat208-probability-bayes",
        "name": "STAT 208: Probability Axioms, System Reliability & Bayes' Theorem",
        "description": (
            "Sample spaces, Kolmogorov axioms, inclusion-exclusion, conditional probability, "
            "statistical independence, series-parallel engineering reliability, Law of Total "
            "Probability, Bayes' theorem, and continuous PDF normalization."
        ),
        "display_order": 1451,
        "prereqs": ["math111-integrals-ftc"],
    },
    {
        "slug": "stat208-random-variables-distributions",
        "name": "STAT 208: Discrete/Continuous Distributions & Central Limit Theorem",
        "description": (
            "Expectation, variance, and covariance of random variables, Binomial, Geometric, and "
            "Poisson models, Uniform, Exponential (memoryless), and Normal distributions, and "
            "Central Limit Theorem sampling approximations."
        ),
        "display_order": 1452,
        "prereqs": ["stat208-probability-bayes"],
    },
    {
        "slug": "stat208-estimation-hypothesis-tests",
        "name": "STAT 208: Point Estimation, Confidence Intervals & Hypothesis Testing",
        "description": (
            "Unbiased estimators, Bessel's s^2 correction, Maximum Likelihood Estimation (MLE), "
            "z and Student-t confidence intervals, sample-size planning, Type I/II errors, "
            "statistical power, and one/two-sided p-value tests."
        ),
        "display_order": 1453,
        "prereqs": ["stat208-random-variables-distributions"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 214 Unit 1: come214-syntax-bnf-parsing (5 EN + 2 TR) ---
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "title": "Context-Free Grammars, BNF Derivations & Parse Trees Explained",
        "description": (
            "Walks through terminal vs non-terminal symbols, leftmost/rightmost derivations, "
            "parse trees, and syntactic ambiguity."
        ),
        "external_url": "https://www.youtube.com/watch?v=o1na5abkywQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "title": "Crafting Interpreters Ch. 5: Context-Free Grammars & Abstract Syntax Trees",
        "description": (
            "Contrasts regular lexical grammars with context-free BNF rules and builds typed "
            "AST nodes for expression hierarchies."
        ),
        "external_url": "https://craftinginterpreters.com/representing-code.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "title": "Crafting Interpreters Ch. 6: Recursive-Descent Parsing, Precedence & Associativity",
        "description": (
            "Stratifies ambiguous expression grammars by precedence and left/right associativity "
            "and implements an LL(1) recursive-descent parser."
        ),
        "external_url": "https://craftinginterpreters.com/parsing-expressions.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "title": "Crafting Interpreters Appendix I: Complete Formal Lexical & Syntactic Grammar",
        "description": (
            "Full EBNF specification of declarations, statements, dangling-else resolution, "
            "and expression precedence levels."
        ),
        "external_url": "https://craftinginterpreters.com/appendix-i.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "title": "MIT 6.004 Chapter 11 Worksheet: Compilers, ASTs & Expression Code Generation",
        "description": (
            "MIT practice problems on parsing expressions, AST traversal order, and "
            "compiling structured control flow."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c11/c11s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "title": "Starlang Yazılım Programlama Dilleri Kavramları Ders 01: Dillerin Değerlendirilmesi",
        "description": (
            "Okunabilirlik, yazılabilirlik, güvenilirlik ölçütleri ile derleme ve yorumlama "
            "aşamalarını anlatan Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=ecu7EXrlvbA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 28,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "title": "Starlang Yazılım Programlama Dilleri Kavramları Ders 02: Sentaks, BNF ve Semantik",
        "description": (
            "BNF/EBNF gramer kuralları, türetim ağaçları, belirsizlik (ambiguity) ve semantik "
            "tanımlama yöntemlerini işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=WcuI3iLMc0o",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 32,
    },
    # --- COME 214 Unit 2: come214-names-binding-scope-types (5 EN + 2 TR) ---
    {
        "topic_slug": "come214-names-binding-scope-types",
        "title": "Programming Language Semantics: Lexical (Static) vs. Dynamic Scope",
        "description": (
            "Traces nonlocal identifier lookup under lexical closures versus caller-chain "
            "dynamic scoping."
        ),
        "external_url": "https://www.youtube.com/watch?v=s9kiXx0cSb4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "title": "Crafting Interpreters Ch. 8: Environments, Variable State & Nested Block Scope",
        "description": (
            "Builds chained lexical environments supporting variable shadowing and nested "
            "block lifetimes."
        ),
        "external_url": "https://craftinginterpreters.com/statements-and-state.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "title": "Crafting Interpreters Ch. 11: Static Name Resolution & Binding Pass",
        "description": (
            "Shows why mutable environments subtly violate lexical scope unless a static "
            "resolution pass precomputes lexical hop distances."
        ),
        "external_url": "https://craftinginterpreters.com/resolving-and-binding.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "title": "Crafting Interpreters Ch. 18: Tagged Unions, Static vs. Dynamic Type Checking",
        "description": (
            "Examines in-memory value representations, type tags, runtime type errors, and "
            "implicit coercions."
        ),
        "external_url": "https://craftinginterpreters.com/types-of-values.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "title": "Crafting Interpreters Ch. 22: Stack-Allocated Local Variable Scope Lab",
        "description": (
            "Hands-on bytecode compiler walkthrough mapping block-scoped local variables "
            "directly onto deterministic stack slots."
        ),
        "external_url": "https://craftinginterpreters.com/local-variables.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "title": "Starlang Yazılım: Programlama Dilleri, Bellek Bağlama ve Tip Sistemlerine Giriş",
        "description": (
            "Değişken bağlama zamanları, statik/dinamik tip denetimi ve derleyici-yorumlayıcı "
            "farklarını özetleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=8YRT_-QUWA4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "title": "Starlang Yazılım Biçimsel Diller: Alfabeler, Dizgiler ve Biçimsel Tanımlar",
        "description": (
            "Tanıtıcı ve dizgi tanımlamalarında kullanılan biçimsel alfabe ve durum "
            "kurallarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=1k0suVOg1lo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- COME 214 Unit 3: come214-subprograms-paradigms (5 EN + 2 TR) ---
    {
        "topic_slug": "come214-subprograms-paradigms",
        "title": "Functional Programming Paradigm: Immutability, Pure Functions & Higher-Order Combinators",
        "description": (
            "Introduces referential transparency, first-class functions, `map`/`filter`/`fold`, "
            "and tail recursion."
        ),
        "external_url": "https://www.youtube.com/watch?v=8z_bUIl_uPo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "title": "Declarative Logic Programming with Prolog: Horn Clauses, Unification & Backtracking",
        "description": (
            "Explains Prolog facts, rules, logical variables, unification, and depth-first "
            "search with backtracking."
        ),
        "external_url": "https://www.youtube.com/watch?v=O0s45P3Ix9g",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "title": "The Scheme Programming Language (TSPL4) Ch. 2: Lambda, Lists & Tail Recursion",
        "description": (
            "Classic open-access textbook chapter teaching `cons`/`car`/`cdr`, `lambda` "
            "abstractions, `let` bindings, and tail-recursive accumulators."
        ),
        "external_url": "https://www.scheme.com/tspl4/start.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "title": "Crafting Interpreters Ch. 25: Activation Records, Upvalues & First-Class Closures",
        "description": (
            "Details how stack frames capture escaping lexical variables via heap-promoted "
            "upvalues to implement closures."
        ),
        "external_url": "https://craftinginterpreters.com/closures.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "title": "SWISH Online SWI-Prolog Sandbox & Interactive Logic Queries",
        "description": (
            "Write Horn-clause knowledge bases and step through unification and `;` "
            "backtracking trees directly in the browser."
        ),
        "external_url": "https://swish.swi-prolog.org/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "title": "Starlang Yazılım Programlama Dilleri Kavramları Ders 09: Alt Programlar ve Aktivasyon Kayıtları",
        "description": (
            "Çağrı yığını (call stack), aktivasyon kayıtları, statik ve dinamik bağlar "
            "ile özyinelemeli çağrıları işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=7p5CN39dYjo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "title": "Starlang Yazılım Programlama Dilleri Kavramları Ders 13: Mantıksal Programlama ve Prolog",
        "description": (
            "Yüklem mantığı, Horn cümlecikleri, birleştirme (unification) ve Prolog sorgu "
            "çözümlemesini anlatan Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=hv8qlqfpcJA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 28,
    },
    # --- COME 218 Unit 1: come218-linear-structures (5 EN + 2 TR) ---
    {
        "topic_slug": "come218-linear-structures",
        "title": "WilliamFiset Data Structures: Complexity, Dynamic Arrays, Linked Lists, Stacks & Queues",
        "description": (
            "Visual walkthrough of pointer manipulation, resizing arrays, LIFO stacks, and "
            "circular-buffer FIFO queues with asymptotic bounds."
        ),
        "external_url": "https://www.youtube.com/watch?v=Qmt0QwzEmh0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come218-linear-structures",
        "title": "Princeton Algorithms 1.3: Bags, Queues, Stacks & Amortized Resizing Arrays",
        "description": (
            "Sedgewick & Wayne textbook section proving O(1) amortized push/pop on resizing "
            "arrays alongside linked-node implementations and Dijkstra's two-stack evaluator."
        ),
        "external_url": "https://algs4.cs.princeton.edu/13stacks/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come218-linear-structures",
        "title": "MIT 6.006 Introduction to Algorithms: Sequence Interfaces & Dynamic Array Lecture Notes",
        "description": (
            "Formalizes sequence vs set ADTs, pointer-machine linked lists, and potential-method "
            "amortized bounds for dynamic arrays."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come218-linear-structures",
        "title": "VisuAlgo Interactive Linked List, Stack, Queue & Deque Visualizer",
        "description": (
            "Step through head/tail pointer updates, doubly linked deletions, stack pushes, "
            "and circular queue wrap-around animations."
        ),
        "external_url": "https://visualgo.net/en/list",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come218-linear-structures",
        "title": "MIT 6.006 Introduction to Algorithms: Sequence & Asymptotic Practice Problems",
        "description": (
            "Problem sets and worked solutions on sequence data structures, recurrence bounds, "
            "and amortized invariants."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/practice-problems/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come218-linear-structures",
        "title": "BilgisayarKavramları Veri Yapıları: Bağlı Liste Üzerinde Yığın (Stack) Kodlaması",
        "description": (
            "Düğüm göstericileriyle dinamik yığın (stack) `push`/`pop` işlemlerini adım adım "
            "kodlayan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=qMG5LvPoTis",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come218-linear-structures",
        "title": "VisuAlgo Türkçe: Bağlı Liste, Yığın (Stack) ve Kuyruk (Queue) Simülatörü",
        "description": (
            "Tek ve çift yönlü bağlı listeler, yığın ve kuyruk işlemlerini Türkçe arayüzle "
            "adım adım görselleştiren etkileşimli laboratuvar."
        ),
        "external_url": "https://visualgo.net/tr/list",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 218 Unit 2: come218-trees-heaps-hashing (5 EN + 2 TR) ---
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "title": "WilliamFiset Data Structures: Binary Search Tree Invariants & Traversals",
        "description": (
            "Explains BST ordering, recursive search/insert,Hibbard successor deletion, and "
            "preorder, inorder, postorder, and level-order traversals."
        ),
        "external_url": "https://www.youtube.com/watch?v=JfSdGQdAzq8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "title": "MIT 6.006 Lecture 4: Binary Heaps, Priority Queues & O(n) Build-Heap",
        "description": (
            "Derives array-backed max/min heaps, `siftUp`/`siftDown`, linear-time bottom-up "
            "heap construction, and in-place heapsort."
        ),
        "external_url": "https://www.youtube.com/watch?v=B7hVxCmfPtM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 48,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "title": "Princeton Algorithms 3.2: Binary Search Trees, Rank/Select & Deletion",
        "description": (
            "Analyzes average vs degenerate BST height, floor/ceiling/rank queries, and "
            "two-child Hibbard deletion."
        ),
        "external_url": "https://algs4.cs.princeton.edu/32bst/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "title": "Princeton Algorithms 3.4: Hash Tables, Separate Chaining & Linear Probing",
        "description": (
            "Covers modular/universal hashing, load factor `alpha`, clustering under linear "
            "probing, and tombstone deletion."
        ),
        "external_url": "https://algs4.cs.princeton.edu/34hash/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "title": "VisuAlgo Interactive Binary Search Tree & AVL Balance-Rotation Visualizer",
        "description": (
            "Insert and delete custom key sequences to inspect height balance factors and "
            "single/double AVL rotations."
        ),
        "external_url": "https://visualgo.net/en/bst",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "title": "BilgisayarKavramları Veri Yapıları 10: İkili Arama Ağaçları (Binary Search Tree)",
        "description": (
            "İkili arama ağacında ekleme, arama, silme ve inorder dolaşma algoritmalarını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=j9egu_VB1j4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "title": "VisuAlgo Türkçe: İkili Arama Ağacı (BST) ve AVL Ağacı Simülatörü",
        "description": (
            "BST ve AVL ağaçlarında ekleme, silme ve LL/LR/RL/RR döndürme adımlarını "
            "etkileşimli gösteren Türkçe uygulama."
        ),
        "external_url": "https://visualgo.net/tr/bst",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 218 Unit 3: come218-graphs-sorting (5 EN + 2 TR) ---
    {
        "topic_slug": "come218-graphs-sorting",
        "title": "MIT 6.006 Lecture 13: Breadth-First Search (BFS) & Unweighted Shortest Paths",
        "description": (
            "Proves O(|V| + |E|) adjacency-list BFS layer exploration and shortest-path "
            "parent-tree reconstruction."
        ),
        "external_url": "https://www.youtube.com/watch?v=s-CYnVz-uh4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 47,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "title": "MIT 6.006 Lecture 15: Single-Source Shortest Paths & Dijkstra's Algorithm",
        "description": (
            "Derives greedy non-negative edge relaxation with priority queues and contrasts "
            "Dijkstra with DAG relaxation and Bellman-Ford."
        ),
        "external_url": "https://www.youtube.com/watch?v=Aa2sqUhIn-E",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 49,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "title": "Princeton Algorithms 4.2: Directed Graphs, DFS Cycle Detection & Topological Sort",
        "description": (
            "Covers directed DFS recursion-stack cycle detection, reverse-postorder DAG "
            "topological sorting, and Kosaraju-Sharir strong components."
        ),
        "external_url": "https://algs4.cs.princeton.edu/42digraph/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "title": "Princeton Algorithms 4.3: Minimum Spanning Trees, Cut Property, Kruskal & Prim",
        "description": (
            "Proves the greedy cut/cycle optimality conditions and analyzes Union-Find Kruskal "
            "and indexed-heap Prim algorithms."
        ),
        "external_url": "https://algs4.cs.princeton.edu/43mst/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "title": "VisuAlgo Interactive Single-Source Shortest Paths (Dijkstra, BFS & Bellman-Ford)",
        "description": (
            "Animate edge relaxations, priority-queue distance updates, and negative-edge "
            "counterexamples on weighted graphs."
        ),
        "external_url": "https://visualgo.net/en/sssp",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "title": "BilgisayarKavramları: Graf Üzerinde Dijkstra En Kısa Yol Algoritması",
        "description": (
            "Ağırlıklı graflarda Dijkstra algoritmasının mesafe tablosu ve öncelik seçimi "
            "adımlarını örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=eVV6p0axFYc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "title": "VisuAlgo Türkçe: Graf Gezinme (BFS, DFS ve Topolojik Sıralama) Simülatörü",
        "description": (
            "Yönlü ve yönsüz graflarda BFS katmanlarını, DFS ağaç/geri kenarlarını ve "
            "topolojik sıralamayı görselleştiren Türkçe laboratuvar."
        ),
        "external_url": "https://visualgo.net/tr/dfsbfs",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 226 Unit 1: come226-data-rep-isa (5 EN + 2 TR) ---
    {
        "topic_slug": "come226-data-rep-isa",
        "title": "ETH Zürich Prof. Onur Mutlu: Instruction Set Architectures, Addressing & RISC-V/MIPS",
        "description": (
            "Covers ISA design trade-offs (RISC vs CISC), register files, byte endianness, "
            "addressing modes, and instruction encoding formats."
        ),
        "external_url": "https://www.youtube.com/watch?v=n4wUE6H8tCU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 55,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "title": "CircuitVerse Digital Systems Textbook: IEEE-754 Floating-Point Standard",
        "description": (
            "Step-by-step guide to sign, biased exponent, hidden-1 significand, subnormals, "
            "`Inf`/`NaN`, and rounding modes in IEEE-754."
        ),
        "external_url": "https://learn.circuitverse.org/docs/binary-algebra/ieee-std-754.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "title": "MIT 6.004 Chapter 9 Annotated Slides: Designing an Instruction Set Architecture",
        "description": (
            "Illustrates load-store RISC instruction encoding, immediate sign extension, "
            "and PC-relative conditional branches."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c9/c9s1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "title": "MIT 6.004 Chapter 12 Annotated Slides: Procedures, Calling Conventions & Stacks",
        "description": (
            "Details caller-saved vs callee-saved registers, return-address preservation, "
            "and recursive stack-frame discipline."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c12/c12s1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "title": "ASMBits Online RISC-V / Assembly Coding Judge & Practice Exercises",
        "description": (
            "Interactive browser judge with automated test cases for bitwise arithmetic, "
            "memory load/store loops, and calling-convention subroutines."
        ),
        "external_url": "https://asmbits.01xz.net/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "title": "TÜTEL Bilgisayar Mimarisi ve RISC-V Eğitimi 1: Komut Kümesi ve Veriyolu Yapısı",
        "description": (
            "RISC-V komut kümesi mimarisi, yazmaç kümesi ve işlemci-bellek veriyolu "
            "etkileşimini anlatan Türkçe eğitim videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=b6HVtlRJFZg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "title": "TÜTEL Bilgisayar Mimarisi ve RISC-V Eğitimi 2: Bellek Haritalama ve Komut İşleme",
        "description": (
            "Bellek adresleme, yükle-sakla (`lw`/`sw`) buyrukları ve çevrebirim "
            "haritalamasını inceleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=Q46z8ElvDVI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- COME 226 Unit 2: come226-datapath-pipelining (5 EN + 2 TR) ---
    {
        "topic_slug": "come226-datapath-pipelining",
        "title": "Computer Architecture Lecture: Structural & Data Hazards in 5-Stage Pipelines",
        "description": (
            "Traces RAW data hazards across IF/ID/EX/MEM/WB stages and resolves them via "
            "bypassing muxes and load-use hazard detection."
        ),
        "external_url": "https://www.youtube.com/watch?v=8yxrT1isnpE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "title": "MIT 6.004 Chapter 13 Annotated Slides: Single-Cycle Processor Datapath & Control",
        "description": (
            "Builds a complete single-cycle RISC processor datapath and derives main/ALU "
            "control truth tables and critical-path timing."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c13/c13s1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "title": "MIT 6.004 Chapter 15 Annotated Slides: 5-Stage Pipelining, Bypassing & Branch Flush",
        "description": (
            "Covers pipeline registers, ALU bypass paths, load-use interlocks, speculative "
            "branch prediction, and precise exceptions."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c15/c15s1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "title": "MIT 6.004 Chapter 15 Worksheet: Pipeline Diagrams, Forwarding & CPI Stalls",
        "description": (
            "Cycle-by-cycle pipeline reservation-table problems on bypass muxes, stalls, "
            "and branch misprediction penalties."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c15/c15s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "title": "CPUlator Interactive Browser RISC-V & MIPS Processor Simulator",
        "description": (
            "Assemble, single-step, set breakpoints, and inspect `pc`, general-purpose "
            "registers, and byte-addressed memory on RV32 and MIPS32 targets."
        ),
        "external_url": "https://cpulator.01xz.net/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "title": "Sayısal Tasarım ve Bilgisayar Mimarisi: Boru Hattı (Pipelining) ve Çevrim Süresi",
        "description": (
            "Tek çevrimli veri yolu ile aşamalı boru hattı (pipeline) başarım karşılaştırmasını "
            "örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=FGOX4uR0QUA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "title": "Hekzon Bilgisayar Mimarisi 6: Boru Hattı Tehlikeleri ve Öne Aktarma (Forwarding)",
        "description": (
            "Veri, kontrol ve yapısal tehlikeleri; duraklatma (stall) ve öne aktarma "
            "(forwarding) çözümlerini işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=pZuFRZid_Ww",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- COME 226 Unit 3: come226-memory-hierarchy-caches (5 EN + 2 TR) ---
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "title": "MIT 6.004 Topic Video: Direct-Mapped Cache Tag, Index & Offset Mechanics",
        "description": (
            "Demonstrates cache line lookup, valid bits, tag comparators, conflict misses, "
            "and multi-word cache blocks."
        ),
        "external_url": "https://www.youtube.com/watch?v=p2DReFbW35c",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "title": "MIT 6.004 Chapter 14 Annotated Slides: Caches, Set Associativity & AMAT",
        "description": (
            "Compares direct-mapped, N-way set-associative, and fully associative caches, "
            "LRU replacement, write policies, and AMAT equations."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "title": "MIT 6.004 Chapter 16 Annotated Slides: Virtual Memory, Page Tables & TLBs",
        "description": (
            "Explains virtual-to-physical page translation, per-process protection bits, "
            "hierarchical page tables, page faults, and TLB caching."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "title": "MIT 6.004 Chapter 14 Worksheet: Cache Address Trace & Hit-Ratio Exercises",
        "description": (
            "Worked cache trace tables testing compulsory/capacity/conflict misses and "
            "set-associative LRU state."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c14/c14s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "title": "MIT 6.004 Chapter 16 Worksheet: Virtual Memory Page Walks & TLB Exercises",
        "description": (
            "Quantitative exercises on VPN/PPN bit widths, page-table memory overhead, "
            "TLB hit rates, and page-fault handling."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c16/c16s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "title": "Hekzon Bilgisayar Mimarisi 8: Bellek Hiyerarşisi ve Önbellek (Cache) Tasarımı",
        "description": (
            "Zamansal/mekansal yerellik, doğrudan eşlemeli ve küme ilişkili önbellek "
            "yapılarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=SYr9asJJKZE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "title": "Bilgisayar Mimarisi Dersleri: Önbellek Tag-Index-Offset ve Hit/Miss Çözümleri",
        "description": (
            "32-bit adreslerin etiket, indis ve blok içi ofset alanlarına ayrıştırılmasını "
            "sayısal örneklerle çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=ixCt51MybPA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- EEE 222 Unit 1: eee222-diodes-rectifiers (5 EN + 2 TR) ---
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "title": "Prof. Behzad Razavi Electronics 1 Lec 5: PN Junction in Forward Bias & Diode Models",
        "description": (
            "Derives exponential Shockley PN-junction current and introduces ideal and "
            "constant-voltage-drop (`V_D,on`) circuit models."
        ),
        "external_url": "https://www.youtube.com/watch?v=p9q5thwmlxY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "title": "Prof. Behzad Razavi Electronics 1 Lec 10: Half-Wave & Bridge Rectifier Analysis",
        "description": (
            "Analyzes peak inverse voltage (PIV), conduction angle, and capacitive ripple "
            "filtering in AC-to-DC rectifier stages."
        ),
        "external_url": "https://www.youtube.com/watch?v=cN-mNvzD6_Q",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "title": "Lessons In Electric Circuits (Semiconductors Ch. 3): Diodes, Rectifiers, Clippers & Clampers",
        "description": (
            "Open textbook chapter covering load-line analysis, center-tapped and bridge "
            "rectifiers, waveform clippers, and DC restoration clampers."
        ),
        "external_url": "https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_3.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "title": "Analog Devices University Electronics Ch. 7: Zener Voltage Regulators & Diode Applications",
        "description": (
            "Covers Zener breakdown regulation, line and load regulation sensitivity, "
            "voltage multipliers, and precision limiters."
        ),
        "external_url": "https://wiki.analog.com/university/courses/electronics/text/chapter-7",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "title": "Falstad Interactive Full-Wave Bridge Rectifier & Ripple Filter Simulator",
        "description": (
            "Vary load resistance and smoothing capacitance in real time to measure peak "
            "drop, diode conduction pulses, and peak-to-peak ripple."
        ),
        "external_url": "https://www.falstad.com/circuit/e-fullrectf.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "title": "Temel Akademi Elektronik 1: Yarıiletken PN Eklemi ve Diyot Çalışma Bölgeleri",
        "description": (
            "Doğru ve ters kutuplama altında fakirleşmiş bölge (depletion region) davranışını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=J-VHU5Kp1Ag",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "title": "Temel Akademi Elektronik 1: İdeal, Pratik (`0.7 V`) ve Parçalı Doğrusal Diyot Modelleri",
        "description": (
            "Diyot devrelerinde varsayım-kontrol yöntemi ve eşdeğer devre modellerini "
            "örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=mqLXxtspJUE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- EEE 222 Unit 2: eee222-bjt-biasing-amplifiers (5 EN + 2 TR) ---
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "title": "Prof. Behzad Razavi Electronics 1 Lec 13: BJT Device Physics & Forward-Active Mode",
        "description": (
            "Explains NPN/PNP carrier injection, collector/base/emitter current gains "
            "(`beta`, `alpha`), and Early voltage `V_A`."
        ),
        "external_url": "https://www.youtube.com/watch?v=j0rEXZYLksM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "title": "Prof. Behzad Razavi Electronics 1 Lec 14: BJT I-V Curves, Saturation & DC Biasing",
        "description": (
            "Designs beta-insensitive voltage-divider biasing with emitter degeneration "
            "and checks active vs saturation boundaries."
        ),
        "external_url": "https://www.youtube.com/watch?v=_g6WdzfNvNU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "title": "Lessons In Electric Circuits (Semiconductors Ch. 4): Bipolar Junction Transistors",
        "description": (
            "Covers cutoff, active, and saturation operating zones, DC load lines, BJT "
            "switches, and biasing networks."
        ),
        "external_url": "https://www.ibiblio.org/kuphaldt/electricCircuits/Semi/SEMI_4.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "title": "Analog Devices University Electronics Ch. 9: Single-Transistor Small-Signal Amplifier Stages",
        "description": (
            "Derives hybrid-pi small-signal gain, input resistance, and output resistance "
            "for common-emitter, emitter-follower, and common-base topologies."
        ),
        "external_url": "https://wiki.analog.com/university/courses/electronics/text/chapter-9",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "title": "Falstad Interactive Common-Emitter BJT Amplifier & Q-Point Lab",
        "description": (
            "Probe DC bias voltages, AC coupling, phase inversion, and clipping distortion "
            "in a live common-emitter BJT stage."
        ),
        "external_url": "https://www.falstad.com/circuit/e-ceamp.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "title": "Elektronik 1 Ders 29: BJT Transistör Yapısı ve DC Kutuplama Bölgeleri",
        "description": (
            "NPN ve PNP transistörlerde kesim, aktif ve doyum bölgeleri ile temel DC analiz "
            "adımlarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=XLx0tVa0XpY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "title": "Analog Elektronik 6: BJT Küçük İşaret (`r_pi`, `g_m`) Analizi ve Ortak Emetörlü Kuvvetlendirici",
        "description": (
            "DC kaynakların sıfırlanması, hibrit-pi modeli ve gerilim kazancı hesabını "
            "işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=EMAB7t3QCDQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 26,
    },
    # --- EEE 222 Unit 3: eee222-mosfet-biasing-amplifiers (5 EN + 2 TR) ---
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "title": "Prof. Behzad Razavi Electronics 1 Lec 29: MOSFET Structure, Threshold & Inversion Channel",
        "description": (
            "Introduces MOS capacitor physics, threshold voltage `V_th`, triode conduction, "
            "and pinch-off saturation."
        ),
        "external_url": "https://www.youtube.com/watch?v=dlOlxAcfBo4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "title": "Prof. Behzad Razavi Electronics 1 Lec 30: MOS I-V Equations, `g_m` & Channel-Length Modulation",
        "description": (
            "Derives square-law drain current, overdrive transconductance formulas, and "
            "small-signal output resistance `r_o = 1 / (lambda * I_D)`."
        ),
        "external_url": "https://www.youtube.com/watch?v=0OH9d72ZX7s",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "title": "MIT 6.002 Circuits and Electronics Readings: MOSFET Switches, Biasing & CS Gain",
        "description": (
            "Structured MIT reading syllabus covering NMOS/PMOS switch models, static CMOS "
            "noise margins, saturation Q-point biasing, and small-signal CS amplification."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/readings/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "title": "Falstad Interactive Common-Source MOSFET Amplifier Simulator",
        "description": (
            "Experiment with gate bias, overdrive voltage, and drain resistance in a "
            "live NMOS common-source amplifier."
        ),
        "external_url": "https://www.falstad.com/circuit/e-mosfetamp.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "title": "Falstad Interactive Complementary CMOS Inverter Voltage-Transfer Lab",
        "description": (
            "Sweep input voltage across a matched PMOS/NMOS inverter to observe rail-to-rail "
            "logic levels and zero static current in steady states."
        ),
        "external_url": "https://www.falstad.com/circuit/e-cmosinverter.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "title": "MOSFET Çalışma Prensibi: Gate-Drain-Source, Eşik Gerilimi ve İletim Bölgeleri",
        "description": (
            "MOSFET terminalleri, eşik gerilimi (`V_th`), ohmik (triyot) ve doyum bölgelerini "
            "uygulamalı anlatan Türkçe eğitim videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=NBFiLagktZo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "title": "MOSFET Kutuplama ve `V_GS` Geçit Sürme Sınırları Analizi",
        "description": (
            "MOSFET geçit oksit yalıtımı, `V_GS` sürme koşulları ve anahtarlama/kuvvetlendirme "
            "farklarını inceleyen Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=zNzpA3Y7nc4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    # --- STAT 208 Unit 1: stat208-probability-bayes (5 EN + 2 TR) ---
    {
        "topic_slug": "stat208-probability-bayes",
        "title": "Harvard Stat 110 Lecture 2: Probability Axioms & Story Proofs",
        "description": (
            "Builds intuition for Kolmogorov's probability axioms, complement and union "
            "identities, and symmetry arguments."
        ),
        "external_url": "https://www.youtube.com/watch?v=FJd_1H3rZGg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 48,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "title": "3Blue1Brown: Bayes' Theorem & the Geometry of Updating Beliefs",
        "description": (
            "Visualizes prior probabilities, likelihood ratios, false-positive base-rate "
            "traps, and posterior probability updates."
        ),
        "external_url": "https://www.youtube.com/watch?v=HZGCoVF3YvM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "title": "OpenStax Introductory Statistics 2e §3.2: Independent vs. Mutually Exclusive Events",
        "description": (
            "Clarifies the algebraic distinction between `P(A ∩ B) = P(A)P(B)` independence "
            "and `P(A ∩ B) = 0` disjointness with worked examples."
        ),
        "external_url": "https://openstax.org/books/introductory-statistics-2e/pages/3-2-independent-and-mutually-exclusive-events",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "title": "OpenStax Introductory Statistics 2e §3.3: Multiplication, Addition & Conditional Rules",
        "description": (
            "Covers general multiplication `P(A ∩ B) = P(A)P(B | A)`, inclusion-exclusion, "
            "and partitioned tree diagrams."
        ),
        "external_url": "https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "title": "Brown University Seeing Theory: Interactive Compound Probability & Bayes Lab",
        "description": (
            "Drag Venn regions and conditional probability trees to observe posterior "
            "updates in real time."
        ),
        "external_url": "https://seeing-theory.brown.edu/compound-probability/index.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "title": "BUders Olasılık ve İstatistik: Koşullu Olasılık (Conditional Probability)",
        "description": (
            "Örnek uzay daralması ve `P(A | B) = P(A ∩ B) / P(B)` formülünü örneklerle "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=WOuCeDE2n-w",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "title": "BUders Olasılık ve İstatistik: Koşullu Olasılık ve Toplam Olasılık Soru Çözümü",
        "description": (
            "Aşamalı seçim, toplam olasılık ve Bayes teoremi problemlerini çözen "
            "Türkçe uygulama videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=0sbgLZ0CVR4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    # --- STAT 208 Unit 2: stat208-random-variables-distributions (5 EN + 2 TR) ---
    {
        "topic_slug": "stat208-random-variables-distributions",
        "title": "3Blue1Brown: Visualizing Convolutions & the Central Limit Theorem",
        "description": (
            "Demonstrates why sums and sample averages of independent random variables "
            "converge to a Gaussian bell curve."
        ),
        "external_url": "https://www.youtube.com/watch?v=zeJD6dqJ5lo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "title": "OpenStax Introductory Statistics 2e §4.3: Binomial Distribution, Mean & Variance",
        "description": (
            "Derives Bernoulli trials, exact Binomial PMF `C(n, k) p^k (1 - p)^(n - k)`, "
            "and `E[X] = np`, `Var(X) = np(1 - p)`."
        ),
        "external_url": "https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "title": "OpenStax Introductory Statistics 2e §4.6: Poisson Distribution for Rare/Rate Events",
        "description": (
            "Models count arrivals over time/space intervals via `P(X = k) = e^(-lambda) lambda^k / k!` "
            "and Poisson approximations to Binomial."
        ),
        "external_url": "https://openstax.org/books/introductory-statistics-2e/pages/4-6-poisson-distribution",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "title": "OpenStax Introductory Statistics 2e §7.1: Central Limit Theorem for Sample Means",
        "description": (
            "Applies `Z = (X_bar - mu) / (sigma / sqrt(n))` standardization to engineering "
            "quality-control and reliability problems."
        ),
        "external_url": "https://openstax.org/books/introductory-statistics-2e/pages/7-1-the-central-limit-theorem-for-sample-means-averages",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "title": "Brown University Seeing Theory: Probability Distributions & CLT Interactive Simulator",
        "description": (
            "Tune parameters of Binomial, Poisson, Exponential, and Normal distributions "
            "and sample repeatedly to watch the CLT emerge."
        ),
        "external_url": "https://seeing-theory.brown.edu/probability-distributions/index.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "title": "BUders Olasılık ve İstatistik: Poisson Olasılık Dağılımı",
        "description": (
            "Birim zaman/uzay aralığındaki olay sayısını modelleyen Poisson dağılımı "
            "formülü ve beklenen değerini işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=6938zXG9FWU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "title": "BUders Olasılık ve İstatistik: Rastgele Değişkenler ve Dağılımlar Sınav Soruları",
        "description": (
            "Kesikli ve sürekli olasılık dağılımları, beklenen değer ve varyans üzerine "
            "çözümlü Türkçe soru videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=pUrKipsckNM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- STAT 208 Unit 3: stat208-estimation-hypothesis-tests (5 EN + 2 TR) ---
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "title": "StatQuest: Hypothesis Testing & How to Interpret p-Values",
        "description": (
            "Clear visual explanation of null distributions, test statistics, and what a "
            "p-value does (and does not) measure."
        ),
        "external_url": "https://www.youtube.com/watch?v=vemZtEM63GY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "title": "StatQuest: Computing One-Sided & Two-Sided p-Values",
        "description": (
            "Walks through tail-area integration for one-tailed vs two-tailed hypothesis "
            "tests and alpha significance thresholds."
        ),
        "external_url": "https://www.youtube.com/watch?v=JQc3yx0-Q9E",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "title": "OpenStax Introductory Statistics 2e §8.2: Student-t Confidence Intervals (Unknown Sigma)",
        "description": (
            "Constructs `x_bar +/- t_(alpha/2, n-1) * s / sqrt(n)` confidence intervals "
            "when population standard deviation is estimated from sample `s`."
        ),
        "external_url": "https://openstax.org/books/introductory-statistics-2e/pages/8-2-a-single-population-mean-using-the-student-t-distribution",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "title": "OpenStax Introductory Statistics 2e §9.2: Type I/II Errors, Significance & Power",
        "description": (
            "Defines `alpha` false-positive risk, `beta` false-negative risk, statistical "
            "power `1 - beta`, and sample-size trade-offs."
        ),
        "external_url": "https://openstax.org/books/introductory-statistics-2e/pages/9-2-outcomes-and-the-type-i-and-type-ii-errors",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "title": "Brown University Seeing Theory: Frequentist Point Estimation & Confidence Interval Lab",
        "description": (
            "Draw repeated random samples to verify unbiasedness and watch `95%` confidence "
            "intervals capture or miss the true population parameter."
        ),
        "external_url": "https://seeing-theory.brown.edu/frequentist-inference/index.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "title": "BUders İstatistik: Hipotez Testi Mantığı, `H_0` ve `H_1` Hipotezlerinin Kurulumu",
        "description": (
            "Sıfır hipotezi, karşıt hipotez, çift yönlü ve tek yönlü ret bölgelerini "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=0hL2JSV4PNg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "title": "BUders İstatistik: Tek Örneklem Hipotez Testleri ve Kritik Değer Karşılaştırması",
        "description": (
            "Anakütle ortalaması için `z` ve `t` test istatistiklerinin hesaplanmasını "
            "örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=ARgFGvOEgHk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 214 Unit 1: come214-syntax-bnf-parsing (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "question_text": (
            "In a standard compiler front end, which phase reads raw source characters, strips "
            "comments and whitespace, and emits a stream of tokens (lexemes with token categories)?"
        ),
        "code_snippet": None,
        "option_a": "Lexical analysis (scanning)",
        "option_b": "Context-free syntax parsing",
        "option_c": "Static type and scope resolution",
        "option_d": "Peephole machine-code optimization",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The lexer (scanner) uses regular-language rules/DFAs to group raw characters into "
            "tokens before the parser builds a syntax tree."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "question_text": (
            "In standard Extended Backus-Naur Form (EBNF), what do the curly braces `{ ... }` "
            "specify in the rule `<ident> ::= <letter> { <letter> | <digit> }`?"
        ),
        "code_snippet": None,
        "option_a": "Exactly one mandatory occurrence of either a letter or a digit",
        "option_b": "Zero or more repetitions of the enclosed `<letter> | <digit>` group",
        "option_c": "An optional element that may appear at most once",
        "option_d": "Literal `{` and `}` brace characters in the target language",
        "correct_option": AnswerOption.B,
        "explanation": (
            "In EBNF, `{ X }` means Kleene-star repetition (0 or more times), `[ X ]` means "
            "optional (0 or 1 time), and `( X | Y )` groups alternatives."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "question_text": (
            "According to the unambiguous BNF grammar below, how is the expression "
            "`a - b - c ^ d ^ e` implicitly parenthesized by its unique parse tree?"
        ),
        "code_snippet": (
            "<expr>   ::= <expr> - <term> | <term>\n"
            "<term>   ::= <factor> ^ <term> | <factor>\n"
            "<factor> ::= id | ( <expr> )"
        ),
        "option_a": "a - (b - ((c ^ d) ^ e))",
        "option_b": "((a - b) - c) ^ (d ^ e)",
        "option_c": "(a - b) - (c ^ (d ^ e))",
        "option_d": "(a - b) - ((c ^ d) ^ e)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`<term>` sits lower in the derivation hierarchy than `<expr>`, giving `^` higher "
            "precedence than `-`. Left recursion on `<expr>` makes `-` left-associative `(a - b) - ...`, "
            "while right recursion on `<term>` makes `^` right-associative `c ^ (d ^ e)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "question_text": (
            "Why is the classic conditional grammar `<S> ::= if <E> then <S> | if <E> then <S> else <S> | other` "
            "classified as syntactically ambiguous?"
        ),
        "code_snippet": None,
        "option_a": "Because `if` and `else` are reserved keywords rather than operators",
        "option_b": "Because no context-free grammar can describe nested `if` statements",
        "option_c": "Because `<E>` can evaluate to both `true` and `false` at runtime",
        "option_d": (
            "Because `if E1 then if E2 then S1 else S2` admits two distinct parse trees "
            "attaching `else S2` to either the inner `if` or the outer `if`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "A grammar is ambiguous when a single valid sentence has two or more distinct parse "
            "trees; this is the classic dangling-else ambiguity."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "question_text": (
            "Why must direct left recursion such as `<E> ::= <E> + <T> | <T>` be eliminated "
            "before writing a naive top-down `LL(1)` recursive-descent parser?"
        ),
        "code_snippet": None,
        "option_a": (
            "Because `parseE()` would immediately invoke `parseE()` again without consuming any "
            "input token, causing non-terminating recursion"
        ),
        "option_b": "Because `LL(1)` parsers can only recognize right-associative operators",
        "option_c": "Because `+` cannot appear in `FOLLOW(<E>)`",
        "option_d": "Because recursive-descent parsers cannot return AST nodes",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Top-down predictive parsers expand leftmost nonterminals first; direct left recursion "
            "loops infinitely on the same lookahead token unless rewritten using `<E'> ::= + <T> <E'> | epsilon`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come214-syntax-bnf-parsing",
        "question_text": (
            "In Hoare/Dijkstra axiomatic semantics, what is the weakest precondition "
            "`wp(\"x := 2 * x - 3\", { x > 7 })` for integer variable `x`?"
        ),
        "code_snippet": "{ ? }  x := 2 * x - 3  { x > 7 }",
        "option_a": "{ x > 2 }",
        "option_b": "{ x > 4 }",
        "option_c": "{ x > 7 }",
        "option_d": "{ x > 5 }",
        "correct_option": AnswerOption.D,
        "explanation": (
            "By the assignment axiom `wp(x := E, Q) = Q[x <- E]`, substituting `2 * x - 3` for `x` "
            "yields `2 * x - 3 > 7`, i.e., `2 * x > 10`, so `{ x > 5 }`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 214 Unit 2: come214-names-binding-scope-types (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "come214-names-binding-scope-types",
        "question_text": (
            "In the assignment statement `count = count + 1`, how do the `l-value` and `r-value` "
            "of variable `count` differ?"
        ),
        "code_snippet": None,
        "option_a": "Both denote the current integer stored in `count`",
        "option_b": (
            "The `l-value` is the memory address (location) bound to `count`, whereas the "
            "`r-value` is the data content stored at that address"
        ),
        "option_c": "The `l-value` exists only in dynamically typed languages",
        "option_d": "The `r-value` is resolved at link time while the `l-value` is resolved at parse time",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The left-hand target of an assignment requires a storage location (`l-value`), while "
            "evaluating `count + 1` reads the stored value (`r-value`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "question_text": (
            "Which storage-lifetime category binds a variable to a fixed memory cell before "
            "execution starts and retains that cell until the entire program terminates?"
        ),
        "code_snippet": None,
        "option_a": "Stack-dynamic local variables",
        "option_b": "Explicit heap-dynamic variables (`new` / `malloc`)",
        "option_c": "Static variables (such as globals and C/C++ `static` locals)",
        "option_d": "Implicit heap-dynamic list elements",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Static variables are allocated once in the data/BSS segment prior to `main()` and "
            "preserve history across subprogram invocations, though they cannot support recursion."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "question_text": (
            "What value does `g()` return in the pseudocode below under (1) static (lexical) "
            "scoping versus (2) dynamic scoping?"
        ),
        "code_snippet": (
            "int x = 10;\n"
            "int f() { return x + 5; }\n"
            "int g() {\n"
            "    int x = 40;\n"
            "    return f();\n"
            "}"
        ),
        "option_a": "45 under static scoping and 15 under dynamic scoping",
        "option_b": "15 under both static and dynamic scoping",
        "option_c": "45 under both static and dynamic scoping",
        "option_d": "15 under static (lexical) scoping and 45 under dynamic scoping",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Under lexical scoping, `f()` resolves `x` in its enclosing declaration environment "
            "(`x = 10 -> 15`). Under dynamic scoping, `f()` searches active caller frames on the "
            "call stack and finds `g()`'s `x = 40` (`40 + 5 = 45`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "question_text": (
            "Suppose a language defines two distinct type aliases `type Celsius = float; type Kelvin = float;` "
            "and declares `Celsius t1 = 25.0; Kelvin t2 = t1;`. How do strict name equivalence "
            "and structural type equivalence treat `t2 = t1`?"
        ),
        "code_snippet": (
            "type Celsius = float;\n"
            "type Kelvin  = float;\n"
            "Celsius t1 = 25.0;\n"
            "Kelvin  t2 = t1;"
        ),
        "option_a": (
            "Strict name equivalence rejects `t2 = t1` because `Celsius` and `Kelvin` have distinct "
            "type names, whereas structural equivalence accepts it because both have identical representation"
        ),
        "option_b": "Both reject `t2 = t1` at runtime only",
        "option_c": "Structural equivalence rejects `t2 = t1` while strict name equivalence accepts it",
        "option_d": "Neither rule applies to floating-point types",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Strict name equivalence treats each distinct type declaration as incompatible unless "
            "explicitly converted, catching unit-mismatch bugs that structural equivalence allows."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "question_text": (
            "How does a dangling pointer differ from a memory leak in languages with explicit "
            "heap deallocation?"
        ),
        "code_snippet": None,
        "option_a": "A dangling pointer occurs only on the call stack, while a leak occurs only in static memory",
        "option_b": (
            "A dangling pointer still holds the address of heap storage that has already been "
            "deallocated, whereas a memory leak is allocated heap storage with no remaining live references"
        ),
        "option_c": "Reference-counting garbage collectors prevent leaks on cyclic graphs but cause dangling pointers",
        "option_d": "They are two names for dereferencing a `NULL` pointer",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Using a dangling pointer causes use-after-free memory corruption, whereas losing "
            "all references to allocated heap blocks wastes memory until termination."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come214-names-binding-scope-types",
        "question_text": (
            "A 0-indexed 2D array `int A[10][20]` (10 rows, 20 columns) is stored contiguously in "
            "row-major order starting at byte address `1000`, with `sizeof(int) == 4`. What is "
            "the byte address of `A[3][7]`?"
        ),
        "code_snippet": "Base(A) = 1000, rows = 10, cols = 20, elem_size = 4 bytes",
        "option_a": "1067",
        "option_b": "1184",
        "option_c": "1268",
        "option_d": "1292",
        "correct_option": AnswerOption.C,
        "explanation": (
            "In 0-indexed row-major layout, `Addr(A[i][j]) = Base + (i * ncols + j) * elem_size "
            "= 1000 + (3 * 20 + 7) * 4 = 1000 + 67 * 4 = 1268` (`1292` would be column-major)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 214 Unit 3: come214-subprograms-paradigms (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "come214-subprograms-paradigms",
        "question_text": (
            "In a stack-allocated activation record for languages supporting nested subprograms, "
            "what are the distinct roles of the dynamic link and the static link?"
        ),
        "code_snippet": None,
        "option_a": "Both point to the heap block holding global variables",
        "option_b": "The dynamic link points to the lexically enclosing scope while the static link points to the caller",
        "option_c": (
            "The dynamic link points to the caller's activation record for stack unwinding on return, "
            "whereas the static link points to the activation record of the lexically enclosing subprogram"
        ),
        "option_d": "Static links are used only when dynamic scoping is enabled",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Returning restores the caller frame via the dynamic link (`saved fp`), while nonlocal "
            "lexical variable access walks `static_depth` hops along the static chain."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "question_text": (
            "Which property characterizes a pure, referentially transparent function in the "
            "functional programming paradigm?"
        ),
        "code_snippet": None,
        "option_a": "It mutates global accumulators in place to avoid heap allocation",
        "option_b": "It accepts at most one primitive parameter",
        "option_c": "It cannot call other functions recursively",
        "option_d": (
            "For equal argument values it always produces the same return value and performs "
            "no observable side effects on shared state or I/O"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Referential transparency lets any call expression `f(x)` be safely replaced by its "
            "value, enabling equational reasoning, memoization, and safe parallel evaluation."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "question_text": (
            "Consider calling `bump(u, u)` when `u = 3` initially. What final value is stored in "
            "`u` under (1) pass-by-reference versus (2) pass-by-value-result with left-to-right copy-out?"
        ),
        "code_snippet": (
            "procedure bump(inout int x, inout int y) {\n"
            "    x = x + 4;\n"
            "    y = y * 2;\n"
            "}\n"
            "int u = 3;\n"
            "bump(u, u);"
        ),
        "option_a": "14 under pass-by-reference, and 6 under pass-by-value-result (left-to-right copy-out)",
        "option_b": "6 under pass-by-reference, and 14 under pass-by-value-result",
        "option_c": "14 under both parameter-passing modes",
        "option_d": "7 under pass-by-reference, and 6 under pass-by-value-result",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Under pass-by-reference, `x` and `y` alias `u`: `x = x + 4` sets `u = 7`, then `y = y * 2` "
            "sets `u = 14`. Under value-result, locals start at `x_loc = 3, y_loc = 3`, become `7` and `6`, "
            "and left-to-right copy-out writes `u = 7` then overwrites `u = 6`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "question_text": (
            "What integer value is produced by the functional higher-order pipeline below?"
        ),
        "code_snippet": "foldl (+) 0 (map (\\x -> x * x) (filter odd [1, 2, 3, 4, 5]))",
        "option_a": "15",
        "option_b": "35",
        "option_c": "55",
        "option_d": "81",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`filter odd [1, 2, 3, 4, 5]` keeps `[1, 3, 5]`; `map (\\x -> x * x)` squares them "
            "to `[1, 9, 25]`; `foldl (+) 0` sums `0 + 1 + 9 + 25 = 35`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "question_text": (
            "Why can a compiler apply tail-call optimization (TCO) to `factAcc(n, acc)` below "
            "to execute in `O(1)` stack space, whereas `fact(n) = n * fact(n - 1)` requires `O(n)` stack frames?"
        ),
        "code_snippet": (
            "factAcc(n, acc) =\n"
            "    if n == 0 then acc\n"
            "    else factAcc(n - 1, n * acc)"
        ),
        "option_a": (
            "In `factAcc`, the recursive call is in tail position with no pending operation after "
            "it returns, allowing the current activation record to be overwritten in place"
        ),
        "option_b": "Because `acc` is allocated in read-only program memory",
        "option_c": "Because multiplication is evaluated lazily after `factAcc` terminates",
        "option_d": "Because tail recursion eliminates all conditional branches",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In `n * fact(n - 1)`, each frame must stay alive to multiply by `n` after return; "
            "`factAcc` passes the running product downward so the call compiles into a loop jump."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come214-subprograms-paradigms",
        "question_text": (
            "Given the Prolog knowledge base below, how many times does the query `?- path(a, c).` "
            "succeed if the user repeatedly requests alternatives (`;`) under standard Prolog search?"
        ),
        "code_snippet": (
            "edge(a, b).\n"
            "edge(b, c).\n"
            "edge(a, d).\n"
            "edge(d, c).\n"
            "path(X, Y) :- edge(X, Y).\n"
            "path(X, Y) :- edge(X, Z), path(Z, Y)."
        ),
        "option_a": "Once, and then it enters an infinite loop",
        "option_b": "Once, and then it terminates with `false`",
        "option_c": "Four times, because there are four `edge/2` facts",
        "option_d": (
            "Twice (first via `Z = b`, then on backtracking via `Z = d`), after which all "
            "remaining branches fail finitely"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "`edge(a, c)` fails; clause 2 unifies `Z = b` and `path(b, c)` succeeds via `edge(b, c)` "
            "(1st answer), then `edge(b, Z2)` -> `path(c, c)` fails; backtracking unifies `Z = d` "
            "and `path(d, c)` succeeds via `edge(d, c)` (2nd answer), then terminates with `false`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 218 Unit 1: come218-linear-structures (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "come218-linear-structures",
        "question_text": (
            "When a dynamic array (`std::vector` / `ArrayList`) doubles its capacity whenever full, "
            "what are the worst-case time of a single `push_back` and the amortized time per `push_back` "
            "across `n` consecutive appends?"
        ),
        "code_snippet": None,
        "option_a": "O(n) worst-case single append and O(1) amortized time per append",
        "option_b": "O(log n) worst-case single append and O(log n) amortized time per append",
        "option_c": "O(1) worst-case single append and O(n) amortized time per append",
        "option_d": "O(n^2) total time for n appends",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Copying occurs only at powers of two (`1 + 2 + 4 + ... + n < 2n`), so total work "
            "for `n` appends is `O(n)`, giving `O(1)` amortized cost despite `O(n)` worst-case resize steps."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come218-linear-structures",
        "question_text": (
            "A bounded FIFO queue is stored in a circular array `buf[0 .. cap - 1]` tracking "
            "`front` (index of the oldest item) and `size` (`0 <= size < cap`). At which array "
            "index should `enqueue(x)` store `x`?"
        ),
        "code_snippet": None,
        "option_a": "(front + 1) % cap",
        "option_b": "(front + size) % cap",
        "option_c": "(size - front) % cap",
        "option_d": "front + (size % cap)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The `size` existing items occupy `(front + 0) % cap` through `(front + size - 1) % cap`, "
            "so the next free rear slot wraps cleanly at `(front + size) % cap`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come218-linear-structures",
        "question_text": (
            "Given a pointer `p` to an interior node of an `n`-element list (without data-swapping "
            "shortcuts), why does unlinking `p` run in `O(1)` on a doubly linked list but `O(n)` "
            "worst-case on a standard singly linked list?"
        ),
        "code_snippet": None,
        "option_a": "Because singly linked nodes cannot store heap pointers",
        "option_b": "Because doubly linked lists keep nodes sorted in contiguous memory",
        "option_c": (
            "Because unlinking `p` must update its predecessor's `next` pointer; `p->prev` gives "
            "it in `O(1)` on a doubly linked list, whereas a singly linked list must scan from `head`"
        ),
        "option_d": "Because `free(p)` takes `O(n)` time on singly linked nodes",
        "correct_option": AnswerOption.C,
        "explanation": (
            "In a doubly linked list `p->prev->next = p->next` and `p->next->prev = p->prev` run "
            "in constant time; a singly linked node has no backward link to its predecessor."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come218-linear-structures",
        "question_text": (
            "What integer result is left on the operand stack after evaluating the postfix "
            "(Reverse Polish Notation) expression `6 4 + 3 * 8 2 / -`?"
        ),
        "code_snippet": "Postfix tokens: 6  4  +  3  *  8  2  /  -",
        "option_a": "11",
        "option_b": "18",
        "option_c": "34",
        "option_d": "26",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`6 + 4 = 10`; `10 * 3 = 30`; `8 / 2 = 4`; finally `30 - 4 = 26` (popping right operand `4` "
            "then left operand `30`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come218-linear-structures",
        "question_text": (
            "What is the tight worst-case time complexity of computing the next greater element "
            "for every position in an `n`-element array using the monotonic stack loop below?"
        ),
        "code_snippet": (
            "for (int i = 0; i < n; ++i) {\n"
            "    while (!st.empty() && a[st.top()] < a[i]) {\n"
            "        ans[st.top()] = a[i];\n"
            "        st.pop();\n"
            "    }\n"
            "    st.push(i);\n"
            "}"
        ),
        "option_a": "O(n), because each index `0 .. n - 1` is pushed once and popped at most once",
        "option_b": "O(n log n), because the stack maintains sorted order via binary search",
        "option_c": "O(n^2), because the `while` loop is nested inside the `for` loop",
        "option_d": "O(1) total time regardless of `n`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Aggregate amortized analysis counts total stack operations: `n` pushes imply at most "
            "`n` pops across the entire outer loop, so total work is `Theta(n)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come218-linear-structures",
        "question_text": (
            "A student attempts to insert `newNode` right after `curr` in a multi-node singly "
            "linked list using the two statements below. What bug occurs?"
        ),
        "code_snippet": (
            "curr->next = newNode;\n"
            "newNode->next = curr->next;"
        ),
        "option_a": "`curr` is overwritten with `nullptr`",
        "option_b": "The list remains valid and `newNode` is inserted before `curr`",
        "option_c": "Only the tail node is duplicated",
        "option_d": (
            "Overwriting `curr->next` first loses the pointer to the rest of the list and sets "
            "`newNode->next = newNode`, forming an infinite self-loop"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "`newNode->next = curr->next;` must execute BEFORE `curr->next = newNode;` so the "
            "successor chain is preserved."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 218 Unit 2: come218-trees-heaps-hashing (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "question_text": (
            "Which depth-first traversal of a valid Binary Search Tree (BST) always visits "
            "the stored keys in non-decreasing sorted order?"
        ),
        "code_snippet": None,
        "option_a": "Preorder traversal (Root, Left, Right)",
        "option_b": "Inorder traversal (Left, Root, Right)",
        "option_c": "Postorder traversal (Left, Right, Root)",
        "option_d": "Reverse breadth-first traversal",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Because all keys in `Left` are `< Root` and all keys in `Right` are `> Root`, "
            "visiting `Left -> Root -> Right` recursively outputs keys in sorted order."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "question_text": (
            "A complete binary heap is stored in a 0-indexed array `H[0 .. n - 1]`. For a node "
            "at index `i > 0`, what are the indices of its left child, right child, and parent?"
        ),
        "code_snippet": None,
        "option_a": "Left `2*i`, right `2*i + 1`, parent `i / 2`",
        "option_b": "Left `i + 1`, right `i + 2`, parent `i - 1`",
        "option_c": "Left `2*i + 1`, right `2*i + 2`, parent `(i - 1) / 2` (integer division)",
        "option_d": "Left `2*i - 1`, right `2*i`, parent `i / 2`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "With root at `H[0]`, its children are at `1` and `2`; in general `left = 2*i + 1`, "
            "`right = 2*i + 2`, and `parent = floor((i - 1) / 2)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "question_text": (
            "Keys `30`, `10`, and `20` are inserted in that order into an initially empty AVL tree. "
            "Which rotation restores height balance and what is the resulting root?"
        ),
        "code_snippet": "Insert sequence: 30, 10, 20",
        "option_a": "Single right (LL) rotation; `10` becomes root",
        "option_b": "Single left (RR) rotation; `30` stays root",
        "option_c": "Right-Left (RL) double rotation; `10` becomes root",
        "option_d": (
            "Left-Right (LR) double rotation; `20` becomes the new root with left child `10` "
            "and right child `30`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "`20` lands in the right subtree of `30`'s left child `10` (zigzag LR imbalance at `30`). "
            "Left-rotating `10` then right-rotating `30` lifts `20` to the root."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "question_text": (
            "An open-addressing hash table of size `M = 7` (slots `0 .. 6`, initially empty) uses "
            "`h(k) = k mod 7` with linear probing `h(k, j) = (h(k) + j) mod 7`. Into which slots "
            "are keys `10, 17, 24, 5` placed in order?"
        ),
        "code_snippet": "M = 7, h(k) = k % 7, insert: 10, 17, 24, 5",
        "option_a": "10 -> slot 3, 17 -> slot 4, 24 -> slot 5, 5 -> slot 6",
        "option_b": "10 -> slot 3, 17 -> slot 3, 24 -> slot 3, 5 -> slot 5",
        "option_c": "10 -> slot 3, 17 -> slot 4, 24 -> slot 6, 5 -> slot 5",
        "option_d": "10 -> slot 3, 17 -> slot 5, 24 -> slot 0, 5 -> slot 6",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`10 % 7 = 3` (slot 3); `17 % 7 = 3` probes to slot 4; `24 % 7 = 3` probes past 3,4 to "
            "slot 5; `5 % 7 = 5` collides with 24 in slot 5 and probes to slot 6."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "question_text": (
            "Why does Floyd's bottom-up `buildHeap` (`siftDown` from `i = floor(n/2) - 1` down to `0`) "
            "construct a binary heap in `O(n)` worst-case time rather than `O(n log n)`?"
        ),
        "code_snippet": None,
        "option_a": "Because `siftDown` never performs more than 1 swap per node",
        "option_b": (
            "Because most nodes sit near the bottom with tiny heights, so `sum_{h=0}^{log n} "
            "ceil(n / 2^(h+1)) * h` converges geometrically to `O(n)`"
        ),
        "option_c": "Because the input array must already be sorted before `buildHeap` runs",
        "option_d": "Because `buildHeap` uses hashing to place the minimum at index `0`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Half the nodes are leaves (`h = 0`), a quarter have `h = 1`, etc.; since `sum h / 2^h = 2`, "
            "total `siftDown` work is bounded by `2n = O(n)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come218-trees-heaps-hashing",
        "question_text": (
            "In an open-addressing hash table using linear probing, why does `delete(k)` write a "
            "`TOMBSTONE` (`DELETED`) marker instead of resetting the slot directly to `EMPTY`?"
        ),
        "code_snippet": None,
        "option_a": "To prevent `insert` from ever reusing that array slot",
        "option_b": "To keep the load factor `alpha` equal to zero",
        "option_c": (
            "Because resetting the slot to `EMPTY` would prematurely halt subsequent linear-probe "
            "searches for keys that originally collided past that slot"
        ),
        "option_d": "Because `EMPTY` slots cannot store integer keys",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Lookup stops at `EMPTY` but must continue probing past `TOMBSTONE` markers so later "
            "keys in the same probe cluster remain reachable (`insert` can still reuse `TOMBSTONE`s)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 218 Unit 3: come218-graphs-sorting (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "come218-graphs-sorting",
        "question_text": (
            "For a sparse graph `G = (V, E)` with `|E| << |V|^2`, how do adjacency lists compare "
            "against an adjacency matrix in memory usage and full BFS/DFS traversal time?"
        ),
        "code_snippet": None,
        "option_a": "Both representations use `O(|V|^2)` memory and `O(|V| + |E|)` traversal time",
        "option_b": "Adjacency matrices use `O(|E|)` memory while adjacency lists use `O(|V|^2)`",
        "option_c": (
            "Adjacency lists use `O(|V| + |E|)` space and `O(|V| + |E|)` BFS/DFS time, whereas "
            "an adjacency matrix uses `O(|V|^2)` space and `O(|V|^2)` traversal time"
        ),
        "option_d": "Adjacency lists check whether edge `(u, v)` exists in `O(1)` worst-case time",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Scanning neighbors of `u` takes `O(deg(u))` in an adjacency list (`sum deg(u) = O(|E|)`), "
            "versus scanning a full row of `|V|` entries in an adjacency matrix."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "question_text": (
            "A valid topological ordering of vertices `v_1, v_2, ..., v_n` (such that every "
            "directed edge `(u, v)` has `u` appearing before `v`) exists if and only if the graph is:"
        ),
        "code_snippet": None,
        "option_a": "Any connected undirected graph",
        "option_b": "A strongly connected directed graph with at least one cycle",
        "option_c": "A bipartite undirected graph",
        "option_d": "A Directed Acyclic Graph (DAG)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Any directed cycle `v_1 -> v_2 -> ... -> v_1` makes linear precedence impossible; "
            "conversely every finite DAG has at least one in-degree-0 source and admits a topological sort."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "question_text": (
            "What is the worst-case time complexity of Dijkstra's algorithm using adjacency lists "
            "and a binary min-heap, and why does its greedy invariant fail when negative-weight "
            "edges are present?"
        ),
        "code_snippet": None,
        "option_a": (
            "`O((|V| + |E|) log |V|)`; it fails with negative weights because a vertex settled "
            "with minimum tentative distance could later be improved through a negative-weight detour"
        ),
        "option_b": "`O(|V| * |E|)`; it fails only on graphs with self-loops",
        "option_c": "`O(|V|^3)`; it always loops infinitely even on negative-edge DAGs",
        "option_d": "`O(|V| + |E|)`; binary heaps cannot store floating-point distances",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Up to `|V|` `extractMin` and `|E|` `decreaseKey` heap operations each cost `O(log |V|)`; "
            "greedy finality assumes subpath extensions never decrease path cost (`w >= 0`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "question_text": (
            "Run Kruskal's Minimum Spanning Tree (MST) algorithm on vertices `{A, B, C, D, E}` "
            "with weighted undirected edges below. What is the MST total weight and which edges "
            "are rejected due to cycle formation?"
        ),
        "code_snippet": "Edges: (A,B)=1, (B,C)=2, (A,C)=3, (C,D)=4, (B,D)=5, (D,E)=6, (C,E)=7",
        "option_a": "Weight 10; only `(C,E)=7` is rejected",
        "option_b": "Weight 13 using `(A,B), (B,C), (C,D), (D,E)`, skipping `(A,C)=3` and `(B,D)=5` as cycles",
        "option_c": "Weight 14 using `(A,B), (A,C), (C,D), (D,E)`",
        "option_d": "Weight 15 using `(B,C), (A,C), (B,D), (D,E)`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Sorted scan picks `(A,B)=1` and `(B,C)=2`, skips `(A,C)=3` (`A-B-C` already connected), "
            "picks `(C,D)=4`, skips `(B,D)=5` (`B-C-D` connected), and picks `(D,E)=6`: `1 + 2 + 4 + 6 = 13`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "question_text": (
            "Why must every deterministic comparison-based sorting algorithm perform `Omega(n log n)` "
            "element comparisons in the worst case?"
        ),
        "code_snippet": None,
        "option_a": (
            "A binary comparison decision tree distinguishing all `n!` input permutations needs "
            "at least `n!` leaves, so its height `h` satisfies `2^h >= n!`, giving `h >= log2(n!) = Omega(n log n)`"
        ),
        "option_b": "Because swapping two array elements takes `O(log n)` CPU cycles",
        "option_c": "Because QuickSort's pivot is always the minimum element",
        "option_d": "Because Radix Sort and Counting Sort also perform `Omega(n log n)` comparisons",
        "correct_option": AnswerOption.A,
        "explanation": (
            "By Stirling's approximation `log2(n!) = n log2(n) - O(n) = Omega(n log n)`, establishing "
            "the information-theoretic lower bound for comparison-based sorting."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come218-graphs-sorting",
        "question_text": (
            "During 3-color Depth-First Search on a directed graph (`WHITE` = unvisited, "
            "`GRAY` = currently on recursion stack, `BLACK` = finished), which edge condition "
            "proves the existence of a directed cycle?"
        ),
        "code_snippet": None,
        "option_a": "Exploring an edge from a `GRAY` vertex to a `BLACK` vertex",
        "option_b": "Exploring an edge from a `GRAY` vertex to a `WHITE` vertex",
        "option_c": "Having more than one `WHITE` connected component",
        "option_d": "Exploring a back edge from the current `GRAY` vertex to an ancestor that is also `GRAY`",
        "correct_option": AnswerOption.D,
        "explanation": (
            "An edge to a `BLACK` vertex may simply be a harmless cross/forward edge in a DAG; "
            "a cycle exists iff DFS reaches an active ancestor still `GRAY` on the recursion stack."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 226 Unit 1: come226-data-rep-isa (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "come226-data-rep-isa",
        "question_text": (
            "What decimal value does the 32-bit IEEE-754 single-precision word `0xC1280000` "
            "(1 sign bit, 8-bit bias-127 exponent, 23-bit fraction) represent?"
        ),
        "code_snippet": "Hex: 0xC1280000 = 1_10000010_01010000000000000000000_2",
        "option_a": "-10.5",
        "option_b": "-5.25",
        "option_c": "+10.5",
        "option_d": "-21.0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Sign `s = 1` (negative); biased exponent `10000010_2 = 130` gives `e = 130 - 127 = 3`; "
            "significand `1.0101_2 = 1 + 1/4 + 1/16 = 1.3125`; `-1.3125 * 2^3 = -10.5`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "question_text": (
            "A little-endian RISC-V processor executes a 32-bit store of `0x12345678` to "
            "aligned byte address `0x1000`. Which single byte is stored at address `0x1000`?"
        ),
        "code_snippet": None,
        "option_a": "0x12",
        "option_b": "0x78",
        "option_c": "0x34",
        "option_d": "0x56",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Little-endian byte ordering stores the least-significant byte (`0x78`) at the lowest "
            "byte address (`0x1000`) and `0x12` at `0x1003`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "question_text": (
            "Assume register `x10` holds the base address of 32-bit integer array "
            "`int32_t A[] = {10, 20, 30, 40, 50}`. What value is placed in `x7` after the "
            "RV32I sequence below executes?"
        ),
        "code_snippet": (
            "lw   x5, 8(x10)\n"
            "lw   x6, 16(x10)\n"
            "addi x5, x5, -6\n"
            "add  x7, x5, x6"
        ),
        "option_a": "54",
        "option_b": "64",
        "option_c": "74",
        "option_d": "84",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Each `int32_t` spans 4 bytes, so `8(x10)` loads `A[2] = 30` into `x5` and `16(x10)` "
            "loads `A[4] = 50` into `x6`; `x5` becomes `30 - 6 = 24`, and `x7 = 24 + 50 = 74`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "question_text": (
            "Suppose byte `0xFF` resides in memory at address `0(x10)` on a 32-bit RISC-V core. "
            "How do `lb x5, 0(x10)` and `lbu x6, 0(x10)` populate `x5` and `x6`?"
        ),
        "code_snippet": (
            "lb  x5, 0(x10)\n"
            "lbu x6, 0(x10)"
        ),
        "option_a": "Both set their destination register to `0x000000FF`",
        "option_b": "Both set their destination register to `0xFFFFFFFF`",
        "option_c": "`lb` produces `0x000000FF` while `lbu` produces `0xFFFFFFFF`",
        "option_d": "`lb` sign-extends bit 7 to `0xFFFFFFFF` (-1), whereas `lbu` zero-extends to `0x000000FF` (255)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`lb` treats the loaded byte as signed two's complement and replicates bit 7 across "
            "bits `31:8`, whereas `lbu` fills bits `31:8` with zeros for unsigned byte data."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "question_text": (
            "Under the standard RISC-V / MIPS calling convention, why must a non-leaf procedure "
            "push return address `ra` (`x1`) and any modified `s0`-`s11` registers onto its stack "
            "frame before executing a nested `jal` call?"
        ),
        "code_snippet": None,
        "option_a": (
            "Because `jal` overwrites `ra` with the nested call's return address, and the ABI "
            "guarantees callers that callee-saved registers `s0`-`s11` are preserved across calls"
        ),
        "option_b": "Because hardware automatically zeroes `x1`-`x31` on every `jal` instruction",
        "option_c": "Because `t0`-`t6` temporary registers cannot be read inside non-leaf functions",
        "option_d": "Because stack pointer `sp` increments upward on procedure entry",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Without saving `ra` on the stack, returning to the outer caller becomes impossible "
            "once an inner `jal` clobbers `ra`; `s*` registers are callee-saved while `t*`/`a*` are caller-saved."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come226-data-rep-isa",
        "question_text": (
            "Why does the RV32I `B-type` conditional branch format (`beq`, `bne`, `blt`) omit bit `0` "
            "from its 12 encoded immediate bits and represent PC-relative offsets as multiples of `2` bytes?"
        ),
        "code_snippet": None,
        "option_a": "Because RV32I cannot branch backward to negative offsets",
        "option_b": "Because branch targets are absolute physical addresses rather than PC-relative",
        "option_c": "Because data memory cannot address odd byte offsets",
        "option_d": (
            "Because all RISC-V instructions (including 16-bit compressed instructions) are at least "
            "2-byte aligned, so bit `0` is always `0`, doubling signed branch reach to `[-4096, +4094]` bytes"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Encoding bits `imm[12:1]` with implicit `imm[0] = 0` supports 16-bit RVC alignment "
            "while doubling the branch range compared with storing an always-zero LSB."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 226 Unit 2: come226-datapath-pipelining (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "come226-datapath-pipelining",
        "question_text": (
            "A benchmark executes `2.0 * 10^9` instructions on a `2.5 GHz` processor with an "
            "average `CPI` of `1.5`. Using the CPU performance equation, what is the CPU execution time?"
        ),
        "code_snippet": "IC = 2.0e9, f_clk = 2.5 GHz, CPI = 1.5",
        "option_a": "0.8 seconds",
        "option_b": "1.2 seconds",
        "option_c": "1.875 seconds",
        "option_d": "3.0 seconds",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`CPU Time = (IC * CPI) / f_clk = (2.0 * 10^9 * 1.5) / (2.5 * 10^9) = 3.0 / 2.5 = 1.2 s`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "question_text": (
            "In a classic single-cycle RISC-V / MIPS datapath, which combination of main control "
            "signals must be asserted while executing store-word `sw rs2, offset(rs1)`?"
        ),
        "code_snippet": None,
        "option_a": "MemRead = 1, MemWrite = 1, RegWrite = 0",
        "option_b": "MemRead = 0, MemWrite = 1, RegWrite = 1",
        "option_c": "MemRead = 0, MemWrite = 1, RegWrite = 0",
        "option_d": "MemRead = 1, MemWrite = 0, RegWrite = 1",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`sw` computes `rs1 + imm` in the ALU and writes `rs2` into data memory (`MemWrite = 1`), "
            "without reading memory (`MemRead = 0`) or modifying the register file (`RegWrite = 0`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "question_text": (
            "Hardware stage delays are `IF = 200 ps`, `ID = 150 ps`, `EX = 250 ps`, `MEM = 200 ps`, "
            "and `WB = 100 ps`, with `20 ps` pipeline-register overhead per stage. What are the "
            "minimum clock periods for (1) a single-cycle CPU and (2) a 5-stage pipelined CPU?"
        ),
        "code_snippet": "Stages: 200, 150, 250, 200, 100 ps; pipeline latch overhead: 20 ps",
        "option_a": "900 ps single-cycle and 200 ps pipelined",
        "option_b": "920 ps single-cycle and 250 ps pipelined",
        "option_c": "1250 ps single-cycle and 270 ps pipelined",
        "option_d": "900 ps single-cycle and 270 ps pipelined",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Single-cycle `T_clk` must accommodate the critical-path `lw` sum `200 + 150 + 250 + 200 + 100 = 900 ps`; "
            "the 5-stage pipeline is paced by the slowest stage plus register overhead: `max(...) + 20 = 250 + 20 = 270 ps`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "question_text": (
            "On a 5-stage `IF/ID/EX/MEM/WB` pipeline equipped with full `EX/MEM -> EX` and "
            "`MEM/WB -> EX` ALU forwarding paths, how many stall cycles (`nop` bubbles) are "
            "required for the sequence below?"
        ),
        "code_snippet": (
            "lw   x5, 0(x10)\n"
            "sub  x6, x5, x7\n"
            "or   x8, x5, x9"
        ),
        "option_a": (
            "1 stall cycle between `lw` and `sub` (because `lw` data is ready only at the end "
            "of `MEM`), after which `MEM/WB -> EX` forwarding supplies `x5`"
        ),
        "option_b": "0 stall cycles, because `EX/MEM -> EX` forwards `x5` immediately",
        "option_c": "2 stall cycles between `lw` and `sub`",
        "option_d": "3 stall cycles in total",
        "correct_option": AnswerOption.A,
        "explanation": (
            "A load-use hazard cannot forward backward in time from the end of `MEM` to the start "
            "of the same cycle's `EX`; stalling `sub` (and `or`) by 1 cycle aligns `lw`'s `MEM/WB` with `sub`'s `EX`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "question_text": (
            "A 5-stage pipeline has ideal base `CPI = 1.0`. In a workload, `20%` of instructions "
            "are loads (`25%` of loads trigger a `1`-cycle load-use stall) and `15%` are conditional "
            "branches (`40%` mispredicted, `2`-cycle flush penalty each). What is the effective `CPI`?"
        ),
        "code_snippet": "Loads: 20% (25% stall x 1 cyc); Branches: 15% (40% mispred x 2 cyc)",
        "option_a": "1.11",
        "option_b": "1.17",
        "option_c": "1.35",
        "option_d": "1.45",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`CPI_eff = 1.0 + (0.20 * 0.25 * 1) + (0.15 * 0.40 * 2) = 1.0 + 0.05 + 0.12 = 1.17`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come226-datapath-pipelining",
        "question_text": (
            "When an inner loop executes 9 taken backward branches followed by 1 not-taken exit "
            "(`TTTTTTTTTN`) repeatedly inside an outer loop, why does a 2-bit saturating dynamic "
            "branch predictor outperform a 1-bit predictor?"
        ),
        "code_snippet": None,
        "option_a": "Because a 2-bit predictor eliminates all branch instructions at compile time",
        "option_b": "Because a 1-bit predictor predicts not-taken on every single iteration",
        "option_c": (
            "Because a 1-bit predictor flips state on the single loop-exit miss and mispredicts "
            "twice per inner-loop run, whereas a 2-bit counter needs two consecutive misses to flip "
            "and mispredicts only once per inner-loop run"
        ),
        "option_d": "Because 2-bit predictors resolve branch targets during `WB`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "In steady state on `TTTTTTTTTN`, a 1-bit predictor misses on `N` (exit) and again on "
            "the first `T` of the next entry (`80%` accuracy), whereas a 2-bit saturating counter stays in `Predict Taken` (`90%`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 226 Unit 3: come226-memory-hierarchy-caches (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "question_text": (
            "Which locality principle explains why loading an entire `64-byte` cache line on a "
            "single `4-byte` miss accelerates sequential array traversal `for (i = 0; i < N; i++) sum += A[i]`?"
        ),
        "code_snippet": None,
        "option_a": "Temporal locality of the instruction program counter only",
        "option_b": "Branch-history locality",
        "option_c": (
            "Spatial locality: fetching one missed block brings the next 15 contiguous 4-byte "
            "elements into cache so those accesses hit"
        ),
        "option_d": "Register renaming locality",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Spatial locality states that addresses near a recently accessed address are likely "
            "to be referenced soon; multi-word cache lines amortize one miss across consecutive elements."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "question_text": (
            "A 32-bit byte-addressed CPU uses a `32 KiB` (`2^15` bytes) direct-mapped cache with "
            "`64-byte` (`2^6` bytes) cache blocks. What are the bit widths of `(Tag, Index, Byte Offset)`?"
        ),
        "code_snippet": "Address = 32 bits, Capacity = 32 KiB, Block = 64 B, Direct-mapped",
        "option_a": "15-bit Tag, 11-bit Index, 6-bit Byte Offset",
        "option_b": "18-bit Tag, 8-bit Index, 6-bit Byte Offset",
        "option_c": "16-bit Tag, 10-bit Index, 6-bit Byte Offset",
        "option_d": "17-bit Tag, 9-bit Index, 6-bit Byte Offset",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Byte offset = `log2(64) = 6` bits; number of lines = `2^15 / 2^6 = 2^9 = 512` (`9` index bits); "
            "Tag = `32 - 9 - 6 = 17` bits."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "question_text": (
            "Reconfigure a `64 KiB` (`2^16` bytes) cache with `64-byte` blocks on a 32-bit "
            "byte-addressed CPU as a `4-way` set-associative cache. How many sets does it have "
            "and what are `(Tag, Set Index, Byte Offset)`?"
        ),
        "code_snippet": "Address = 32 bits, Capacity = 64 KiB, Block = 64 B, 4-way set-associative",
        "option_a": "256 sets; 18-bit Tag, 8-bit Set Index, 6-bit Byte Offset",
        "option_b": "1024 sets; 16-bit Tag, 10-bit Set Index, 6-bit Byte Offset",
        "option_c": "512 sets; 17-bit Tag, 9-bit Set Index, 6-bit Byte Offset",
        "option_d": "128 sets; 19-bit Tag, 7-bit Set Index, 6-bit Byte Offset",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Total blocks = `2^16 / 2^6 = 1024`; with `4` ways per set there are `1024 / 4 = 256 = 2^8` sets "
            "(`8` Set-Index bits), `6` Byte-Offset bits, and `32 - 8 - 6 = 18` Tag bits."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "question_text": (
            "A two-level cache hierarchy has L1 hit time `1` cycle, L1 local miss rate `5%`, "
            "L2 hit time `12` cycles, L2 local miss rate `20%`, and DRAM miss penalty `100` cycles. "
            "What is the Average Memory Access Time (`AMAT`)?"
        ),
        "code_snippet": "AMAT = Hit_L1 + MR_L1 * (Hit_L2 + MR_L2 * Penalty_DRAM)",
        "option_a": "1.6 cycles",
        "option_b": "2.6 cycles",
        "option_c": "6.6 cycles",
        "option_d": "13.0 cycles",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`AMAT = 1 + 0.05 * (12 + 0.20 * 100) = 1 + 0.05 * 32 = 1 + 1.6 = 2.6 cycles`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "question_text": (
            "What is the function of the per-line `dirty` bit in a write-back cache?"
        ),
        "code_snippet": None,
        "option_a": (
            "Write hits modify only the cache line and set `dirty = 1`, deferring lower-memory "
            "write-back until that modified line is eventually evicted"
        ),
        "option_b": "It marks cache lines containing corrupted ECC parity so the CPU halts",
        "option_c": "It forces every store instruction to stall until DRAM acknowledges the write",
        "option_d": "It indicates whether an instruction line contains a conditional branch",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Write-back coalesces repeated stores to the same cache block in L1, writing the block "
            "to L2/DRAM only on eviction when `dirty == 1`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come226-memory-hierarchy-caches",
        "question_text": (
            "A 32-bit virtual-memory system uses `4 KiB` (`2^12` bytes) pages and `4-byte` Page "
            "Table Entries (PTEs). How wide is the Virtual Page Number (VPN) and how much memory "
            "would a flat single-level page table consume per process?"
        ),
        "code_snippet": "VA = 32 bits, Page = 4 KiB (2^12 B), PTE = 4 B",
        "option_a": "12-bit VPN requiring 16 KiB per process",
        "option_b": "16-bit VPN requiring 256 KiB per process",
        "option_c": "20-bit VPN requiring 1 MiB per process",
        "option_d": "20-bit VPN (`2^20` entries) requiring `4 MiB` per process",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Page offset = `12` bits, leaving `32 - 12 = 20` VPN bits (`2^20 = 1,048,576` pages); "
            "`2^20 * 4 B = 4 MiB` per process, motivating multi-level hierarchical page tables."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 222 Unit 1: eee222-diodes-rectifiers (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "question_text": (
            "What happens physically inside an abrupt silicon PN junction when an external "
            "reverse-bias voltage `V_R` is applied (`P` terminal negative relative to `N`)?"
        ),
        "code_snippet": None,
        "option_a": (
            "The space-charge depletion region widens, increasing the electrostatic barrier so "
            "majority diffusion stops and only a tiny reverse saturation current `I_S` flows"
        ),
        "option_b": "The depletion region collapses to zero width and large forward current flows",
        "option_c": "Donor and acceptor dopant atoms migrate physically across the metallurgical junction",
        "option_d": "Thermal voltage `V_T` drops to `0 V`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Reverse bias pulls mobile holes and electrons away from the junction, uncovering more "
            "uncovered ions, widening `W`, and reducing junction capacitance `C_j`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "question_text": (
            "A `5.0 V` DC voltage source drives a `1.0 kOhm` series resistor and a forward-biased "
            "silicon diode modeled with constant voltage drop `V_D,on = 0.7 V`. What is the diode "
            "current `I_D`?"
        ),
        "code_snippet": "V_S = 5.0 V, R = 1.0 kOhm, V_D,on = 0.7 V",
        "option_a": "5.0 mA",
        "option_b": "4.3 mA",
        "option_c": "3.6 mA",
        "option_d": "0.7 mA",
        "correct_option": AnswerOption.B,
        "explanation": (
            "By KVL, `I_D = (V_S - V_D,on) / R = (5.0 - 0.7) / 1000 = 4.3 mA` (`> 0`, confirming conduction)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "question_text": (
            "A `50 Hz` transformer secondary with peak voltage `V_s,peak = 12.0 V` feeds a "
            "4-diode full-wave silicon bridge rectifier (`V_D,on = 0.7 V` per diode) across a "
            "resistive load `R_L`. What are `V_out,peak` and the output ripple frequency `f_ripple`?"
        ),
        "code_snippet": "V_s,peak = 12.0 V, f_line = 50 Hz, 4-diode bridge (V_D,on = 0.7 V)",
        "option_a": "V_out,peak = 11.3 V and f_ripple = 50 Hz",
        "option_b": "V_out,peak = 11.3 V and f_ripple = 100 Hz",
        "option_c": "V_out,peak = 10.6 V and f_ripple = 100 Hz",
        "option_d": "V_out,peak = 10.6 V and f_ripple = 50 Hz",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Each half-cycle routes current through two bridge diodes in series (`12.0 - 2 * 0.7 = 10.6 V`), "
            "and inverting negative half-cycles doubles the fundamental ripple frequency to `2 * 50 = 100 Hz`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "question_text": (
            "At room temperature (`V_T = 25 mV`, ideality factor `n = 1`), what is the small-signal "
            "incremental diode resistance `r_d` at DC operating point `I_DQ = 2.0 mA`?"
        ),
        "code_snippet": "r_d = (n * V_T) / I_DQ,  V_T = 25 mV,  n = 1,  I_DQ = 2.0 mA",
        "option_a": "350 Ohm",
        "option_b": "50 Ohm",
        "option_c": "25 Ohm",
        "option_d": "12.5 Ohm",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Linearizing `i_D = I_S exp(v_D / V_T)` around `I_DQ` gives `g_d = I_DQ / V_T` and "
            "`r_d = 25 mV / 2.0 mA = 12.5 Ohm`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "question_text": (
            "In a Zener shunt regulator, `V_S = 15 V` feeds series resistor `R_S = 200 Ohm` into "
            "a reverse-connected Zener (`V_Z = 10 V`, `r_z = 0`, `I_ZK = 1 mA`) in parallel with "
            "load `R_L = 1.0 kOhm`. Find load voltage `V_L`, Zener current `I_Z`, and Zener power `P_Z`."
        ),
        "code_snippet": "V_S = 15 V, R_S = 200 Ohm, V_Z = 10 V, R_L = 1.0 kOhm",
        "option_a": "V_L = 10 V, I_Z = 15 mA, and P_Z = 150 mW",
        "option_b": "V_L = 10 V, I_Z = 25 mA, and P_Z = 250 mW",
        "option_c": "V_L = 12.5 V, I_Z = 0 mA, and P_Z = 0 mW",
        "option_d": "V_L = 10 V, I_Z = 10 mA, and P_Z = 100 mW",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Unloaded divider voltage is `15 * (1000 / 1200) = 12.5 V > 10 V`, so the Zener regulates "
            "at `V_L = 10 V`: `I_S = (15 - 10) / 200 = 25 mA`, `I_L = 10 / 1000 = 10 mA`, "
            "`I_Z = 25 - 10 = 15 mA >= I_ZK`, and `P_Z = 10 V * 15 mA = 150 mW`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee222-diodes-rectifiers",
        "question_text": (
            "Using the small-ripple full-wave approximation `V_r,pp = V_p / (2 * f_line * R_L * C)`, "
            "what filter capacitance `C` limits peak-to-peak ripple to `0.5 V` when `f_line = 50 Hz`, "
            "`V_p = 10 V`, and `R_L = 1.0 kOhm`?"
        ),
        "code_snippet": "V_r,pp = V_p / (2 * f * R_L * C),  V_p = 10 V, f = 50 Hz, R_L = 1 kOhm, V_r,pp = 0.5 V",
        "option_a": "20 uF",
        "option_b": "100 uF",
        "option_c": "400 uF",
        "option_d": "200 uF",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`C = V_p / (2 * f * R_L * V_r,pp) = 10 / (2 * 50 * 1000 * 0.5) = 10 / 50000 = 2.0e-4 F = 200 uF`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 222 Unit 2: eee222-bjt-biasing-amplifiers (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "question_text": (
            "Which base-emitter (`BE`) and base-collector (`BC`) junction bias conditions define "
            "the forward-active and saturation modes of an NPN bipolar transistor?"
        ),
        "code_snippet": None,
        "option_a": "Forward-active: BE reverse, BC forward; Saturation: both reverse",
        "option_b": "Forward-active: BE forward, BC reverse; Saturation: both BE and BC forward-biased",
        "option_c": "Forward-active: both forward-biased; Saturation: BE forward, BC reverse",
        "option_d": "Forward-active: both reverse-biased; Saturation: BE reverse, BC forward",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Linear amplification requires emitter carrier injection (`BE` forward) and collector "
            "sweeping (`BC` reverse); when `V_C` drops below `V_B`, `BC` forward-biases into saturation."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "question_text": (
            "An NPN transistor operating in the forward-active region has current gain `beta = 99` "
            "and DC base current `I_B = 20 uA`. What are `I_C` and `I_E`?"
        ),
        "code_snippet": "beta = 99, I_B = 20 uA",
        "option_a": "I_C = 2.00 mA and I_E = 1.98 mA",
        "option_b": "I_C = 1.98 mA and I_E = 1.96 mA",
        "option_c": "I_C = 1.98 mA and I_E = 2.00 mA",
        "option_d": "I_C = 0.99 mA and I_E = 1.00 mA",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`I_C = beta * I_B = 99 * 20 uA = 1.98 mA`, and `I_E = (beta + 1) * I_B = 100 * 20 uA = 2.00 mA`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "question_text": (
            "In an emitter-biased NPN circuit (`beta = 100`, `V_BE,on = 0.7 V`), Thevenin base "
            "supply `V_BB = 3.7 V` connects through `R_B = 49 kOhm` to the base, `R_E = 1.0 kOhm` "
            "connects emitter to ground, and `R_C = 3.0 kOhm` connects collector to `V_CC = 12.0 V`. "
            "What is the exact DC Q-point `(I_C, V_CE)`?"
        ),
        "code_snippet": "V_BB = 3.7 V, R_B = 49 kOhm, R_E = 1 kOhm, R_C = 3 kOhm, V_CC = 12 V, beta = 100",
        "option_a": "I_C = 3.00 mA and V_CE = 0.00 V",
        "option_b": "I_C = 2.00 mA and V_CE = 6.00 V",
        "option_c": "I_C = 1.50 mA and V_CE = 5.98 V",
        "option_d": "I_C = 2.00 mA and V_CE = 3.98 V (forward-active)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`I_B = (3.7 - 0.7) / (49k + 101 * 1k) = 3.0 / 150k = 20 uA`, giving `I_C = 2.00 mA` and "
            "`I_E = 2.02 mA`; `V_C = 12 - 2.00 * 3 = 6.00 V`, `V_E = 2.02 V`, so `V_CE = 6.00 - 2.02 = 3.98 V`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "question_text": (
            "At `V_T = 25 mV`, an NPN transistor with `beta = 100` is biased at `I_CQ = 2.5 mA`. "
            "What are its hybrid-pi transconductance `g_m` and base-emitter input resistance `r_pi`?"
        ),
        "code_snippet": "V_T = 25 mV, beta = 100, I_CQ = 2.5 mA",
        "option_a": "g_m = 100 mA/V and r_pi = 1.0 kOhm",
        "option_b": "g_m = 40 mA/V and r_pi = 2.5 kOhm",
        "option_c": "g_m = 100 mA/V and r_pi = 10 Ohm",
        "option_d": "g_m = 10 mA/V and r_pi = 10 kOhm",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`g_m = I_CQ / V_T = 2.5 mA / 25 mV = 0.10 A/V = 100 mA/V`, and `r_pi = beta / g_m = 100 / 0.10 = 1.0 kOhm`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "question_text": (
            "A grounded-emitter (bypassed `R_E`) common-emitter amplifier has `g_m = 40 mA/V`, "
            "Early output resistance `r_o = 60 kOhm`, collector resistor `R_C = 6.0 kOhm`, and "
            "AC-coupled load `R_L = 12.0 kOhm` (driven by an ideal AC voltage source). What is "
            "its midband small-signal voltage gain `A_v = v_out / v_in`?"
        ),
        "code_snippet": "g_m = 40 mA/V, r_o = 60 kOhm, R_C = 6 kOhm, R_L = 12 kOhm",
        "option_a": "-160 V/V",
        "option_b": "-150 V/V",
        "option_c": "+150 V/V",
        "option_d": "-240 V/V",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`R_C || R_L = (6 * 12) / 18 = 4.0 kOhm`; `4.0k || 60k = 240 / 64 = 3.75 kOhm`; "
            "`A_v = -g_m * (R_C || R_L || r_o) = -(40 mA/V) * (3.75 kOhm) = -150 V/V`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee222-bjt-biasing-amplifiers",
        "question_text": (
            "An NPN inverter switch (`beta = 50`, `V_BE,on = 0.7 V`, `V_CE,sat = 0.2 V`) uses "
            "`V_CC = 5.0 V`, collector resistor `R_C = 1.0 kOhm`, and base resistor `R_B = 10 kOhm` "
            "driven by `V_in = 5.0 V`. In which mode does the transistor operate and what is `I_C`?"
        ),
        "code_snippet": "V_in = 5 V, R_B = 10 kOhm, V_CC = 5 V, R_C = 1 kOhm, beta = 50",
        "option_a": "Forward-active with `I_C = 21.5 mA`",
        "option_b": "Cutoff with `I_C = 0 mA`",
        "option_c": "Saturation with `I_C = 4.8 mA` and `V_CE = 0.2 V`",
        "option_d": "Reverse-active with `I_C = 2.5 mA`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`I_B = (5.0 - 0.7) / 10k = 0.43 mA`; active `beta * I_B = 21.5 mA` exceeds the maximum "
            "collector current `(5.0 - 0.2) / 1k = 4.8 mA`, driving the BJT into hard saturation (`beta_forced ≈ 11.2 < 50`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 222 Unit 3: eee222-mosfet-biasing-amplifiers (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "question_text": (
            "For an n-channel enhancement MOSFET with threshold voltage `V_tn > 0`, which terminal "
            "inequalities guarantee operation in the saturation (pinch-off) region?"
        ),
        "code_snippet": None,
        "option_a": "V_GS < V_tn and V_DS >= 0",
        "option_b": "V_GS > V_tn and V_DS < V_GS - V_tn",
        "option_c": "V_GS > V_tn and V_DS >= V_GS - V_tn",
        "option_d": "V_GS > 0 and V_DS >= V_GS",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Forming the inversion channel requires `V_GS > V_tn` (overdrive `V_OV = V_GS - V_tn > 0`), "
            "and pinching off the drain end requires `V_DS >= V_OV`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "question_text": (
            "Why is the steady-state DC gate current `I_G` taken as `0 A` in MOSFET biasing calculations?"
        ),
        "code_snippet": None,
        "option_a": "Because gate and source are internally shorted inside the package",
        "option_b": "Because threshold voltage cancels any applied gate potential",
        "option_c": "Because MOSFETs conduct only when reverse-biased",
        "option_d": "Because a thin oxide dielectric (`SiO2` / high-k) electrically insulates the gate from the channel",
        "correct_option": AnswerOption.D,
        "explanation": (
            "The insulated MOS gate behaves as a capacitor: DC gate current is essentially zero, "
            "giving infinite low-frequency input resistance at the gate terminal."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "question_text": (
            "An NMOS transistor (`V_tn = 1.0 V`, `k_n = mu_n C_ox (W/L) = 2.0 mA/V^2`, `lambda = 0`, "
            "with saturation law `I_D = 0.5 * k_n * (V_GS - V_tn)^2`) has grounded source `V_S = 0 V`, "
            "gate bias `V_G = 3.0 V`, and drain resistor `R_D = 2.0 kOhm` to `V_DD = 12.0 V`. "
            "Find its operating region, `I_D`, and `V_DS`."
        ),
        "code_snippet": "V_G = 3 V, V_S = 0 V, V_tn = 1 V, k_n = 2 mA/V^2, R_D = 2 kOhm, V_DD = 12 V",
        "option_a": "Saturation with `I_D = 4.0 mA` and `V_DS = 4.0 V`",
        "option_b": "Triode with `I_D = 4.0 mA` and `V_DS = 1.0 V`",
        "option_c": "Saturation with `I_D = 8.0 mA` and `V_DS = -4.0 V`",
        "option_d": "Cutoff with `I_D = 0 mA` and `V_DS = 12.0 V`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Overdrive `V_OV = 3.0 - 1.0 = 2.0 V`; assuming saturation gives `I_D = 0.5 * 2.0 * 2.0^2 = 4.0 mA` "
            "and `V_DS = 12.0 - 4.0 * 2.0 = 4.0 V >= V_OV = 2.0 V`, confirming saturation."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "question_text": (
            "An NMOS common-source amplifier (`lambda = 0`) is biased in saturation at `I_DQ = 2.0 mA` "
            "with overdrive `V_OV = V_GS - V_tn = 0.5 V` and drain resistor `R_D = 2.5 kOhm`. What "
            "are its transconductance `g_m` and small-signal voltage gain `A_v = -g_m * R_D`?"
        ),
        "code_snippet": "I_DQ = 2.0 mA, V_OV = 0.5 V, R_D = 2.5 kOhm, lambda = 0",
        "option_a": "g_m = 4.0 mA/V and A_v = -10 V/V",
        "option_b": "g_m = 8.0 mA/V and A_v = -20 V/V",
        "option_c": "g_m = 8.0 mA/V and A_v = +20 V/V",
        "option_d": "g_m = 2.0 mA/V and A_v = -5 V/V",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`g_m = 2 * I_DQ / V_OV = (2 * 2.0 mA) / 0.5 V = 8.0 mA/V`, and `A_v = -(8.0 mA/V)(2.5 kOhm) = -20 V/V`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "question_text": (
            "Neglecting channel-length modulation (`lambda = 0`) and body effect (`g_mb = 0`), "
            "what is the midband small-signal voltage gain `v_out / v_in` of an NMOS common-source "
            "stage with drain resistor `R_D` and unbypassed source degeneration resistor `R_S`?"
        ),
        "code_snippet": None,
        "option_a": "A_v = -(g_m * R_D) / (1 + g_m * R_S)",
        "option_b": "A_v = -g_m * (R_D + R_S)",
        "option_c": "A_v = +(g_m * R_S) / (1 + g_m * R_S)",
        "option_d": "A_v = -(R_D / R_S) regardless of g_m",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Because `v_gs = v_in - i_d * R_S` and `i_d = g_m * v_gs`, solving gives `i_d = g_m * v_in / (1 + g_m * R_S)` "
            "and `v_out = -i_d * R_D = -(g_m * R_D) / (1 + g_m * R_S) * v_in`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee222-mosfet-biasing-amplifiers",
        "question_text": (
            "Why does a static complementary CMOS logic inverter consume virtually zero DC static "
            "power in both steady logic `0` (`V_in = 0 V`) and logic `1` (`V_in = V_DD`) states?"
        ),
        "code_snippet": None,
        "option_a": "Because neither transistor ever enters triode mode",
        "option_b": "Because load capacitance absorbs all DC supply current",
        "option_c": "Because both NMOS and PMOS stay in saturation simultaneously at `V_in = 0 V`",
        "option_d": (
            "Because in either steady logic state one transistor (NMOS or PMOS) is in cutoff, "
            "preventing any direct DC conduction path between `V_DD` and ground"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "At `V_in = 0 V` NMOS is off (`V_out = V_DD`), and at `V_in = V_DD` PMOS is off (`V_out = 0 V`), "
            "so significant power (`C_L * V_DD^2 * f`) is dissipated only during switching transitions."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- STAT 208 Unit 1: stat208-probability-bayes (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "stat208-probability-bayes",
        "question_text": (
            "Events `A` and `B` satisfy `P(A) = 0.45`, `P(B) = 0.35`, and `P(A intersect B) = 0.15`. "
            "What are `P(A union B)` and `P(A^c intersect B^c)`?"
        ),
        "code_snippet": "P(A) = 0.45,  P(B) = 0.35,  P(A n B) = 0.15",
        "option_a": "P(A union B) = 0.65 and P(A^c intersect B^c) = 0.35",
        "option_b": "P(A union B) = 0.80 and P(A^c intersect B^c) = 0.20",
        "option_c": "P(A union B) = 0.65 and P(A^c intersect B^c) = 0.15",
        "option_d": "P(A union B) = 0.50 and P(A^c intersect B^c) = 0.50",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`P(A u B) = 0.45 + 0.35 - 0.15 = 0.65`; by De Morgan's law, `P(A^c n B^c) = 1 - P(A u B) = 0.35`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "question_text": (
            "Suppose `P(A) = 0.40` and `P(B) = 0.50`. Can `A` and `B` be simultaneously "
            "mutually exclusive (disjoint) and statistically independent?"
        ),
        "code_snippet": None,
        "option_a": "Yes, whenever `P(A) + P(B) < 1`",
        "option_b": "No, because disjointness forces `P(A n B) = 0` while independence requires `P(A n B) = P(A)P(B) = 0.20`",
        "option_c": "Yes, because mutually exclusive events never influence each other",
        "option_d": "Only if `A` and `B` are complementary events",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Two positive-probability events that are disjoint convey maximal negative information "
            "(`P(A | B) = 0 != P(A)`), so they are strongly dependent, never independent."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "question_text": (
            "A network link connects router `C1` (reliability `0.90`) in series with a parallel "
            "redundant pair of switches `C2` (`0.80`) and `C3` (`0.75`). Assuming independent "
            "component failures, what is the end-to-end link reliability?"
        ),
        "code_snippet": "System: C1 (0.90) --[ C2 (0.80) || C3 (0.75) ]--",
        "option_a": "0.540",
        "option_b": "0.720",
        "option_c": "0.855",
        "option_d": "0.950",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Parallel block reliability is `1 - (1 - 0.80)(1 - 0.75) = 1 - 0.05 = 0.95`; "
            "in series with `C1`, overall reliability is `0.90 * 0.95 = 0.855`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "question_text": (
            "Three assembly lines manufacture PCBs: Line A makes `50%` (`2%` defect rate), "
            "Line B makes `30%` (`4%` defect rate), and Line C makes `20%` (`4%` defect rate). "
            "A randomly chosen PCB is defective. What are `P(Defective)` and `P(Line B | Defective)`?"
        ),
        "code_snippet": "A: 50% (2% def),  B: 30% (4% def),  C: 20% (4% def)",
        "option_a": "P(Defective) = 0.100 and P(Line B | Defective) = 0.30",
        "option_b": "P(Defective) = 0.030 and P(Line B | Defective) = 0.33",
        "option_c": "P(Defective) = 0.032 and P(Line B | Defective) = 0.375",
        "option_d": "P(Defective) = 0.030 and P(Line B | Defective) = 0.40",
        "correct_option": AnswerOption.D,
        "explanation": (
            "By Total Probability, `P(D) = 0.50(0.02) + 0.30(0.04) + 0.20(0.04) = 0.010 + 0.012 + 0.008 = 0.030`; "
            "by Bayes' rule, `P(B | D) = 0.012 / 0.030 = 0.40`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "question_text": (
            "A router buffer contains `6` high-priority packets and `4` low-priority packets. "
            "Three packets are drawn uniformly without replacement. Given that at least `2` of "
            "the drawn packets are high-priority, what is the conditional probability that all `3` "
            "are high-priority?"
        ),
        "code_snippet": None,
        "option_a": "1/4 (0.25)",
        "option_b": "1/6 (approx. 0.167)",
        "option_c": "1/3 (approx. 0.333)",
        "option_d": "2/3 (approx. 0.667)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Out of `C(10, 3) = 120` triples, `C(6, 3) = 20` have 3 high-priority packets and "
            "`C(6, 2) * C(4, 1) = 15 * 4 = 60` have exactly 2; thus `P(3 | >= 2) = 20 / (20 + 60) = 1/4`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "stat208-probability-bayes",
        "question_text": (
            "A continuous random variable `X` has probability density `f(x) = c * x * (2 - x)` "
            "for `0 <= x <= 2` and `0` elsewhere. What are the normalizing constant `c` and `P(X >= 1)`?"
        ),
        "code_snippet": "f(x) = c * x * (2 - x)  on [0, 2]",
        "option_a": "c = 3/2 and P(X >= 1) = 1/2",
        "option_b": "c = 3/4 and P(X >= 1) = 1/4",
        "option_c": "c = 1/2 and P(X >= 1) = 1/2",
        "option_d": "c = 3/4 and P(X >= 1) = 1/2",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`integral_0^2 (2x - x^2) dx = [x^2 - x^3 / 3]_0^2 = 4 - 8/3 = 4/3`, so `c = 3/4`; "
            "symmetry of `x(2 - x)` about `x = 1` on `[0, 2]` gives `P(X >= 1) = 1/2`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- STAT 208 Unit 2: stat208-random-variables-distributions (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "stat208-random-variables-distributions",
        "question_text": (
            "If `X ~ Binomial(n = 20, p = 0.25)` counts corrupted frames among 20 independent "
            "transmissions, what are the expectation `E[X]` and variance `Var(X)`?"
        ),
        "code_snippet": "X ~ Binomial(n = 20, p = 0.25)",
        "option_a": "E[X] = 5.0 and Var(X) = 5.00",
        "option_b": "E[X] = 5.0 and Var(X) = 3.75",
        "option_c": "E[X] = 4.0 and Var(X) = 3.00",
        "option_d": "E[X] = 5.0 and Var(X) = 1.25",
        "correct_option": AnswerOption.B,
        "explanation": (
            "For `Binomial(n, p)`, `E[X] = n * p = 20 * 0.25 = 5.0` and `Var(X) = n * p * (1 - p) = 5.0 * 0.75 = 3.75`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "question_text": (
            "HTTP requests arrive at a microservice according to a Poisson process with rate "
            "`lambda = 3` requests/second. What is the exact probability `P(X >= 2)` of observing "
            "at least 2 arrivals in a 1-second window?"
        ),
        "code_snippet": "X ~ Poisson(lambda = 3),  P(X = k) = e^(-3) * 3^k / k!",
        "option_a": "1 - 3 * e^(-3)",
        "option_b": "4.5 * e^(-3)",
        "option_c": "1 - 4 * e^(-3)",
        "option_d": "1 - e^(-3)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`P(X >= 2) = 1 - P(X = 0) - P(X = 1) = 1 - e^(-3) - 3 * e^(-3) = 1 - 4 * e^(-3)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "question_text": (
            "Random variables `X` and `Y` are independent with `Var(X) = 4` and `Var(Y) = 9`. "
            "What is `Var(3X - 2Y + 7)`?"
        ),
        "code_snippet": "X _|_ Y,  Var(X) = 4,  Var(Y) = 9",
        "option_a": "0",
        "option_b": "30",
        "option_c": "79",
        "option_d": "72",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Additive constants shift the mean without changing spread, and coefficients square: "
            "`Var(3X - 2Y + 7) = 3^2 Var(X) + (-2)^2 Var(Y) = 9(4) + 4(9) = 72`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "question_text": (
            "Component lifetime `T` (in hours) follows `Exponential(lambda = 0.2 / hr)`. Given "
            "that the component has already survived `10` hours (`T > 10`), what is the conditional "
            "probability `P(T > 15 | T > 10)`?"
        ),
        "code_snippet": "T ~ Exponential(lambda = 0.2),  P(T > t) = e^(-0.2 * t)",
        "option_a": "e^(-1) (approx. 0.3679), identical to P(T > 5) by the memoryless property",
        "option_b": "e^(-3) (approx. 0.0498)",
        "option_c": "e^(-2) (approx. 0.1353)",
        "option_d": "0.5000",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`P(T > 15 | T > 10) = e^(-0.2 * 15) / e^(-0.2 * 10) = e^(-1) = P(T > 5)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "question_text": (
            "Cell lifetimes have mean `mu = 500` hours and standard deviation `sigma = 40` hours. "
            "Using the Central Limit Theorem for a random sample of `n = 64` cells (with standard "
            "normal `Phi(2.0) = 0.9772`), what are the standard error `SE`, `z`-score, and `P(X_bar > 510)`?"
        ),
        "code_snippet": "mu = 500, sigma = 40, n = 64, Phi(2.0) = 0.9772",
        "option_a": "SE = 40.0 hours, z = 0.25, and P(X_bar > 510) ≈ 0.4013",
        "option_b": "SE = 5.0 hours, z = 2.0, and P(X_bar > 510) ≈ 0.0228",
        "option_c": "SE = 0.625 hours, z = 16.0, and P(X_bar > 510) ≈ 0.0000",
        "option_d": "SE = 5.0 hours, z = 2.0, and P(X_bar > 510) ≈ 0.9772",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`SE = sigma / sqrt(n) = 40 / 8 = 5.0` hours; `z = (510 - 500) / 5.0 = 2.0`; "
            "upper-tail probability is `1 - Phi(2.0) = 1 - 0.9772 = 0.0228`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "stat208-random-variables-distributions",
        "question_text": (
            "Suppose `(X, Y)` takes the three pairs `(-1, 1)`, `(0, 0)`, and `(1, 1)` with equal "
            "probability `1/3` each. Which statement accurately describes `Cov(X, Y)` and independence?"
        ),
        "code_snippet": "Support: (-1, 1), (0, 0), (1, 1) with probability 1/3 each",
        "option_a": "Cov(X, Y) = 0, which proves X and Y are statistically independent",
        "option_b": "Cov(X, Y) = 2/3, so X and Y are positively correlated",
        "option_c": (
            "Cov(X, Y) = 0 (uncorrelated), yet X and Y are dependent because `Y = X^2` and "
            "`P(X = 0, Y = 0) = 1/3 != P(X = 0)P(Y = 0) = 1/9`"
        ),
        "option_d": "Cov(X, Y) = -1/3, so X and Y are negatively correlated",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`E[X] = 0` and `E[XY] = (-1 + 0 + 1)/3 = 0`, so `Cov(X, Y) = 0`; zero covariance only "
            "rules out linear correlation, whereas `Y = X^2` makes `Y` completely determined by `X`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- STAT 208 Unit 3: stat208-estimation-hypothesis-tests (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "question_text": (
            "Why does the unbiased sample variance estimator `s^2 = (1 / (n - 1)) * sum_{i=1}^n (X_i - X_bar)^2` "
            "divide by `n - 1` (Bessel's correction) instead of `n`?"
        ),
        "code_snippet": None,
        "option_a": "To guarantee that `s` (the sample standard deviation) is also strictly unbiased",
        "option_b": "Because one observation must always be discarded as an outlier",
        "option_c": (
            "Because centering around `X_bar` (which minimizes squared deviations in the sample) "
            "uses 1 degree of freedom and would bias expectation to `((n - 1)/n) * sigma^2` without `1 / (n - 1)`"
        ),
        "option_d": "Because `n - 1` is only used when `n > 30`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`E[sum (X_i - X_bar)^2] = (n - 1) * sigma^2`, so dividing by `n - 1` makes `E[s^2] = sigma^2`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "question_text": (
            "In classical Neyman-Pearson hypothesis testing of `H_0` versus `H_1`, how are "
            "Type I error (`alpha`), Type II error (`beta`), and statistical power defined?"
        ),
        "code_snippet": None,
        "option_a": "Type I accepts a false `H_0`; Type II rejects a true `H_0`; power is `1 - alpha`",
        "option_b": "Type I and Type II errors always sum to `1.0`",
        "option_c": "Power equals `alpha + beta`",
        "option_d": (
            "Type I rejects `H_0` when `H_0` is true (`alpha`), Type II fails to reject `H_0` "
            "when `H_1` is true (`beta`), and statistical power is `1 - beta`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Power `1 - beta = P(reject H_0 | H_1 true)` measures sensitivity to a real effect "
            "and increases with larger sample size `n` or larger true effect size."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "question_text": (
            "A random sample of `n = 100` backend API calls yields sample mean `x_bar = 84.0 ms` "
            "with known population standard deviation `sigma = 20.0 ms`. Using `z_{0.025} = 1.96`, "
            "what is the two-sided `95%` confidence interval for `mu`?"
        ),
        "code_snippet": "n = 100, x_bar = 84.0 ms, sigma = 20.0 ms, z_0.025 = 1.96",
        "option_a": "[80.08 ms, 87.92 ms]",
        "option_b": "[64.40 ms, 103.60 ms]",
        "option_c": "[82.04 ms, 85.96 ms]",
        "option_d": "[80.71 ms, 87.29 ms]",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Margin of error `ME = 1.96 * (20.0 / sqrt(100)) = 1.96 * 2.0 = 3.92 ms`, giving `[80.08, 87.92] ms`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "question_text": (
            "A normally distributed alloy batch (`sigma` unknown) yields `x_bar = 515 MPa` and "
            "sample standard deviation `s = 20 MPa` across `n = 16` specimens. For testing "
            "`H_0: mu = 500 MPa` against `H_1: mu > 500 MPa`, what are the `t` statistic and `df`?"
        ),
        "code_snippet": "n = 16, x_bar = 515, s = 20, mu_0 = 500",
        "option_a": "t = 3.00 with df = 16",
        "option_b": "t = 3.00 with df = 15",
        "option_c": "t = 0.75 with df = 15",
        "option_d": "t = 12.00 with df = 15",
        "correct_option": AnswerOption.B,
        "explanation": (
            "When `sigma` is unknown, `t = (x_bar - mu_0) / (s / sqrt(n)) = (515 - 500) / (20 / 4) = 3.00` "
            "with `df = n - 1 = 15`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "question_text": (
            "At a fixed confidence level and known `sigma`, by what factor must the sample size `n` "
            "be multiplied to shrink the confidence-interval margin of error `E = z_{alpha/2} * sigma / sqrt(n)` "
            "to one-third (`E / 3`) of its original width?"
        ),
        "code_snippet": None,
        "option_a": "Multiply `n` by 9",
        "option_b": "Multiply `n` by 3",
        "option_c": "Multiply `n` by sqrt(3)",
        "option_d": "Multiply `n` by 6",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Because `E` is proportional to `1 / sqrt(n)`, achieving `E' = E / 3` requires `sqrt(n') = 3 * sqrt(n)`, "
            "so `n' = 9 * n`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "stat208-estimation-hypothesis-tests",
        "question_text": (
            "Given an i.i.d. sample `x_1, ..., x_n` from an Exponential density `f(x; lambda) = lambda * e^(-lambda * x)` "
            "(`x >= 0, lambda > 0`), what are the log-likelihood `ell(lambda)` and Maximum Likelihood Estimator `lambda_hat`?"
        ),
        "code_snippet": "L(lambda) = prod_{i=1}^n lambda * exp(-lambda * x_i)",
        "option_a": "ell(lambda) = -n * ln(lambda) - sum(x_i) / lambda, giving lambda_hat = x_bar",
        "option_b": "ell(lambda) = n * ln(lambda) - lambda * sum(x_i), giving lambda_hat = x_bar",
        "option_c": "ell(lambda) = ln(lambda) - lambda * x_bar, giving lambda_hat = n / x_bar",
        "option_d": "ell(lambda) = n * ln(lambda) - lambda * sum(x_i), giving lambda_hat = 1 / x_bar",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`ell(lambda) = ln(lambda^n * exp(-lambda * sum x_i)) = n ln(lambda) - lambda * sum x_i`; "
            "setting `d ell / d lambda = n / lambda - sum x_i = 0` yields `lambda_hat = n / sum x_i = 1 / x_bar`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
