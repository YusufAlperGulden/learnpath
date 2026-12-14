"""Semester 2 Doğuş University Computer Engineering curriculum seed data.

Covers the four Semester 2 technical compulsory courses in the `curYil=3146` plan:
  - COME 108 Algorithms and Programming II (Java: recursion, classes & file I/O, searching & sorting)
  - EEE 102 Logic Circuits (number systems & Boolean algebra, K-maps & combinational MSI, latches & flip-flops)
  - MATH 112 Calculus II (integration techniques, sequences & Taylor series, multivariable calculus)
  - PHYS 102 Physics II (Coulomb & Gauss's law, potential/capacitance/DC circuits, magnetism & induction)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 108: Algorithms and Programming II (Java, 1211..1213) ---
    {
        "slug": "come108-java-recursion",
        "name": "COME 108: Recursion, Call Stack & Backtracking in Java",
        "description": (
            "Recursive problem decomposition, base vs recursive cases, JVM activation frames, "
            "recursion trees, logarithmic fast exponentiation, and recursive backtracking in Java."
        ),
        "display_order": 1211,
        "prereqs": ["come107-java-methods-arrays"],
    },
    {
        "slug": "come108-java-classes-files",
        "name": "COME 108: Classes, Constructors, References & File I/O in Java",
        "description": (
            "Defining custom Java classes, constructors, this references, static vs instance members, "
            "heap aliasing, checked exceptions, and buffered text file I/O with try-with-resources."
        ),
        "display_order": 1212,
        "prereqs": ["come108-java-recursion"],
    },
    {
        "slug": "come108-java-searching-sorting",
        "name": "COME 108: Searching & Sorting Algorithms in Java",
        "description": (
            "Linear vs binary search invariants, asymptotic comparison counts, selection and insertion "
            "sort, recursive merge sort and quicksort partitioning, and sorting stability."
        ),
        "display_order": 1213,
        "prereqs": ["come108-java-classes-files"],
    },
    # --- EEE 102: Logic Circuits (1221..1223) ---
    {
        "slug": "eee102-number-systems-boolean",
        "name": "EEE 102: Number Systems, Two's Complement & Boolean Algebra",
        "description": (
            "Binary, octal, and hexadecimal radix conversions, signed two's-complement arithmetic "
            "and overflow, Boolean postulates, De Morgan's theorems, and universal NAND/NOR gates."
        ),
        "display_order": 1221,
        "prereqs": [],
    },
    {
        "slug": "eee102-combinational-kmaps",
        "name": "EEE 102: Karnaugh Maps, Multiplexers & Binary Adders",
        "description": (
            "Canonical SOP/POS forms, 3- and 4-variable Karnaugh map minimization with don't-cares, "
            "multiplexers, decoders, half/full adders, and ripple-carry vs carry-lookahead delay."
        ),
        "display_order": 1222,
        "prereqs": ["eee102-number-systems-boolean"],
    },
    {
        "slug": "eee102-latches-flipflops",
        "name": "EEE 102: Latches, Edge-Triggered Flip-Flops & Sequential Basics",
        "description": (
            "Bistable cross-coupled NOR/NAND SR latches, level-sensitive gated D latches, "
            "edge-triggered D/JK/T flip-flops, characteristic equations, and setup/clock-to-Q timing."
        ),
        "display_order": 1223,
        "prereqs": ["eee102-combinational-kmaps"],
    },
    # --- MATH 112: Calculus II (1231..1233) ---
    {
        "slug": "math112-integration-techniques",
        "name": "MATH 112: Integration by Parts, Partial Fractions & Improper Integrals",
        "description": (
            "Integration by parts, trigonometric powers and substitutions, rational-function partial "
            "fractions, and convergence of Type I and Type II improper integrals."
        ),
        "display_order": 1231,
        "prereqs": ["math111-integrals-ftc"],
    },
    {
        "slug": "math112-sequences-series",
        "name": "MATH 112: Infinite Series, Convergence Tests & Taylor Series",
        "description": (
            "Monotone and bounded sequences, geometric and p-series, integral/comparison/ratio/root "
            "and alternating series tests, power-series radius of convergence, and Taylor/Maclaurin series."
        ),
        "display_order": 1232,
        "prereqs": ["math112-integration-techniques"],
    },
    {
        "slug": "math112-multivariable-calculus",
        "name": "MATH 112: Partial Derivatives, Gradients & Double Integrals",
        "description": (
            "Functions of several variables, partial derivatives, multivariable chain rule, gradient "
            "vectors, directional derivatives, saddle/extrema tests, and iterated double integrals."
        ),
        "display_order": 1233,
        "prereqs": ["math112-sequences-series"],
    },
    # --- PHYS 102: Physics II (1241..1243) ---
    {
        "slug": "phys102-electric-field-gauss",
        "name": "PHYS 102: Coulomb's Law, Electric Fields & Gauss's Law",
        "description": (
            "Electric charge quantization, Coulomb superposition, continuous charge distributions, "
            "electric flux, Gauss's law symmetries, and conductors in electrostatic equilibrium."
        ),
        "display_order": 1241,
        "prereqs": ["phys101-newton-work-energy"],
    },
    {
        "slug": "phys102-potential-capacitance-dc",
        "name": "PHYS 102: Electric Potential, Capacitance & Kirchhoff DC Circuits",
        "description": (
            "Electrostatic potential and equipotential surfaces, parallel-plate and dielectric "
            "capacitors, stored field energy, Ohm's law, Kirchhoff's loop/junction rules, and RC transients."
        ),
        "display_order": 1242,
        "prereqs": ["phys102-electric-field-gauss"],
    },
    {
        "slug": "phys102-magnetism-induction",
        "name": "PHYS 102: Magnetic Fields, Biot-Savart & Faraday-Lenz Induction",
        "description": (
            "Magnetic Lorentz force on charges and current-carrying conductors, cyclotron orbits, "
            "Biot-Savart and Ampere's laws, magnetic flux, Faraday's law, and Lenz's law."
        ),
        "display_order": 1243,
        "prereqs": ["phys102-potential-capacitance-dc"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 108 Unit 1: come108-java-recursion (5 EN + 2 TR) ---
    {
        "topic_slug": "come108-java-recursion",
        "title": "Coding with John: Recursion in Java Full Tutorial",
        "description": (
            "Step-by-step Java video explaining recursive base cases, stack-frame unwinding, "
            "and why unbounded recursion triggers StackOverflowError."
        ),
        "external_url": "https://www.youtube.com/watch?v=k-7jJP7QFEM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come108-java-recursion",
        "title": "Princeton IntroCS 2.3: Recursion, Towers of Hanoi & Call Trees",
        "description": (
            "University chapter analyzing Euclid's GCD, Towers of Hanoi, exponential Fibonnaci "
            "redundancy, and divide-and-conquer recursion trees in Java."
        ),
        "external_url": "https://introcs.cs.princeton.edu/java/23recursion/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come108-java-recursion",
        "title": "CodingBat Java Recursion-1: Base-Case & Inductive Coding Drills",
        "description": (
            "Interactive browser-graded Java problems practicing loop-free digit, string, "
            "and array recursion."
        ),
        "external_url": "https://codingbat.com/java/Recursion-1",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come108-java-recursion",
        "title": "CodingBat Java Recursion-2: Recursive Subset-Sum Backtracking",
        "description": (
            "Advanced Java backtracking challenges exploring include/exclude branching trees "
            "under group constraints."
        ),
        "external_url": "https://codingbat.com/java/Recursion-2",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come108-java-recursion",
        "title": "VisuAlgo Interactive Visualizer: Recursion Tree & Overlapping Subproblems",
        "description": (
            "Animates live recursive call trees and DAG subproblem sharing for classic "
            "recurrence relations."
        ),
        "external_url": "https://visualgo.net/en/recursion",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come108-java-recursion",
        "title": "Java Dersleri #43: Recursive (Özyineli) Metotlar",
        "description": (
            "Java'da özyineli metotların durma koşulunu (base case) ve çağrı yığını (call stack) "
            "üzerindeki çalışma sırasını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=I3_wU5fr3Zo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come108-java-recursion",
        "title": "Khan Academy Türkçe: Özyinelemeli (Recursive) Algoritmalar",
        "description": (
            "Faktöriyel, palindrom kontrolü ve Hanoi Kuleleri örnekleriyle özyinelemeli "
            "tasarım ilkelerini açıklayan Türkçe ders makalesi."
        ),
        "external_url": "https://tr.khanacademy.org/computing/computer-science/algorithms/recursive-algorithms/a/recursion",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 108 Unit 2: come108-java-classes-files (5 EN + 2 TR) ---
    {
        "topic_slug": "come108-java-classes-files",
        "title": "Dev.java Official Guide: Defining Classes and Creating Objects",
        "description": (
            "Explains field declarations, overloaded constructors, the `this` keyword, "
            "and object instantiation on the JVM heap."
        ),
        "external_url": "https://dev.java/learn/language/oop/classes-objects/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "title": "Coding with John: Java Constructors Full Tutorial",
        "description": (
            "Clarifies default vs parameterized constructors, constructor chaining, "
            "and field initialization pitfalls in Java."
        ),
        "external_url": "https://www.youtube.com/watch?v=pgBk8HC7jbU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "title": "Coding with John: Java File Input/Output with BufferedReader & BufferedWriter",
        "description": (
            "Practical walkthrough of reading and writing text files line-by-line in Java "
            "while handling checked IOExceptions cleanly."
        ),
        "external_url": "https://www.youtube.com/watch?v=ScUJx4aWRi0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "title": "Dev.java Official Guide: Common File I/O Tasks in Modern Java (`java.nio.file`)",
        "description": (
            "Covers `Path`, `Files.newBufferedReader`, `try-with-resources` automatic stream "
            "closing, and character encodings."
        ),
        "external_url": "https://dev.java/learn/api/io/modernio/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "title": "MIT 6.092 Introduction to Programming in Java: OOP & File Parsing Assignments",
        "description": (
            "Hands-on MIT Java lab assignments building multi-class object models and parsing "
            "structured data files."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-092-introduction-to-programming-in-java-january-iap-2010/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "title": "Java Dersleri #96: Dosya (File) Okuma ve Yazma İşlemleri",
        "description": (
            "Java'da FileReader, BufferedReader ve BufferedWriter sınıflarıyla metin dosyası "
            "işlemlerini örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=0vFZ3K_o2zU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "title": "Kodlama Vakti: Java'da Sınıflar (Class) ve Nesne Oluşturma",
        "description": (
            "Sınıf şablonları, nesne referansları ve kurucu metotların (constructor) temel "
            "kullanımını anlatan Türkçe yazılı kaynak."
        ),
        "external_url": "https://kodlamavakti.com/java/siniflar/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- COME 108 Unit 3: come108-java-searching-sorting (5 EN + 2 TR) ---
    {
        "topic_slug": "come108-java-searching-sorting",
        "title": "Coding with John: Binary Search in Java Tutorial",
        "description": (
            "Implements iterative and recursive binary search in Java, tracing low/high/mid "
            "indices and O(log n) halving."
        ),
        "external_url": "https://www.youtube.com/watch?v=NFhOrxtXXcM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "title": "Merge Sort in 3 Minutes: Visual Step-by-Step Trace",
        "description": (
            "Compact animation tracing recursive splitting and linear two-pointer merging "
            "with O(n log n) guaranteed runtime."
        ),
        "external_url": "https://www.youtube.com/watch?v=4VqmGXwpLqc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "title": "Princeton IntroCS 4.2: Sorting and Searching in Java",
        "description": (
            "Analyzes binary search, insertion sort, and mergesort in Java with empirical "
            "doubling benchmarks and asymptotic recurrences."
        ),
        "external_url": "https://introcs.cs.princeton.edu/java/42sort/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "title": "Princeton Algorithms (algs4) 2.3: Quicksort & Partitioning",
        "description": (
            "In-depth Java implementation and mathematical analysis of two-way and three-way "
            "quicksort partitioning and pivot randomization."
        ),
        "external_url": "https://algs4.cs.princeton.edu/23quicksort/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "title": "VisuAlgo Interactive Sorting Lab (Insertion, Selection, Merge, Quick)",
        "description": (
            "Step through array swaps, comparisons, and partition pivots on sorted, reverse-sorted, "
            "and duplicate-heavy inputs."
        ),
        "external_url": "https://visualgo.net/en/sorting",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "title": "BilgisayarKavramlari: Birleştirme Sıralaması (Merge Sort) ve Parçala-Fethet",
        "description": (
            "Parçala ve fethet (divide and conquer) yaklaşımını, birleştirme adımını ve "
            "O(n log n) karmaşıklık analizini anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=f9CNp_uuNJg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "title": "Khan Academy Türkçe: İkili Arama (Binary Search) Algoritması",
        "description": (
            "Sıralı dizilerde ikili arama adımlarını ve logaritmik karşılaştırma sayısını "
            "açıklayan Türkçe algoritma rehberi."
        ),
        "external_url": "https://tr.khanacademy.org/computing/computer-science/algorithms/binary-search/a/binary-search",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- EEE 102 Unit 1: eee102-number-systems-boolean (5 EN + 2 TR) ---
    {
        "topic_slug": "eee102-number-systems-boolean",
        "title": "Neso Academy: Introduction to Boolean Algebra & Logic Postulates",
        "description": (
            "Introduces Boolean variables, AND/OR/NOT operations, precedence rules, "
            "and algebraic identities used in gate-level simplification."
        ),
        "external_url": "https://www.youtube.com/watch?v=WW-NPtIzHwk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 13,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "title": "CircuitVerse Digital Logic Book: Signed Numbers & Two's Complement",
        "description": (
            "Compares sign-magnitude, one's complement, and two's complement encodings, "
            "covering sign extension and overflow detection."
        ),
        "external_url": "https://learn.circuitverse.org/docs/binary-representation/negative-quantities.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "title": "CircuitVerse Digital Logic Book: Boolean Algebra & De Morgan's Theorems",
        "description": (
            "Derives duality, absorption, consensus, and De Morgan's laws with gate-bubble "
            "equivalences."
        ),
        "external_url": "https://learn.circuitverse.org/docs/binary-algebra/boolean-algebra.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "title": "MIT 6.004 Computation Structures: Chapter 1 Binary Encoding Worksheet",
        "description": (
            "MIT digital systems worksheet testing hexadecimal conversions, two's-complement "
            "ranges, and bitwise logic."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c1/c1s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "title": "HDLBits Digital Logic Practice: 7458 Multi-Gate IC Design",
        "description": (
            "Interactive hardware simulation exercise wiring multi-input AND/OR logic networks "
            "modeled after the classic 7458 TTL chip."
        ),
        "external_url": "https://hdlbits.01xz.net/wiki/7458",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "title": "OHM Akademi — Sayısal Elektronik: Sayı Sistemlerine Giriş (2, 8, 10, 16 Tabanı)",
        "description": (
            "İkilik, sekizlik, onluk ve onaltılık sayı sistemleri arasındaki dönüşümleri "
            "örneklerle anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=q3cjsh3Ur2g",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "title": "Khan Academy Türkçe: Bitler, İkilik Sayılar ve Sayısal Gösterim",
        "description": (
            "Bit, bayt, ikilik taban dönüşümleri ve sayısal taşma kavramlarını içeren "
            "Türkçe konu modülü ve alıştırmalar."
        ),
        "external_url": "https://tr.khanacademy.org/computing/computers-and-internet/xcae6f4a7ff015e7d:digital-information",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- EEE 102 Unit 2: eee102-combinational-kmaps (5 EN + 2 TR) ---
    {
        "topic_slug": "eee102-combinational-kmaps",
        "title": "Neso Academy: Canonical Sum of Products (SOP) & Minterms",
        "description": (
            "Explains how truth-table rows map to minterms and canonical sum-of-products "
            "expressions prior to Karnaugh minimization."
        ),
        "external_url": "https://www.youtube.com/watch?v=xnLBbOYYnHM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "title": "CircuitVerse Digital Logic Book: 3- and 4-Variable Karnaugh Maps",
        "description": (
            "Interactive guide to Gray-code cell adjacency, prime implicants, toroidal edge "
            "wrap-around, and don't-care X conditions."
        ),
        "external_url": "https://learn.circuitverse.org/docs/logic-design/kmaps.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "title": "CircuitVerse Digital Logic Book: Multiplexers & MUX-Based Logic Synthesis",
        "description": (
            "Covers 2:1, 4:1, and 8:1 multiplexers, tree expansion, and implementing arbitrary "
            "Boolean functions with select lines."
        ),
        "external_url": "https://learn.circuitverse.org/docs/comb-msi/mux-demux.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "title": "CircuitVerse Digital Logic Book: Half, Full & Carry-Lookahead Adders",
        "description": (
            "Derives binary addition circuits, two's-complement adder/subtractors, and propagate/generate "
            "carry-lookahead equations."
        ),
        "external_url": "https://learn.circuitverse.org/docs/comb-msi/adders.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "title": "MIT 6.004 Computation Structures: Chapter 4 Combinational Logic Worksheet",
        "description": (
            "University worksheet practicing truth-table synthesis, Karnaugh simplification, "
            "and propagation-delay critical paths."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c4/c4s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "title": "OHM Akademi — Karnaugh Haritaları Bölüm 1: Harita Oluşturma ve Gray Kodu",
        "description": (
            "2, 3 ve 4 değişkenli Karnaugh haritalarının Gray kodu sırasıyla yerleşimini "
            "anlatan Türkçe sayısal tasarım videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=ej8yyZzpUhI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "title": "OHM Akademi — Karnaugh Haritaları Bölüm 2: Gruplandırma ve Sadeleştirme",
        "description": (
            "Karnaugh haritasında 2, 4 ve 8'li komşu hücre gruplamalarıyla en sade çarpımlar "
            "toplamı (SOP) ifadesini bulmayı gösteren Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=cze_I_pYjPA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- EEE 102 Unit 3: eee102-latches-flipflops (5 EN + 2 TR) ---
    {
        "topic_slug": "eee102-latches-flipflops",
        "title": "Neso Academy: NOR and NAND SR Latches Explained",
        "description": (
            "Traces set, reset, hold, and invalid states on cross-coupled NOR and NAND "
            "bistable latches."
        ),
        "external_url": "https://www.youtube.com/watch?v=kt8d3CYWGH4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "title": "CircuitVerse Digital Logic Book: Level-Sensitive SR and D Latches",
        "description": (
            "Explains gated D latches, transparency windows when enable is asserted, and "
            "why transparent feedback loops cause race oscillations."
        ),
        "external_url": "https://learn.circuitverse.org/docs/seq-ssi/latches.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "title": "CircuitVerse Digital Logic Book: Edge-Triggered D, JK & T Flip-Flops",
        "description": (
            "Covers master-slave and edge-triggered flip-flops, characteristic/excitation "
            "tables, and asynchronous preset/clear inputs."
        ),
        "external_url": "https://learn.circuitverse.org/docs/seq-ssi/flip-flops.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "title": "Falstad Live Circuit Applet: Interactive NAND SR Flip-Flop",
        "description": (
            "Toggle set/reset inputs in a live browser schematic to inspect voltage waveforms "
            "and bistable state retention."
        ),
        "external_url": "https://www.falstad.com/circuit/e-nandff.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "title": "MIT 6.004 Computation Structures: Chapter 5 Sequential Logic & Timing Worksheet",
        "description": (
            "Rigorous timing exercises computing setup, hold, contamination, and maximum "
            "clock frequency constraints across flip-flop pipelines."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c5/c5s3/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "title": "Ardışıl Devreler: Kombinasyonel vs Ardışıl Mantık ve Bellek Elemanları",
        "description": (
            "Geri besleme, durum (state) kavramı ve mandal/flip-flop tabanlı ardışıl devrelerin "
            "çalışma ilkelerini anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=JMTL11ujOsg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "title": "Khan Academy Türkçe: Elektrik Mühendisliğinde Sayısal Sinyaller",
        "description": (
            "Saat darbeleri (clock), lojik eşik gerilimleri ve sayısal işaretlerin zamanlama "
            "temellerini açıklayan Türkçe kaynak."
        ),
        "external_url": "https://tr.khanacademy.org/science/electrical-engineering/ee-Digital-signals",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- MATH 112 Unit 1: math112-integration-techniques (5 EN + 2 TR) ---
    {
        "topic_slug": "math112-integration-techniques",
        "title": "OpenStax Calculus Vol. 2 — 3.1: Integration by Parts",
        "description": (
            "Derives `∫ u dv = u*v - ∫ v du` from the product rule and applies LIATE selection "
            "to polynomial-exponential, logarithmic, and inverse-trig integrands."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-2/pages/3-1-integration-by-parts",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "title": "Integration by Partial Fractions: Distinct & Repeated Factors",
        "description": (
            "Worked video examples decomposing rational functions into linear and irreducible "
            "quadratic partial fractions."
        ),
        "external_url": "https://www.youtube.com/watch?v=6rXByMcuAyI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "title": "OpenStax Calculus Vol. 2 — 3.4: Partial Fractions",
        "description": (
            "Covers polynomial long division when deg(P) >= deg(Q), Heaviside cover-up, and "
            "equating coefficients for repeated roots."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-2/pages/3-4-partial-fractions",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "title": "OpenStax Calculus Vol. 2 — 3.7: Improper Integrals & Comparison Theorem",
        "description": (
            "Evaluates integrals over infinite intervals and across vertical asymptotes via "
            "one-sided limits and p-integral comparison."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-2/pages/3-7-improper-integrals",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "title": "Paul's Online Math Notes: Integration by Parts Practice Problems",
        "description": (
            "Graded-difficulty problem set with full worked solutions including tabular "
            "and cyclic `e^x cos(x)` integration by parts."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Problems/CalcII/IntegrationByParts.aspx",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "title": "BUders Kalkülüs: Kısmi İntegral Yöntemi (LAPTÜ Kuralı)",
        "description": (
            "Logaritmik, ters trigonometrik, polinom, trigonometrik ve üstel çarpımlarda `u` "
            "seçimini (LAPTÜ) örneklerle anlatan Türkçe üniversite ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=1gQpfwapdA8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "title": "Khan Academy Türkçe: İleri İntegral Alma Teknikleri ve Genelleştirilmiş İntegraller",
        "description": (
            "Kısmi integrasyon, basit kesirlere ayırma ve sınırlarında sonsuz bulunan "
            "integraller üzerine Türkçe konu anlatımı ve alıştırmalar."
        ),
        "external_url": "https://tr.khanacademy.org/math/ap-calculus-bc/bc-integration-new",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- MATH 112 Unit 2: math112-sequences-series (5 EN + 2 TR) ---
    {
        "topic_slug": "math112-sequences-series",
        "title": "Dr. Trefor Bazett: Choosing Which Series Convergence Test to Apply",
        "description": (
            "Strategic walkthrough testing 8 infinite series side-by-side with divergence, "
            "limit comparison, alternating, and ratio tests."
        ),
        "external_url": "https://www.youtube.com/watch?v=0wefqjpQyKM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "math112-sequences-series",
        "title": "OpenStax Calculus Vol. 2 — 5.6: Ratio and Root Tests",
        "description": (
            "Proves absolute convergence via the Ratio and n-th Root tests and highlights "
            "why `L = 1` requires endpoint re-testing."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-2/pages/5-6-ratio-and-root-tests",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math112-sequences-series",
        "title": "OpenStax Calculus Vol. 2 — 6.3: Taylor and Maclaurin Series",
        "description": (
            "Derives Taylor polynomials, Taylor's remainder bound, and standard Maclaurin "
            "expansions for `e^x`, `sin(x)`, `cos(x)`, `ln(1+x)`, and `1/(1-x)`."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-2/pages/6-3-taylor-and-maclaurin-series",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math112-sequences-series",
        "title": "Paul's Online Math Notes: Ratio Test Practice Problems",
        "description": (
            "Worked problem set practicing factorial, exponential, and power-series ratio "
            "limits."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Problems/CalcII/RatioTest.aspx",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "math112-sequences-series",
        "title": "Paul's Online Math Notes: Taylor & Maclaurin Series Practice Problems",
        "description": (
            "Advanced exercises constructing Taylor expansions around arbitrary centers `x = a` "
            "and composing known power series."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Problems/CalcII/TaylorSeries.aspx",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math112-sequences-series",
        "title": "BUders Calculus II: Taylor ve Maclaurin Seri Açılımları",
        "description": (
            "Bir fonksiyonun kuvvet serisi temsilini, Taylor katsayı formülünü ve temel "
            "Maclaurin açılımlarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=NqCPeLclcys",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "math112-sequences-series",
        "title": "Khan Academy Türkçe: Sonsuz Diziler, Yakınsaklık Testleri ve Kuvvet Serileri",
        "description": (
            "Geometrik seriler, p-serileri, oran testi, yakınsaklık yarıçapı ve Taylor "
            "polinomları üzerine Türkçe konu ve soru setleri."
        ),
        "external_url": "https://tr.khanacademy.org/math/ap-calculus-bc/bc-series-new",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 40,
    },
    # --- MATH 112 Unit 3: math112-multivariable-calculus (5 EN + 2 TR) ---
    {
        "topic_slug": "math112-multivariable-calculus",
        "title": "OpenStax Calculus Vol. 3 — 4.3: Partial Derivatives & Clairaut's Theorem",
        "description": (
            "Introduces first- and second-order partial derivatives `f_x`, `f_y`, `f_xy` "
            "and tangent slopes along coordinate slices."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-3/pages/4-3-partial-derivatives",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "title": "Dr. Trefor Bazett: Directional Derivatives & Steepest Ascent via the Gradient",
        "description": (
            "Geometric video deriving `D_u f = grad(f) . u` and proving why `grad(f)` points "
            "orthogonal to level curves in the direction of steepest ascent."
        ),
        "external_url": "https://www.youtube.com/watch?v=GJODOGq7cAY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "title": "OpenStax Calculus Vol. 3 — 4.6: Directional Derivatives and the Gradient",
        "description": (
            "Covers gradient vectors in 2D and 3D, unit-vector normalization, normal lines "
            "to level surfaces, and directional rate bounds."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-3/pages/4-6-directional-derivatives-and-the-gradient",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "title": "OpenStax Calculus Vol. 3 — 5.2: Double Integrals over General Regions",
        "description": (
            "Evaluates Type I and Type II iterated integrals using Fubini's Theorem and shows "
            "how sketching planar regions unlocks order-of-integration swaps."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-3/pages/5-2-double-integrals-over-general-regions",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "title": "Paul's Online Math Notes: Double Integrals & Fubini Practice Set",
        "description": (
            "Worked multivariable calculus exercises on rectangular and general-region "
            "iterated integrals."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Problems/CalcIII/DoubleIntegrals.aspx",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "title": "BUders Calculus II: Gradyan Vektörü (Gradient Vector) ve Yönlü Türev",
        "description": (
            "Çok değişkenli fonksiyonlarda gradyan vektörünün hesaplanmasını ve en hızlı "
            "artış yönünü açıklayan Türkçe üniversite ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=FsgaCDfcETs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "title": "Khan Academy Türkçe: Çok Değişkenli Fonksiyonlarda Kısmi Türev ve Gradyan",
        "description": (
            "Kısmi türev, teğet düzlem, çok değişkenli zincir kuralı ve yerel ekstremumlar "
            "üzerine Türkçe konu modülü ve alıştırmalar."
        ),
        "external_url": "https://tr.khanacademy.org/math/multivariable-calculus/multivariable-derivatives",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- PHYS 102 Unit 1: phys102-electric-field-gauss (5 EN + 2 TR) ---
    {
        "topic_slug": "phys102-electric-field-gauss",
        "title": "MIT 8.02 Lecture 1: Electric Charges, Polarization & Coulomb's Law",
        "description": (
            "Classic university lecture demonstrating charge conservation, induction, and "
            "vector Coulomb force superposition."
        ),
        "external_url": "https://www.youtube.com/watch?v=x1-SibwIPM4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 48,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "title": "OpenStax University Physics Vol. 2 — 5.3: Coulomb's Law",
        "description": (
            "Derives inverse-square electrostatic forces in vector form and solves discrete "
            "multi-charge equilibrium problems."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/5-3-coulombs-law",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "title": "OpenStax University Physics Vol. 2 — 6.2: Explaining Gauss's Law",
        "description": (
            "Connects closed-surface electric flux `∮ E . dA = q_enc / epsilon_0` to spherical, "
            "cylindrical, and planar Gaussian surfaces."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/6-2-explaining-gausss-law",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "title": "MIT 8.02 Electricity & Magnetism: Guided Problem-Solving Sessions",
        "description": (
            "MIT TEAL studio problem-solving sets with worked solutions on continuous charge "
            "integrals, Gauss's law shells, and conductors."
        ),
        "external_url": "https://ocw.mit.edu/courses/8-02-physics-ii-electricity-and-magnetism-spring-2007/pages/problem-solving/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "title": "PhET Interactive Simulation: Charges and Fields",
        "description": (
            "Place positive and negative point charges on a grid to measure electric-field "
            "superposition vectors and equipotential contours."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/charges-and-fields",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "title": "Prof. Dr. Necati Çelik — Fizik 2 (Ders 1): Elektrik Yükü ve Coulomb Yasası",
        "description": (
            "Yükün kuantumlu yapısı, iletken/yalıtkanlar ve vektörel Coulomb kuvveti örneklerini "
            "içeren Türkçe üniversite Fizik 2 ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=TQ4JSN-w-h8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "title": "PhET Türkçe Simülasyon: Elektrik Yükleri ve Alanları",
        "description": (
            "Noktasal yük dizilimlerinin oluşturduğu bileşke elektrik alan vektörlerini "
            "deneyerek ölçebileceğiniz Türkçe etkileşimli laboratuvar."
        ),
        "external_url": "https://phet.colorado.edu/tr/simulations/charges-and-fields",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    # --- PHYS 102 Unit 2: phys102-potential-capacitance-dc (5 EN + 2 TR) ---
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "title": "CrashCourse Physics #31: Capacitors and Kirchhoff's Rules",
        "description": (
            "Concise visual overview of parallel/series capacitor combinations and Kirchhoff's "
            "junction and loop conservation laws."
        ),
        "external_url": "https://www.youtube.com/watch?v=vuCJP_5KOlI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "title": "OpenStax University Physics Vol. 2 — 7.2: Electric Potential & Potential Difference",
        "description": (
            "Defines `Delta_V = -∫ E . dl`, relates electron-volts to electrostatic potential "
            "energy, and computes point-charge potentials."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/7-2-electric-potential-and-potential-difference",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "title": "OpenStax University Physics Vol. 2 — 8.2: Capacitors in Series and in Parallel",
        "description": (
            "Derives equivalent capacitance formulas and tracks charge vs voltage sharing "
            "across mixed capacitor networks."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/8-2-capacitors-in-series-and-in-parallel",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "title": "OpenStax University Physics Vol. 2 — 10.3: Kirchhoff's Junction & Loop Rules",
        "description": (
            "Solves multi-battery DC networks systematically using sign conventions for EMF "
            "sources and resistor voltage drops."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/10-3-kirchhoffs-rules",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "title": "PhET Interactive Simulation: Circuit Construction Kit (DC)",
        "description": (
            "Build multi-loop resistor networks with virtual ammeters and voltmeters to verify "
            "Ohm's law and Kirchhoff's rules."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/circuit-construction-kit-dc",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "title": "Prof. Dr. Necati Çelik — Fizik 2 (Ders 11): Doğru Akım Devreleri ve Kirchhoff Kuralları",
        "description": (
            "Eşdeğer direnç, elektromotor kuvvet, Kirchhoff düğüm/çevre kuralları ve RC devrelerini "
            "anlatan Türkçe üniversite Fizik 2 ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=j4W3S5GneG0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 42,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "title": "PhET Türkçe Simülasyon: Sığa (Kapasitans) Deneyi — Temel Öğeler",
        "description": (
            "Levha alanı ve levhalar arası uzaklık değiştiğinde sığa, yük ve depolanan "
            "elektriksel enerjiyi ölçebileceğiniz Türkçe laboratuvar."
        ),
        "external_url": "https://phet.colorado.edu/tr/simulations/capacitor-lab-basics",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    # --- PHYS 102 Unit 3: phys102-magnetism-induction (5 EN + 2 TR) ---
    {
        "topic_slug": "phys102-magnetism-induction",
        "title": "MIT 8.02 Lecture 16: Electromagnetic Induction, Faraday's Law & Lenz's Law",
        "description": (
            "Demonstrates changing magnetic flux, induced EMF polarity, eddy-current braking, "
            "and non-conservative induced electric fields."
        ),
        "external_url": "https://www.youtube.com/watch?v=nGQbA2jwkWI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "title": "OpenStax University Physics Vol. 2 — 11.3: Charged Particle Motion in a Magnetic Field",
        "description": (
            "Derives Lorentz magnetic force `F = q(v x B)`, right-hand rule cross products, "
            "cyclotron radius, and helical trajectories."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/11-3-motion-of-a-charged-particle-in-a-magnetic-field",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "title": "OpenStax University Physics Vol. 2 — 12.1: The Biot-Savart Law",
        "description": (
            "Integrates `dB = (mu_0 I / 4*pi) (dl x r_hat) / r^2` to find magnetic fields of "
            "long straight wires and circular current loops."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/12-1-the-biot-savart-law",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "title": "OpenStax University Physics Vol. 2 — 13.1: Faraday's Law of Induction",
        "description": (
            "Quantifies induced EMF `emf = -N dPhi_B/dt` across time-varying fields, rotating "
            "coils, and sliding motional-EMF rails."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-2/pages/13-1-faradays-law",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "title": "PhET Interactive Simulation: Faraday's Law Lab",
        "description": (
            "Move a bar magnet through single- and multi-turn coils to observe flux-change "
            "polarity and induced voltage spikes."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/faradays-law",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "title": "Prof. Dr. Necati Çelik — Fizik 2 (Ders 25): Faraday İndüksiyon Yasası ve Lenz Kuralı",
        "description": (
            "Manyetik akı değişimi, indüksiyon EMK'sı, Lenz yön kuralı ve hareket EMK'sını "
            "çözen Türkçe üniversite Fizik 2 ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=uvXlAq33epM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 44,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "title": "PhET Türkçe Simülasyon: Faraday Kanunu ve Elektromanyetik İndüksiyon",
        "description": (
            "Mıknatıs hareket hızı ve sarım sayısının indüksiyon akımı yönü ile büyüklüğüne "
            "etkisini gösteren Türkçe etkileşimli simülasyon."
        ),
        "external_url": "https://phet.colorado.edu/tr/simulations/faradays-law",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 108 Unit 1: come108-java-recursion (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "come108-java-recursion",
        "question_text": "What runtime error occurs in Java when a recursive method lacks a reachable base case?",
        "code_snippet": (
            "static int bad(int n) {\n"
            "    return 1 + bad(n - 1);\n"
            "}"
        ),
        "option_a": "StackOverflowError",
        "option_b": "NullPointerException",
        "option_c": "OutOfMemoryError on the string pool",
        "option_d": "ArrayIndexOutOfBoundsException",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Each recursive call pushes a new activation frame onto the thread's JVM call stack; "
            "without a terminating base case, stack memory is exhausted and Java throws `StackOverflowError`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come108-java-recursion",
        "question_text": "What integer does `sumTo(4)` return?",
        "code_snippet": (
            "static int sumTo(int n) {\n"
            "    if (n <= 1) return 1;\n"
            "    return n + sumTo(n - 1);\n"
            "}"
        ),
        "option_a": "24",
        "option_b": "10",
        "option_c": "9",
        "option_d": "4",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`sumTo(4)` expands to `4 + sumTo(3) = 4 + 3 + 2 + 1 = 10` (`24` would require multiplication `*` instead of `+`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come108-java-recursion",
        "question_text": "What is printed to standard output when `traceDigits(427)` is called?",
        "code_snippet": (
            "static void traceDigits(int n) {\n"
            "    if (n >= 10) {\n"
            "        traceDigits(n / 10);\n"
            "    }\n"
            "    System.out.print((n % 10) + \"-\");\n"
            "}"
        ),
        "option_a": "7-2-4-",
        "option_b": "427-",
        "option_c": "4-2-7-",
        "option_d": "4-2-",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Because `traceDigits(n / 10)` runs before `System.out.print`, printing happens while the call stack "
            "unwinds from `traceDigits(4)` (`4-`), then `traceDigits(42)` (`2-`), then `traceDigits(427)` (`7-`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come108-java-recursion",
        "question_text": "In the classic 3-peg Tower of Hanoi puzzle, what is the minimum number of disk moves needed for `n = 4` disks?",
        "code_snippet": "Recurrence: M(1) = 1,   M(n) = 2 * M(n - 1) + 1",
        "option_a": "8",
        "option_b": "16",
        "option_c": "7",
        "option_d": "15",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Solving `M(n) = 2 * M(n - 1) + 1` with `M(1) = 1` gives `M(n) = 2^n - 1`, so `M(4) = 2^4 - 1 = 15` moves."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come108-java-recursion",
        "question_text": "Including the initial `fib(4)` call, how many total invocations of `fib` execute when computing `fib(4)`?",
        "code_snippet": (
            "static int fib(int n) {\n"
            "    if (n <= 1) return n;\n"
            "    return fib(n - 1) + fib(n - 2);\n"
            "}"
        ),
        "option_a": "5",
        "option_b": "9",
        "option_c": "7",
        "option_d": "15",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Counting calls `C(n) = 1 + C(n - 1) + C(n - 2)` with `C(0) = 1` and `C(1) = 1` yields "
            "`C(2) = 3`, `C(3) = 5`, and `C(4) = 1 + 5 + 3 = 9` total invocations."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come108-java-recursion",
        "question_text": "What is the asymptotic time complexity of `fastPow(base, exp)` as a function of non-negative `exp`?",
        "code_snippet": (
            "static long fastPow(long base, int exp) {\n"
            "    if (exp == 0) return 1L;\n"
            "    long half = fastPow(base, exp / 2);\n"
            "    return (exp % 2 == 0) ? half * half : base * half * half;\n"
            "}"
        ),
        "option_a": "O(exp)",
        "option_b": "O(exp * log exp)",
        "option_c": "O(log exp)",
        "option_d": "O(1)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Storing `half = fastPow(base, exp / 2)` makes only ONE recursive call per level while halving `exp`, "
            "giving recurrence `T(exp) = T(exp / 2) + O(1) = O(log exp)` (calling `fastPow` twice per level would degrade to `O(exp)`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 108 Unit 2: come108-java-classes-files (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "come108-java-classes-files",
        "question_text": "What happens when compiling `new Point()` if `Point` defines only `public Point(int x, int y)`?",
        "code_snippet": (
            "class Point {\n"
            "    int x, y;\n"
            "    public Point(int x, int y) { this.x = x; this.y = y; }\n"
            "}\n"
            "// Caller: Point p = new Point();"
        ),
        "option_a": "Compiles and sets x = 0, y = 0 via the implicit default constructor",
        "option_b": "Compiles but throws InstantiationException at runtime",
        "option_c": "Compiles and leaves x and y uninitialized",
        "option_d": "Fails at compile time because Java stops generating a default no-arg constructor once any constructor is declared",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Java synthesizes a default `Point()` constructor ONLY when a class declares zero constructors; "
            "once `Point(int, int)` exists, `new Point()` is a compile-time error unless `Point()` is explicitly added."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "question_text": "What does the following Java object-reference snippet print?",
        "code_snippet": (
            "class Box { int val; Box(int v) { val = v; } }\n"
            "Box a = new Box(5);\n"
            "Box b = a;\n"
            "b.val = 12;\n"
            "System.out.println(a.val);"
        ),
        "option_a": "12",
        "option_b": "5",
        "option_c": "0",
        "option_d": "NullPointerException",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`Box b = a;` copies the object reference, not the object itself, so `a` and `b` alias the same `Box` "
            "instance on the heap and `b.val = 12` updates `a.val` to `12`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "question_text": "What is printed when comparing two `new String(\"DOU\")` instances with `==` versus `.equals(...)`?",
        "code_snippet": (
            "String s1 = new String(\"DOU\");\n"
            "String s2 = new String(\"DOU\");\n"
            "System.out.println((s1 == s2) + \" \" + s1.equals(s2));"
        ),
        "option_a": "true true",
        "option_b": "false true",
        "option_c": "true false",
        "option_d": "false false",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`new String(\"DOU\")` allocates two distinct `String` objects on the heap, so reference identity `s1 == s2` "
            "is `false`, whereas `s1.equals(s2)` compares character sequences and returns `true`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "question_text": "What does this class with both a `static` counter and an instance `id` print?",
        "code_snippet": (
            "class Ticket {\n"
            "    static int count = 0;\n"
            "    int id;\n"
            "    Ticket() { count++; id = count; }\n"
            "}\n"
            "Ticket t1 = new Ticket();\n"
            "Ticket t2 = new Ticket();\n"
            "Ticket t3 = new Ticket();\n"
            "System.out.println(t1.id + \" \" + t3.id + \" \" + Ticket.count);"
        ),
        "option_a": "3 3 3",
        "option_b": "1 1 1",
        "option_c": "1 3 3",
        "option_d": "0 2 3",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`static int count` is shared once across the `Ticket` class (`1 -> 2 -> 3`), while each object has its "
            "own `id` field (`t1.id == 1`, `t3.id == 3`), printing `1 3 3`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "question_text": (
            "When reading lines with `BufferedReader` inside a Java `try-with-resources` statement, what happens "
            "at end-of-file (EOF) and when leaving the `try` block?"
        ),
        "code_snippet": (
            "try (BufferedReader br = Files.newBufferedReader(path)) {\n"
            "    String line;\n"
            "    while ((line = br.readLine()) != null) {\n"
            "        process(line);\n"
            "    }\n"
            "}"
        ),
        "option_a": "`readLine()` returns `null` at EOF, and `br.close()` is called automatically even if `process(line)` throws an exception",
        "option_b": "`readLine()` returns `\"\"` at EOF, and `br` stays open unless `finally` calls `br.close()`",
        "option_c": "`readLine()` throws `EOFException` on the last line of every text file",
        "option_d": "`try-with-resources` suppresses all `IOException` errors without throwing or catching them",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`BufferedReader.readLine()` signals EOF by returning `null` (an empty line in the file returns `\"\"`), "
            "and `try-with-resources` guarantees deterministic `AutoCloseable.close()` on normal or exceptional exit."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come108-java-classes-files",
        "question_text": "Why does the method below fail to compile in Java?",
        "code_snippet": (
            "import java.nio.file.*;\n"
            "import java.util.List;\n\n"
            "static List<String> loadLines(String name) {\n"
            "    return Files.readAllLines(Path.of(name));\n"
            "}"
        ),
        "option_a": "`Path.of` cannot accept a `String` argument",
        "option_b": "`Files.readAllLines` returns `String[]`, not `List<String>`",
        "option_c": "`static` methods are not allowed to perform file I/O in Java",
        "option_d": "`IOException` is a checked exception that must be caught or declared with `throws IOException`",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`Files.readAllLines` declares `throws IOException`, which is a checked exception in Java; "
            "`loadLines` must either wrap the call in `try/catch (IOException e)` or add `throws IOException` to its header."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 108 Unit 3: come108-java-searching-sorting (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "come108-java-searching-sorting",
        "question_text": "Which precondition MUST hold on `int[] arr` for binary search to be guaranteed to find an existing target?",
        "code_snippet": None,
        "option_a": "`arr.length` must be an exact power of 2",
        "option_b": "All elements in `arr` must be strictly positive",
        "option_c": "`arr` must already be sorted in monotonic order matching the comparison logic",
        "option_d": "`arr` must contain no duplicate values",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Binary search discards half of the remaining range based on comparing `target` against `arr[mid]`; "
            "that elimination invariant is valid only when `arr` is sorted."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "question_text": (
            "On `int[] a = {2, 5, 8, 12, 16, 23, 38};`, what sequence of `mid` indices does standard iterative "
            "binary search (`lo = 0, hi = 6, mid = lo + (hi - lo) / 2`) inspect to find `target = 23`?"
        ),
        "code_snippet": "Indices: 0:2,  1:5,  2:8,  3:12,  4:16,  5:23,  6:38",
        "option_a": "mid = 3, then mid = 4, then mid = 5",
        "option_b": "mid = 4, then mid = 5",
        "option_c": "mid = 3, then mid = 6, then mid = 5",
        "option_d": "mid = 3, then mid = 5",
        "correct_option": AnswerOption.D,
        "explanation": (
            "First probe: `lo = 0, hi = 6 -> mid = 3` (`a[3] == 12 < 23`), updating `lo = 4, hi = 6`. "
            "Second probe: `mid = 4 + (6 - 4) / 2 = 5` (`a[5] == 23`), finding `23` immediately."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "question_text": "Why do production Java libraries write `int mid = lo + (hi - lo) / 2;` instead of `int mid = (lo + hi) / 2;`?",
        "code_snippet": None,
        "option_a": "To avoid 32-bit signed `int` overflow when `lo + hi` exceeds `Integer.MAX_VALUE`",
        "option_b": "Because `(lo + hi) / 2` rounds upward whereas `lo + (hi - lo) / 2` rounds downward",
        "option_c": "Because Java forbids `+` inside array brackets",
        "option_d": "To reduce asymptotic complexity from O(n) to O(log n)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "For large arrays (`> 2^30` elements), `lo + hi` can overflow 32-bit signed `int` into a negative value "
            "and trigger `ArrayIndexOutOfBoundsException`, whereas `hi - lo` is non-negative and cannot overflow."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "question_text": (
            "How many element-to-element comparisons do Insertion Sort and Selection Sort perform on an array "
            "of `n` elements that is ALREADY sorted in ascending order?"
        ),
        "code_snippet": None,
        "option_a": "Both perform Theta(n) comparisons",
        "option_b": "Insertion Sort performs n - 1 = Theta(n) comparisons, whereas Selection Sort still performs n(n - 1)/2 = Theta(n^2)",
        "option_c": "Selection Sort performs Theta(n) comparisons, whereas Insertion Sort performs Theta(n^2)",
        "option_d": "Both perform n(n - 1)/2 = Theta(n^2) comparisons",
        "correct_option": AnswerOption.B,
        "explanation": (
            "On sorted input, Insertion Sort's inner `while` check immediately fails on the first comparison at each "
            "pass (`n - 1` total), whereas Selection Sort blindly scans every remaining element to confirm each minimum."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "question_text": "Which statement accurately characterizes standard top-down Merge Sort on an `n`-element array?",
        "code_snippet": None,
        "option_a": "Worst-case Theta(n^2) time, O(1) auxiliary space, unstable",
        "option_b": "Worst-case Theta(n log n) time, O(1) auxiliary space, unstable",
        "option_c": "Worst-case Theta(n) time on random inputs, O(n) auxiliary space, stable",
        "option_d": "Worst-case Theta(n log n) time, O(n) auxiliary array space, and stable when ties take from the left half first",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Top-down Merge Sort satisfies `T(n) = 2T(n/2) + Theta(n) = Theta(n log n)` in best, average, and worst cases, "
            "uses an `O(n)` temporary merge buffer, and preserves equal-key order when `left[i] <= right[j]`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come108-java-searching-sorting",
        "question_text": (
            "When deterministic Quicksort always selects the last element `a[hi]` as the pivot, which input "
            "triggers its worst-case `Theta(n^2)` time complexity?"
        ),
        "code_snippet": None,
        "option_a": "An array that is already sorted in strictly increasing (or strictly decreasing) order",
        "option_b": "An array whose median happens to sit at `a[hi]`",
        "option_c": "Only arrays whose length `n` is a prime number",
        "option_d": "No input, because Quicksort is worst-case O(n log n)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "On a sorted array, `a[hi]` is the maximum element, splitting `n` items into `n - 1` and `0` every time "
            "and yielding `T(n) = T(n - 1) + Theta(n) = Theta(n^2)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 102 Unit 1: eee102-number-systems-boolean (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "eee102-number-systems-boolean",
        "question_text": "What are the hexadecimal and unsigned decimal equivalents of the 8-bit binary number `10110110_2`?",
        "code_snippet": None,
        "option_a": "0xB6 and 182",
        "option_b": "0xA6 and 166",
        "option_c": "0xB6 and 178",
        "option_d": "0xD6 and 214",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Grouping into 4-bit nibbles gives `1011_2 = B_{16}` (`11`) and `0110_2 = 6_{16}`, so `0xB6 = 11 * 16 + 6 = 182`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "question_text": "What is the 8-bit two's-complement binary representation of decimal `-19`?",
        "code_snippet": None,
        "option_a": "10010011",
        "option_b": "11101101",
        "option_c": "11101100",
        "option_d": "11110011",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Starting from `+19 = 00010011_2`, inverting bits gives one's complement `11101100_2`, and adding `1` "
            "gives `11101101_2` (`-128 + 64 + 32 + 8 + 4 + 1 = -19`; `10010011` is sign-magnitude)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "question_text": "Applying De Morgan's Theorems to `F = (A' + B * C)'` produces which equivalent Boolean expression?",
        "code_snippet": None,
        "option_a": "A + B' * C'",
        "option_b": "A * B' * C'",
        "option_c": "A * (B' + C')",
        "option_d": "A' * (B' + C')",
        "correct_option": AnswerOption.C,
        "explanation": (
            "By De Morgan's Law `(X + Y)' = X' * Y'` and `(X * Y)' = X' + Y'`, `(A' + B*C)' = (A')' * (B*C)' = A * (B' + C')`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "question_text": "To what minimal two-literal form does `F(A, B) = A*B + A*B' + A'*B` simplify?",
        "code_snippet": None,
        "option_a": "A * B",
        "option_b": "A ^ B (XOR)",
        "option_c": "A + B'",
        "option_d": "A + B",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Factoring the first two terms gives `A*(B + B') + A'*B = A + A'*B`, and by absorption `(A + A')*(A + B) = A + B`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "question_text": (
            "Two 8-bit signed two's-complement numbers `X = 01010000_2` (`+80`) and `Y = 00111000_2` (`+56`) "
            "are added in an 8-bit ALU. What happens?"
        ),
        "code_snippet": "01010000 (+80) + 00111000 (+56) = 10001000",
        "option_a": "No overflow occurs; the signed 8-bit result is +136",
        "option_b": "Signed two's-complement overflow occurs because +136 exceeds +127, producing negative bit pattern 10001000 (-120)",
        "option_c": "Carry-out C_out = 1, which guarantees zero signed overflow",
        "option_d": "Only unsigned overflow occurs, while the signed result remains valid",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Signed 8-bit two's complement covers `[-128, +127]`. Adding two positive operands (`MSB = 0`) that yield "
            "`MSB = 1` (`10001000_2 = -120`) sets signed overflow `V = C_7 ^ C_8 = 1 ^ 0 = 1`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee102-number-systems-boolean",
        "question_text": "What is the minimum number of 2-input NAND gates required to build a 2-input `XOR` gate (`A ^ B`)?",
        "code_snippet": None,
        "option_a": "3",
        "option_b": "5",
        "option_c": "4",
        "option_d": "2",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Computing `t1 = (A*B)'`, `t2 = (A*t1)'`, `t3 = (B*t1)'`, and `Y = (t2*t3)' = A*B' + A'*B` realizes `A ^ B` "
            "using the theoretical minimum of `4` two-input NAND gates."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 102 Unit 2: eee102-combinational-kmaps (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "eee102-combinational-kmaps",
        "question_text": "How many select input lines are required by an `8-to-1` (`8:1`) multiplexer?",
        "code_snippet": None,
        "option_a": "8",
        "option_b": "4",
        "option_c": "2",
        "option_d": "3",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Addressing `2^k = 8` distinct data inputs uniquely requires `k = log_2(8) = 3` select lines (`S_2, S_1, S_0`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "question_text": "Which Boolean equations define the `Sum` and `C_out` outputs of a 1-bit Full Adder with inputs `A`, `B`, and `C_in`?",
        "code_snippet": None,
        "option_a": "Sum = A ^ B ^ C_in,   C_out = A*B + C_in*(A ^ B)",
        "option_b": "Sum = A + B + C_in,   C_out = A * B * C_in",
        "option_c": "Sum = A ^ B,   C_out = A * B",
        "option_d": "Sum = (A * B) ^ C_in,   C_out = A + B",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`Sum` is `1` when an odd number of `(A, B, C_in)` are `1` (`A ^ B ^ C_in`), and `C_out` is `1` when "
            "at least two inputs are `1` (`A*B + C_in*(A ^ B)`). Option C describes only a Half Adder."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "question_text": "Using a 3-variable Karnaugh map, simplify `F(A, B, C) = sum m(1, 3, 5, 7)` (where `A` is MSB and `C` is LSB).",
        "code_snippet": "Minterms in binary (ABC): 001, 011, 101, 111",
        "option_a": "A * C",
        "option_b": "C",
        "option_c": "B' * C + A * C",
        "option_d": "C'",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Across the 4-cell group `{001, 011, 101, 111}`, both `A` and `B` take all four combinations `00, 01, 10, 11` "
            "and cancel out, while `C = 1` holds everywhere, leaving `F = C`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "question_text": (
            "In a 4-variable Karnaugh map, what single prime implicant covers the four corner minterms "
            "`F(A, B, C, D) = sum m(0, 2, 8, 10)` (`A` MSB, `D` LSB)?"
        ),
        "code_snippet": "Corners (ABCD): m0=0000, m2=0010, m8=1000, m10=1010",
        "option_a": "A' * C'",
        "option_b": "B * D",
        "option_c": "B' * D'",
        "option_d": "A' * B' * D'",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Wrapping around both horizontal and vertical K-map edges groups `0000, 0010, 1000, 1010`: `A` and `C` change, "
            "while `B = 0` and `D = 0` remain invariant, yielding `B' * D'`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "question_text": (
            "To implement `F(A, B, C) = sum m(1, 2, 6, 7)` using one `4:1` MUX with select lines `S_1 = A` and `S_0 = B`, "
            "what signals should be wired to data inputs `(I_0, I_1, I_2, I_3)`?"
        ),
        "code_snippet": "AB=00 -> {m0,m1};  AB=01 -> {m2,m3};  AB=10 -> {m4,m5};  AB=11 -> {m6,m7}",
        "option_a": "(C, C', 0, 1)",
        "option_b": "(C', C, 0, 1)",
        "option_c": "(1, C', 0, C)",
        "option_d": "(C, C', 1, 0)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "For `AB=00`, only `m1` (`C=1`) is in `F`, so `I_0 = C`; for `AB=01`, only `m2` (`C=0`) is in `F`, so `I_1 = C'`; "
            "for `AB=10`, neither `m4` nor `m5` is present (`I_2 = 0`); for `AB=11`, both `m6, m7` are present (`I_3 = 1`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee102-combinational-kmaps",
        "question_text": (
            "Why does a Carry-Lookahead Adder (CLA) outperform an `n`-bit Ripple-Carry Adder (RCA) for wide words?"
        ),
        "code_snippet": "G_i = A_i * B_i,   P_i = A_i ^ B_i,   C_{i+1} = G_i + P_i * C_i",
        "option_a": "CLA eliminates all XOR gates so every sum bit equals G_i",
        "option_b": "RCA requires flip-flops between bit stages whereas CLA is combinational",
        "option_c": "CLA uses fewer transistors than RCA while having identical O(n) carry delay",
        "option_d": "RCA's worst-case carry delay grows linearly O(n) across stages, whereas CLA expands carries directly from G_i and P_i in two-level/tree gate logic",
        "correct_option": AnswerOption.D,
        "explanation": (
            "In an RCA, `C_n` waits sequentially for `C_1, C_2, ..., C_{n-1}` (`O(n)` gate delay), whereas CLA "
            "precomputes generate `G_i` and propagate `P_i` signals in parallel to resolve carries in `O(1)` two-level (or `O(log n)` tree) delay."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- EEE 102 Unit 3: eee102-latches-flipflops (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "eee102-latches-flipflops",
        "question_text": "What distinguishes a positive-edge-triggered D flip-flop from a level-sensitive gated D latch?",
        "code_snippet": None,
        "option_a": "A D latch stores 2 bits whereas a D flip-flop stores 1 bit",
        "option_b": "A D flip-flop updates Q continuously while CLK = 1, whereas a D latch updates only on rising edges",
        "option_c": "A D latch is transparent whenever Enable = 1, whereas a positive-edge D flip-flop samples D only on the 0 -> 1 clock transition",
        "option_d": "A D flip-flop has an invalid forbidden state when D = 1",
        "correct_option": AnswerOption.C,
        "explanation": (
            "A gated D latch passes changes on `D` straight through to `Q` throughout the `Enable = 1` high phase, "
            "while an edge-triggered D flip-flop captures `D` only at the active rising clock edge."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "question_text": "In an active-high cross-coupled NOR SR latch, why is the input combination `S = 1, R = 1` forbidden?",
        "code_snippet": None,
        "option_a": "It leaves Q and Q_bar unchanged in hold mode",
        "option_b": "It toggles Q cleanly on every propagation delay",
        "option_c": "It permanently burns out CMOS gates via a VDD-to-GND short",
        "option_d": "It forces both Q = 0 and Q_bar = 0 (violating complementarity) and causes an unpredictable race if S and R drop to 0 simultaneously",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Any `1` into a NOR gate forces its output to `0`, so `S = R = 1` drives `Q = Q_bar = 0`; releasing both "
            "to `0` simultaneously creates a metastable race between the two feedback paths."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "question_text": "On an active clock edge, how does a JK flip-flop behave when `J = 1` and `K = 1`?",
        "code_snippet": None,
        "option_a": "It toggles its state: Q(t + 1) = Q'(t)",
        "option_b": "It holds its previous state: Q(t + 1) = Q(t)",
        "option_c": "It enters an invalid forbidden state with Q = Q_bar = 0",
        "option_d": "It resets unconditionally to Q(t + 1) = 0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "A JK flip-flop eliminates the SR latch's invalid `1, 1` condition by feeding `Q` and `Q'` back so "
            "`J = 1, K = 1` complements the stored bit: `Q(t + 1) = Q'(t)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "question_text": "Which next-state characteristic equation describes an edge-triggered T (Toggle) flip-flop?",
        "code_snippet": None,
        "option_a": "Q(t + 1) = T",
        "option_b": "Q(t + 1) = T ^ Q(t)",
        "option_c": "Q(t + 1) = T + Q(t)",
        "option_d": "Q(t + 1) = T * Q'(t)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "When `T = 0`, `Q(t + 1) = Q(t)` (hold); when `T = 1`, `Q(t + 1) = Q'(t)` (toggle), which is `T ^ Q(t)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "question_text": (
            "You want to build a JK flip-flop out of an edge-triggered D flip-flop plus combinational gates. "
            "What Boolean expression must drive the `D` input in terms of `J`, `K`, and current state `Q`?"
        ),
        "code_snippet": None,
        "option_a": "D = J * Q + K' * Q'",
        "option_b": "D = J + K' * Q",
        "option_c": "D = J * K' + Q",
        "option_d": "D = J * Q' + K' * Q",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Because a D flip-flop sets `Q(t + 1) = D`, `D` must equal the JK characteristic equation `J * Q' + K' * Q` "
            "(verifying: `J=0,K=0 -> Q`; `J=0,K=1 -> 0`; `J=1,K=0 -> 1`; `J=1,K=1 -> Q'`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "eee102-latches-flipflops",
        "question_text": (
            "Two positive-edge D flip-flops are connected through combinational logic with zero clock skew. "
            "Given `t_cq = 2 ns`, `t_comb_max = 5 ns`, `t_setup = 1 ns`, and `t_hold = 0.5 ns`, what is the maximum safe clock frequency `f_max`?"
        ),
        "code_snippet": "Constraint: T_clk >= t_cq + t_comb_max + t_setup",
        "option_a": "125 MHz (T_min = 8.0 ns)",
        "option_b": "117.6 MHz (T_min = 8.5 ns)",
        "option_c": "142.9 MHz (T_min = 7.0 ns)",
        "option_d": "200 MHz (T_min = 5.0 ns)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Minimum clock period is `T_min = t_cq + t_comb_max + t_setup = 2 + 5 + 1 = 8.0 ns` (`t_hold` constrains "
            "minimum short-path contamination delay, not `T_min`), giving `f_max = 1 / 8.0e-9 s = 125 MHz`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 112 Unit 1: math112-integration-techniques (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "math112-integration-techniques",
        "question_text": "Evaluate `∫_0^1 x * e^x dx` using integration by parts.",
        "code_snippet": None,
        "option_a": "1",
        "option_b": "e - 1",
        "option_c": "e",
        "option_d": "0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Setting `u = x` and `dv = e^x dx` gives `[x*e^x - e^x]_0^1 = (e - e) - (0 - 1) = 1`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "question_text": "Evaluate `∫_1^e ln(x) dx`.",
        "code_snippet": None,
        "option_a": "e - 1",
        "option_b": "1",
        "option_c": "e",
        "option_d": "1 / e",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Integration by parts with `u = ln(x)` and `dv = dx` gives antiderivative `x*ln(x) - x`. "
            "Evaluating from `1` to `e` yields `(e*1 - e) - (1*0 - 1) = 1`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "question_text": "Evaluate `∫_2^3 2 / (x^2 - 1) dx` via partial fractions.",
        "code_snippet": "2 / ((x - 1)(x + 1)) = 1 / (x - 1) - 1 / (x + 1)",
        "option_a": "ln(2)",
        "option_b": "ln(4/3)",
        "option_c": "ln(3/2)",
        "option_d": "ln(2/3)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Integrating `1/(x - 1) - 1/(x + 1)` gives `[ln|(x - 1)/(x + 1)|]_2^3 = ln(2/4) - ln(1/3) = ln(1/2) - ln(1/3) = ln(3/2)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "question_text": "Determine whether the improper integral `∫_1^{+infinity} 1 / x^3 dx` converges, and find its value if so.",
        "code_snippet": None,
        "option_a": "Diverges to +infinity",
        "option_b": "Converges to 1",
        "option_c": "Converges to 1/3",
        "option_d": "Converges to 1/2",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`lim_{b -> +infinity} ∫_1^b x^(-3) dx = lim_{b -> +infinity} [-1 / (2x^2)]_1^b = 0 - (-1/2) = 1/2`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "question_text": "Evaluate the Type II improper integral `∫_0^4 1 / sqrt(x) dx`.",
        "code_snippet": None,
        "option_a": "2",
        "option_b": "4",
        "option_c": "Diverges because 1 / sqrt(x) -> +infinity as x -> 0+",
        "option_d": "1/4",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Replacing the singular lower bound `0` with `a -> 0+` gives `lim_{a -> 0+} [2 * sqrt(x)]_a^4 = 2(2) - 0 = 4` "
            "(for `∫_0^c x^(-p) dx`, integrals with `p < 1` converge)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math112-integration-techniques",
        "question_text": "Evaluate the trigonometric integral `∫_0^(pi/2) cos^3(x) dx`.",
        "code_snippet": "Identity: cos^3(x) = (1 - sin^2(x)) * cos(x)",
        "option_a": "1/3",
        "option_b": "pi / 4",
        "option_c": "2/3",
        "option_d": "1",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Substituting `u = sin(x)` (`du = cos(x) dx`, bounds `0` to `1`) transforms the integral into "
            "`∫_0^1 (1 - u^2) du = [u - u^3/3]_0^1 = 1 - 1/3 = 2/3`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 112 Unit 2: math112-sequences-series (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "math112-sequences-series",
        "question_text": "What is the exact sum of the convergent geometric series `sum_{n=0}^{infinity} 6 * (1/3)^n`?",
        "code_snippet": None,
        "option_a": "18",
        "option_b": "3",
        "option_c": "6",
        "option_d": "9",
        "correct_option": AnswerOption.D,
        "explanation": (
            "With first term `a = 6` (at `n = 0`) and common ratio `r = 1/3` (`|r| < 1`), "
            "`Sum = a / (1 - r) = 6 / (2/3) = 9`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math112-sequences-series",
        "question_text": "Which of the following infinite series CONVERGES?",
        "code_snippet": None,
        "option_a": "sum_{n=1}^{infinity} 1 / n^2",
        "option_b": "sum_{n=1}^{infinity} 1 / n",
        "option_c": "sum_{n=1}^{infinity} 1 / sqrt(n)",
        "option_d": "sum_{n=1}^{infinity} n / (n + 1)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "A `p`-series `sum 1 / n^p` converges iff `p > 1`, so `sum 1 / n^2` (`p = 2`) converges, whereas `p = 1` "
            "(harmonic), `p = 1/2`, and `n/(n+1) -> 1 != 0` all diverge."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math112-sequences-series",
        "question_text": "How is the alternating harmonic series `sum_{n=1}^{infinity} (-1)^(n+1) / n` classified?",
        "code_snippet": None,
        "option_a": "Absolutely convergent",
        "option_b": "Conditionally convergent",
        "option_c": "Divergent by the n-th term test",
        "option_d": "Divergent by the Ratio Test because L = 1",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Because `b_n = 1/n` is positive, decreasing, and approaches `0`, the series converges by the Alternating "
            "Series Test (`to ln 2`), while `sum |(-1)^(n+1)/n| = sum 1/n` diverges — the definition of conditional convergence."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math112-sequences-series",
        "question_text": "What is the radius of convergence `R` of the power series `sum_{n=1}^{infinity} x^n / (n * 4^n)`?",
        "code_snippet": None,
        "option_a": "R = 1/4",
        "option_b": "R = 1",
        "option_c": "R = 4",
        "option_d": "R = +infinity",
        "correct_option": AnswerOption.C,
        "explanation": (
            "By the Ratio Test, `lim_{n -> infinity} |a_{n+1} / a_n| = lim_{n -> infinity} (|x| / 4) * (n / (n + 1)) = |x| / 4 < 1`, "
            "so the series converges for `|x| < 4`, giving `R = 4`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math112-sequences-series",
        "question_text": "What is the degree-3 Maclaurin polynomial `T_3(x)` of `f(x) = sin(x)` centered at `x = 0`?",
        "code_snippet": None,
        "option_a": "x - x^3 / 6",
        "option_b": "1 - x^2 / 2",
        "option_c": "x + x^3 / 6",
        "option_d": "x - x^3 / 3",
        "correct_option": AnswerOption.A,
        "explanation": (
            "From `sin(x) = sum_{k=0}^{infinity} (-1)^k x^(2k+1) / (2k+1)!`, the terms up to degree `3` are "
            "`x - x^3 / 3! = x - x^3 / 6`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math112-sequences-series",
        "question_text": "What is the coefficient of `x^4` in the Maclaurin series expansion of `f(x) = cos(2x)`?",
        "code_snippet": "Recall: cos(u) = 1 - u^2 / 2! + u^4 / 4! - ...",
        "option_a": "1/24",
        "option_b": "-2/3",
        "option_c": "1/12",
        "option_d": "2/3",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Substituting `u = 2x` into `+u^4 / 4!` yields `(2x)^4 / 24 = 16 x^4 / 24 = (2/3) x^4`, so the coefficient of `x^4` is `2/3`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 112 Unit 3: math112-multivariable-calculus (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "math112-multivariable-calculus",
        "question_text": "For `f(x, y) = x^3 * y^2 - 4x + 5y`, what is the partial derivative `f_x(1, 2)`?",
        "code_snippet": None,
        "option_a": "12",
        "option_b": "2",
        "option_c": "8",
        "option_d": "-1",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Treating `y` as constant gives `f_x(x, y) = 3x^2 * y^2 - 4`. At `(1, 2)`, `f_x(1, 2) = 3(1)(4) - 4 = 8`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "question_text": "What is the gradient vector `grad f(2, 1)` of `f(x, y) = x^2 * y + 3y^2`?",
        "code_snippet": None,
        "option_a": "(4, 6)",
        "option_b": "(2, 10)",
        "option_c": "(8, 10)",
        "option_d": "(4, 10)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`grad f(x, y) = (2xy, x^2 + 6y)`. Evaluating at `(x, y) = (2, 1)` gives `(2*2*1, 4 + 6) = (4, 10)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "question_text": (
            "What is the directional derivative `D_u f(1, 2)` of `f(x, y) = x^2 + x*y` at `(1, 2)` in the direction of `v = (3, 4)`?"
        ),
        "code_snippet": None,
        "option_a": "16/5",
        "option_b": "16",
        "option_c": "12/5",
        "option_d": "4",
        "correct_option": AnswerOption.A,
        "explanation": (
            "First normalize `v` to unit vector `u = (3/5, 4/5)` (`|v| = 5`). With `grad f(1, 2) = (2(1) + 2, 1) = (4, 1)`, "
            "`D_u f(1, 2) = (4)(3/5) + (1)(4/5) = 16/5` (`16` forgets unit normalization)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "question_text": "Evaluate the iterated double integral `∫_0^2 ∫_0^1 (6 * x * y^2) dy dx`.",
        "code_snippet": None,
        "option_a": "8",
        "option_b": "4",
        "option_c": "12",
        "option_d": "2",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Inner integral: `∫_0^1 6x y^2 dy = [2x y^3]_0^1 = 2x`. Outer integral: `∫_0^2 2x dx = [x^2]_0^2 = 4`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "question_text": (
            "Using the second-partials test `D = f_xx * f_yy - (f_xy)^2`, classify the critical point of `f(x, y) = x^2 - y^2 - 2x + 4y`."
        ),
        "code_snippet": None,
        "option_a": "Local minimum at (1, 2)",
        "option_b": "Local maximum at (1, 2)",
        "option_c": "Second-derivative test is inconclusive (D = 0) at (1, 2)",
        "option_d": "Saddle point at (1, 2)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`f_x = 2x - 2 = 0` and `f_y = -2y + 4 = 0` give critical point `(1, 2)`. Since `f_xx = 2`, `f_yy = -2`, "
            "and `f_xy = 0`, the Hessian determinant is `D = (2)(-2) - 0 = -4 < 0`, identifying a saddle point."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math112-multivariable-calculus",
        "question_text": "Evaluate `∫_0^1 ∫_y^1 e^(x^2) dx dy` by reversing the order of integration.",
        "code_snippet": "Region: 0 <= y <= 1,   y <= x <= 1   <=>   0 <= x <= 1,   0 <= y <= x",
        "option_a": "(e - 1) / 2",
        "option_b": "e - 1",
        "option_c": "e / 2",
        "option_d": "1 / 2",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Reversing order gives `∫_0^1 (∫_0^x e^(x^2) dy) dx = ∫_0^1 x * e^(x^2) dx = [(1/2) e^(x^2)]_0^1 = (e - 1) / 2`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- PHYS 102 Unit 1: phys102-electric-field-gauss (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "phys102-electric-field-gauss",
        "question_text": (
            "Two point charges initially exert electrostatic force magnitude `F` on each other. "
            "If one charge is doubled (`q_1 -> 2*q_1`) and their separation is tripled (`r -> 3*r`), what is the new force magnitude?"
        ),
        "code_snippet": None,
        "option_a": "(2/9) F",
        "option_b": "(2/3) F",
        "option_c": "(1/9) F",
        "option_d": "(4/9) F",
        "correct_option": AnswerOption.A,
        "explanation": (
            "By Coulomb's inverse-square law `F = k |q_1 q_2| / r^2`, multiplying `q_1` by `2` and `r` by `3` scales `F` by `2 / 3^2 = 2/9`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "question_text": (
            "Using `k = 9.0e9 N*m^2/C^2`, what is the electric-field magnitude `E` at distance `r = 3.0 m` "
            "from an isolated point charge `q = +2.0 uC` (`2.0e-6 C`)?"
        ),
        "code_snippet": None,
        "option_a": "6000 N/C",
        "option_b": "2000 N/C",
        "option_c": "200 N/C",
        "option_d": "18000 N/C",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`E = k |q| / r^2 = (9.0e9 * 2.0e-6) / (3.0)^2 = 18000 / 9.0 = 2000 N/C`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "question_text": (
            "A closed Gaussian cube encloses `q_1 = +5.0 nC` and `q_2 = -2.0 nC`, while a third charge `q_3 = +8.0 nC` "
            "sits outside the cube. What is the net outward electric flux `Phi_E` through the cube?"
        ),
        "code_snippet": None,
        "option_a": "+11.0 nC / epsilon_0",
        "option_b": "+7.0 nC / epsilon_0",
        "option_c": "+3.0 nC / epsilon_0",
        "option_d": "0, because the surface is a cube rather than a sphere",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Gauss's Law (`Phi_E = q_enc / epsilon_0`) holds for ANY closed surface and depends solely on the net enclosed "
            "charge `q_enc = +5.0 - 2.0 = +3.0 nC`; external charge `q_3` contributes zero net flux."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "question_text": "Which statement holds for a solid copper conductor carrying net charge `+Q` in electrostatic equilibrium?",
        "code_snippet": None,
        "option_a": "The excess charge +Q distributes uniformly throughout the interior volume",
        "option_b": "The electric field inside the copper is constant and nonzero",
        "option_c": "The electric field just outside the surface is tangent to the surface",
        "option_d": "The electric field inside the conducting material is zero, and all net excess charge +Q resides on the outer surface",
        "correct_option": AnswerOption.D,
        "explanation": (
            "In electrostatic equilibrium, mobile electrons rearrange until `E = 0` everywhere inside the conductor metal; "
            "by Gauss's Law on any interior surface, `q_enc = 0`, placing `+Q` entirely on the surface with `E` perpendicular to it."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "question_text": (
            "Using a cylindrical Gaussian pillbox, what is the electric-field magnitude at perpendicular distance `z` "
            "from an infinite flat nonconducting sheet carrying uniform surface charge density `+sigma`?"
        ),
        "code_snippet": None,
        "option_a": "sigma / epsilon_0",
        "option_b": "sigma / (2 * epsilon_0), independent of z",
        "option_c": "sigma / (2 * pi * epsilon_0 * z)",
        "option_d": "sigma / (4 * pi * epsilon_0 * z^2)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Field lines exit BOTH faces of the Gaussian pillbox symmetrically (`2 * E * A = sigma * A / epsilon_0`), "
            "giving `E = sigma / (2 * epsilon_0)` independent of `z`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "phys102-electric-field-gauss",
        "question_text": (
            "An insulating solid sphere of radius `R` carries total charge `+Q` distributed uniformly throughout its volume. "
            "How does the electric-field magnitude `E(r)` vary inside the sphere (`0 < r < R`)?"
        ),
        "code_snippet": None,
        "option_a": "E(r) = 0 for all r < R",
        "option_b": "E(r) = k * Q / r^2",
        "option_c": "E(r) = k * Q * r / R^3 (increases linearly with r)",
        "option_d": "E(r) = k * Q / R^2 (constant throughout the interior)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "A Gaussian sphere of radius `r < R` encloses `q_enc = Q * (r^3 / R^3)`. Setting `E(r) * 4*pi*r^2 = q_enc / epsilon_0` "
            "gives `E(r) = k * Q * r / R^3`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- PHYS 102 Unit 2: phys102-potential-capacitance-dc (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "question_text": (
            "A particle of charge `q = +2.0 C` is released from rest at point A (`V_A = 120 V`) and moves solely "
            "under electrostatic forces to point B (`V_B = 40 V`). What is its kinetic energy at B?"
        ),
        "code_snippet": None,
        "option_a": "80 J",
        "option_b": "320 J",
        "option_c": "-160 J",
        "option_d": "160 J",
        "correct_option": AnswerOption.D,
        "explanation": (
            "By energy conservation, `Delta_K = -Delta_U = -q * (V_B - V_A) = -2.0 * (40 - 120) = +160 J`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "question_text": "How much electrostatic energy `U` is stored in a `4.0 uF` capacitor charged to `50 V`?",
        "code_snippet": None,
        "option_a": "5.0 mJ (5.0e-3 J)",
        "option_b": "10 mJ (1.0e-2 J)",
        "option_c": "0.10 mJ (1.0e-4 J)",
        "option_d": "200 uJ (2.0e-4 J)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Using `U = 0.5 * C * V^2` gives `0.5 * 4.0e-6 F * (50 V)^2 = 2.0e-6 * 2500 = 5.0e-3 J = 5.0 mJ`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "question_text": (
            "Two `6.0 uF` capacitors are connected in series, and that series branch is connected in parallel "
            "with a `5.0 uF` capacitor. What is the equivalent capacitance `C_eq`?"
        ),
        "code_snippet": None,
        "option_a": "17.0 uF",
        "option_b": "8.0 uF",
        "option_c": "2.73 uF",
        "option_d": "11.0 uF",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Two `6.0 uF` capacitors in series combine to `(6 * 6) / (6 + 6) = 3.0 uF`. Adding the parallel `5.0 uF` "
            "branch gives `C_eq = 3.0 + 5.0 = 8.0 uF`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "question_text": (
            "An ideal `12 V` battery drives a `2.0 Ohm` resistor in series with a parallel pair of two `4.0 Ohm` resistors. "
            "What total power is delivered by the battery?"
        ),
        "code_snippet": None,
        "option_a": "24 W",
        "option_b": "18 W",
        "option_c": "36 W",
        "option_d": "72 W",
        "correct_option": AnswerOption.C,
        "explanation": (
            "The parallel pair has `R_p = 2.0 Ohm`, so `R_eq = 2.0 + 2.0 = 4.0 Ohm`, source current `I = 12 / 4.0 = 3.0 A`, "
            "and total battery power `P = V * I = 12 * 3.0 = 36 W`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "question_text": (
            "An air-filled parallel-plate capacitor is charged by a battery and then DISCONNECTED so its charge `Q` "
            "is isolated. If the plate separation `d` is then pulled to `2*d`, how do capacitance `C` and stored energy `U` change?"
        ),
        "code_snippet": None,
        "option_a": "C halves and stored energy U doubles (work is done pulling the oppositely charged plates apart)",
        "option_b": "C halves and stored energy U halves",
        "option_c": "Both C and U remain unchanged because Q is constant",
        "option_d": "C doubles and stored energy U halves",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Doubling `d` halves `C = epsilon_0 A / d`. Because the battery is disconnected (`Q` fixed), "
            "`U = Q^2 / (2C)` doubles (external mechanical work provides the extra field energy)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "phys102-potential-capacitance-dc",
        "question_text": (
            "A `10 uF` capacitor initially charged to `V_0 = 20 V` discharges through a `50 kOhm` resistor starting at `t = 0`. "
            "What are the RC time constant `tau` and capacitor voltage `V(t)` at `t = 0.50 s`?"
        ),
        "code_snippet": None,
        "option_a": "tau = 5.0 s,   V(0.50 s) = 20 * e^(-0.1) V",
        "option_b": "tau = 0.50 s,   V(0.50 s) = 10 V",
        "option_c": "tau = 0.05 s,   V(0.50 s) = 20 * e^(-10) V",
        "option_d": "tau = 0.50 s,   V(0.50 s) = 20 / e V (approx 7.36 V)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`tau = R * C = (5.0e4 Ohm) * (1.0e-5 F) = 0.50 s`. Since `V(t) = V_0 * e^(-t / tau)`, at `t = tau = 0.50 s` "
            "the voltage decays to `20 * e^(-1) = 20 / e V` (`~7.36 V`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- PHYS 102 Unit 3: phys102-magnetism-induction (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "phys102-magnetism-induction",
        "question_text": (
            "A charge `q = +2.0 mC` (`2.0e-3 C`) moves with velocity `v = 500 i m/s` through a uniform magnetic field "
            "`B = 0.40 j T`. What magnetic force vector `F_B` acts on the charge?"
        ),
        "code_snippet": None,
        "option_a": "-0.40 k N",
        "option_b": "0 N",
        "option_c": "+0.40 k N",
        "option_d": "+0.40 i N",
        "correct_option": AnswerOption.C,
        "explanation": (
            "By `F_B = q * (v x B)` and `i x j = +k`, `F_B = (2.0e-3)(500)(0.40) k = +0.40 k N`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "question_text": "How much mechanical work does a static uniform magnetic field `B` perform on an electron moving along a curved path?",
        "code_snippet": None,
        "option_a": "Positive work proportional to |B|^2",
        "option_b": "Negative work that slows the electron to rest",
        "option_c": "Work equal to q * v * B * r",
        "option_d": "Zero work, because F_B = q(v x B) is always perpendicular to velocity v",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Instantaneous magnetic power is `P = F_B . v = q(v x B) . v = 0`, so a static magnetic field deflects "
            "a particle's direction without changing its kinetic energy."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "question_text": (
            "Using `mu_0 = 4*pi*10^(-7) T*m/A`, what is the magnetic-field magnitude `B` at radial distance `r = 0.10 m` "
            "from a long straight wire carrying steady current `I = 15 A`?"
        ),
        "code_snippet": None,
        "option_a": "30 uT (3.0e-5 T)",
        "option_b": "15 uT (1.5e-5 T)",
        "option_c": "60 uT (6.0e-5 T)",
        "option_d": "3.0 uT (3.0e-6 T)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "From Biot-Savart / Ampere's Law, `B = mu_0 * I / (2 * pi * r) = (2.0e-7 * 15) / 0.10 = 3.0e-5 T = 30 uT`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "question_text": (
            "A proton moves in a circular orbit of radius `r` and period `T` perpendicular to a uniform magnetic field `B`. "
            "If its non-relativistic speed is doubled (`v -> 2v`) in the same field `B`, what happens to `r` and `T`?"
        ),
        "code_snippet": "Cyclotron relations: r = m*v / (|q|*B),   T = 2*pi*r / v",
        "option_a": "Both r and T double",
        "option_b": "Radius r doubles while period T remains unchanged",
        "option_c": "Radius r quadruples while period T doubles",
        "option_d": "Radius r halves while period T remains unchanged",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Since `r = m*v / (|q|*B)`, doubling `v` doubles `r`, while `T = 2*pi*r / v = 2*pi*m / (|q|*B)` "
            "is independent of speed `v`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "question_text": (
            "A flat `50`-turn circular coil of cross-sectional area `0.020 m^2` sits perpendicular to a uniform magnetic "
            "field whose magnitude drops linearly from `0.60 T` to `0.10 T` in `0.25 s`. What is the magnitude of the induced EMF?"
        ),
        "code_snippet": None,
        "option_a": "0.040 V",
        "option_b": "0.50 V",
        "option_c": "4.0 V",
        "option_d": "2.0 V",
        "correct_option": AnswerOption.D,
        "explanation": (
            "By Faraday's Law, `|emf| = N * A * |Delta_B / Delta_t| = 50 * 0.020 * (0.50 / 0.25) = 1.0 * 2.0 = 2.0 V`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "phys102-magnetism-induction",
        "question_text": (
            "A conducting wire loop lies flat in the horizontal `xy`-plane (viewed from above along `+z`). "
            "An external upward (`+z`) magnetic field through the loop is INCREASING in magnitude. "
            "Viewed from above, in what direction does the induced current flow?"
        ),
        "code_snippet": None,
        "option_a": "Clockwise, creating a downward (-z) induced magnetic field that opposes the upward flux increase",
        "option_b": "Counterclockwise, reinforcing the upward (+z) magnetic field",
        "option_c": "No current is induced because the loop area is constant",
        "option_d": "Radially outward from the center of the wire",
        "correct_option": AnswerOption.A,
        "explanation": (
            "By Lenz's Law, the induced current opposes the increasing `+z` flux by generating an induced `-z` field "
            "inside the loop; by the right-hand curl rule, `-z` thumb points downward when fingers curl clockwise from above."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
