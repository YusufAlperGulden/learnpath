"""Semester 1 Doğuş University Computer Engineering curriculum seed data.

Covers the four Semester 1 technical compulsory courses in the `curYil=3146` plan:
  - COME 107 Algorithms and Programming I (Java: fundamentals, control flow, methods & arrays)
  - MATH 111 Calculus I (limits & continuity, derivatives & optimization, integrals & FTC)
  - MATH 213 Linear Algebra (linear systems & elimination, matrices & determinants, vector spaces & eigenvalues)
  - PHYS 101 Physics I (vectors & kinematics, Newton's laws & work-energy, momentum & rotation)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 107: Algorithms and Programming I (Java, 1111..1113) ---
    {
        "slug": "come107-java-fundamentals",
        "name": "COME 107: Java Syntax, Primitive Types & Operators",
        "description": (
            "Algorithmic problem solving, flowcharts, JVM compilation, primitive data types "
            "(int, double, boolean, char), type casting, integer division, and short-circuit boolean operators."
        ),
        "display_order": 1111,
        "prereqs": [],
    },
    {
        "slug": "come107-java-control-flow",
        "name": "COME 107: Selection & Iteration Control Flow in Java",
        "description": (
            "Conditional branching with if-else and switch statements, relational logic, "
            "while/do-while/for loops, nested loop trace tables, break/continue, and loop invariants."
        ),
        "display_order": 1112,
        "prereqs": ["come107-java-fundamentals"],
    },
    {
        "slug": "come107-java-methods-arrays",
        "name": "COME 107: Static Methods & 1D/2D Arrays in Java",
        "description": (
            "Modular decomposition with static methods, parameter passing by value, method overloading, "
            "1D and 2D array allocation, bounds checking, and enhanced for-each traversal."
        ),
        "display_order": 1113,
        "prereqs": ["come107-java-control-flow"],
    },
    # --- MATH 111: Calculus I (1121..1123) ---
    {
        "slug": "math111-limits-continuity",
        "name": "MATH 111: Limits, Continuity & Asymptotes",
        "description": (
            "One-sided and two-sided limits, algebraic and trigonometric limit laws, limits at infinity, "
            "vertical/horizontal asymptotes, piecewise continuity, and the Intermediate Value Theorem."
        ),
        "display_order": 1121,
        "prereqs": [],
    },
    {
        "slug": "math111-derivatives-applications",
        "name": "MATH 111: Derivatives, Chain Rule & Optimization",
        "description": (
            "Limit definition of the derivative, product/quotient/chain rules, implicit differentiation, "
            "Mean Value Theorem, L'Hospital's rule, curve sketching, and applied extrema optimization."
        ),
        "display_order": 1122,
        "prereqs": ["math111-limits-continuity"],
    },
    {
        "slug": "math111-integrals-ftc",
        "name": "MATH 111: Definite Integrals & Fundamental Theorem",
        "description": (
            "Antiderivatives, Riemann sums, properties of definite integrals, Fundamental Theorem of Calculus "
            "(Parts 1 and 2), u-substitution, average value, and area enclosed between curves."
        ),
        "display_order": 1123,
        "prereqs": ["math111-derivatives-applications"],
    },
    # --- MATH 213: Linear Algebra (1131..1133) ---
    {
        "slug": "math213-linear-systems-elimination",
        "name": "MATH 213: Linear Systems & Gaussian Elimination",
        "description": (
            "Systems of linear equations, augmented matrices, elementary row operations, row echelon and "
            "reduced row echelon forms (REF/RREF), pivot vs free variables, and rank consistency."
        ),
        "display_order": 1131,
        "prereqs": [],
    },
    {
        "slug": "math213-matrices-determinants",
        "name": "MATH 213: Matrix Algebra, Inverses & Determinants",
        "description": (
            "Matrix multiplication, transpose laws, Gauss-Jordan inversion, LU factorization, "
            "cofactor expansion, row-operation effects on determinants, and Cramer's rule."
        ),
        "display_order": 1132,
        "prereqs": ["math213-linear-systems-elimination"],
    },
    {
        "slug": "math213-vector-spaces-eigenvalues",
        "name": "MATH 213: Vector Spaces, Basis & Eigenvalues",
        "description": (
            "Subspaces, span, linear independence, basis and dimension, column space and nullspace, "
            "characteristic polynomials, eigenvalues, eigenvectors, and matrix diagonalization."
        ),
        "display_order": 1133,
        "prereqs": ["math213-matrices-determinants"],
    },
    # --- PHYS 101: Physics I (1141..1143) ---
    {
        "slug": "phys101-vectors-kinematics",
        "name": "PHYS 101: Vectors, 1D/2D Kinematics & Projectile Motion",
        "description": (
            "SI dimensional analysis, 3D vector components, dot and cross products, instantaneous velocity "
            "and acceleration, projectile trajectories, relative motion, and uniform circular kinematics."
        ),
        "display_order": 1141,
        "prereqs": [],
    },
    {
        "slug": "phys101-newton-work-energy",
        "name": "PHYS 101: Newton's Laws, Friction & Work-Energy",
        "description": (
            "Free-body diagrams, Newton's three laws, static and kinetic friction, tension and pulley "
            "constraints, work by constant and variable forces, kinetic/potential energy, and conservation."
        ),
        "display_order": 1142,
        "prereqs": ["phys101-vectors-kinematics"],
    },
    {
        "slug": "phys101-momentum-rotation",
        "name": "PHYS 101: Impulse, Momentum, Collisions & Rotation",
        "description": (
            "Impulse-momentum theorem, elastic and inelastic collisions, center of mass, rotational "
            "kinematics, moment of inertia, torque, rolling without slipping, and angular momentum."
        ),
        "display_order": 1143,
        "prereqs": ["phys101-newton-work-energy"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 107 Unit 1: come107-java-fundamentals (5 EN + 2 TR) ---
    {
        "topic_slug": "come107-java-fundamentals",
        "title": "Dev.java Official Guide: Your First Steps in Java",
        "description": (
            "Walks through compiling and running standalone Java source files, understanding the "
            "main method signature, and inspecting expressions interactively."
        ),
        "external_url": "https://dev.java/learn/first-steps/first-java-code/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "title": "Java Tutorial for Beginners: Variables & Primitive Data Types",
        "description": (
            "Video walkthrough of Java variable declarations, int/double/boolean/char ranges, "
            "and expression evaluation rules."
        ),
        "external_url": "https://www.youtube.com/watch?v=RPoquiZydYc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "title": "Princeton IntroCS 1.2: Built-in Types of Data in Java",
        "description": (
            "University textbook chapter covering integer overflow, floating-point precision, "
            "explicit vs implicit type conversions, and operator precedence."
        ),
        "external_url": "https://introcs.cs.princeton.edu/java/12types/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "title": "Dev.java Interactive Shell: Exploring Expressions with JShell",
        "description": (
            "Hands-on lab guide to testing arithmetic, remainder, and boolean expressions "
            "directly inside the JDK JShell read-eval-print tool."
        ),
        "external_url": "https://dev.java/learn/first-steps/first-java-code/jshell-tool/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "title": "MIT 6.092 Introduction to Programming in Java: Lecture Notes",
        "description": (
            "MIT OpenCourseWare Java programming notes analyzing static typing, operator semantics, "
            "and compile-time vs runtime errors."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-092-introduction-to-programming-in-java-january-iap-2010/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "title": "Java Dersleri #8: Değişkenler ve İlkel Veri Tipleri",
        "description": (
            "Java'da tam sayı, ondalıklı sayı, karakter ve mantıksal veri tiplerinin bellekteki "
            "boyutlarını ve tip dönüşümlerini örneklerle anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=V4-54ClQ4Ic",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "title": "Kodlama Vakti: Java'da final Deyimi ve Sabit Tanımlama",
        "description": (
            "Java programlarında sabit (constant) tanımlama kurallarını, final anahtar sözcüğünü "
            "ve isimlendirme standartlarını açıklayan Türkçe yazılı ders notu."
        ),
        "external_url": "https://kodlamavakti.com/java/final-deyimi-ve-sabit-tanimlama/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    # --- COME 107 Unit 2: come107-java-control-flow (5 EN + 2 TR) ---
    {
        "topic_slug": "come107-java-control-flow",
        "title": "Dev.java Official Guide: Java Language Basics & Control Flow",
        "description": (
            "Covers conditional statements (if-then-else, switch expressions) and structured loop "
            "constructs (while, do-while, for) with branching labels."
        ),
        "external_url": "https://dev.java/learn/language/constructs/basics/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "title": "Java For Beginners: While, Do-While & For Loops",
        "description": (
            "Concise video demonstration comparing pre-test while loops, post-test do-while loops, "
            "and counted for loops in Java."
        ),
        "external_url": "https://www.youtube.com/watch?v=6djggrlkHY8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "title": "Princeton IntroCS 1.3: Conditionals and Loops",
        "description": (
            "Rigorous university chapter covering nested conditionals, loop trace tables, "
            "Newton-Raphson square-root iteration, and finite sum accumulation."
        ),
        "external_url": "https://introcs.cs.princeton.edu/java/13flow/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "title": "CodingBat Java Logic-1: Boolean & Conditional Practice",
        "description": (
            "Browser-graded Java coding exercises testing compound boolean conditions, boundary "
            "cases, and branching without auxiliary libraries."
        ),
        "external_url": "https://codingbat.com/java/Logic-1",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "title": "CodingBat Java Logic-2: Multi-Branch & Loop Challenges",
        "description": (
            "Advanced algorithmic warmups requiring careful short-circuit ordering, modular arithmetic, "
            "and nested conditional reasoning in Java."
        ),
        "external_url": "https://codingbat.com/java/Logic-2",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "title": "Java Dersleri #20: If ve Else Karar Blokları",
        "description": (
            "Karşılaştırma operatörleri, iç içe if-else yapıları ve koşul dallanmalarının "
            "adım adım izlenmesini anlatan Türkçe video ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=c4xpW2brdVA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "title": "JAVA Dersleri: while ve do-while Döngüleri",
        "description": (
            "Koşul kontrollü döngülerin çalışma sırasını, sonsuz döngü hatalarını ve sayaç "
            "güncellemelerini örneklerle gösteren Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=mtuzf2wyk08",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- COME 107 Unit 3: come107-java-methods-arrays (5 EN + 2 TR) ---
    {
        "topic_slug": "come107-java-methods-arrays",
        "title": "Java Methods Explained: Parameters, Return Types & Overloading",
        "description": (
            "Clear video tutorial on declaring static methods, passing arguments, returning values, "
            "and avoiding scope pitfalls in Java."
        ),
        "external_url": "https://www.youtube.com/watch?v=v5p_SUfi710",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "title": "Princeton IntroCS 1.4: One- and Two-Dimensional Arrays",
        "description": (
            "Covers zero-indexed array allocation, aliasing vs copying, matrix row-column traversal, "
            "and ArrayIndexOutOfBoundsException prevention."
        ),
        "external_url": "https://introcs.cs.princeton.edu/java/14array/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "title": "Princeton IntroCS 2.1: Static Methods & Modular Functions",
        "description": (
            "Explains call stack frames, pass-by-value semantics for primitives vs array references, "
            "and method signature overloading."
        ),
        "external_url": "https://introcs.cs.princeton.edu/java/21function/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "title": "CodingBat Java Array-2: Loop-Driven Array Manipulation",
        "description": (
            "Interactive Java coding problems practicing single-pass array scans, index-safe "
            "neighbor checks, and in-place element transformations."
        ),
        "external_url": "https://codingbat.com/java/Array-2",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "title": "CodingBat Java Array-3: Nested-Scan & Invariant Array Problems",
        "description": (
            "Challenging Java array exercises requiring two-index tracking, subarray balance "
            "checks, and nested iteration."
        ),
        "external_url": "https://codingbat.com/java/Array-3",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "title": "Java Dersleri #40: Metotlar (Fonksiyonlar) ve Parametreler",
        "description": (
            "Java'da değer döndüren ve void metotların tanımlanmasını, parametre aktarımını "
            "ve metot aşırı yüklemeyi (overloading) anlatan Türkçe video ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=yZVKDyIzc2I",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "title": "Kodlama Vakti: Java'da Çok Boyutlu Diziler (Multidimensional Arrays)",
        "description": (
            "İki boyutlu matris dizilerinin tanımlanması, iç içe for döngüleriyle taranması "
            "ve satır/sütun indekslemesini örnekleyen Türkçe ders makalesi."
        ),
        "external_url": "https://kodlamavakti.com/java/cok-boyutlu-diziler-multidimensional-array/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- MATH 111 Unit 1: math111-limits-continuity (5 EN + 2 TR) ---
    {
        "topic_slug": "math111-limits-continuity",
        "title": "Khan Academy: Introduction to Limits in Differential Calculus",
        "description": (
            "Visual and numerical introduction to approaching a limit from both sides, "
            "distinguishing limit values from point evaluations."
        ),
        "external_url": "https://www.youtube.com/watch?v=riXcZT2ICjA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "title": "OpenStax Calculus Vol. 1 — 2.2: The Limit of a Function",
        "description": (
            "Textbook section covering one-sided limits, infinite limits, vertical asymptotes, "
            "and table/graphical limit analysis."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-1/pages/2-2-the-limit-of-a-function",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "title": "Paul's Online Math Notes: Computing Limits Algebraically",
        "description": (
            "Worked examples on resolving 0/0 indeterminate forms via factoring, conjugate "
            "rationalization, and common denominators."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/CalcI/ComputingLimits.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "title": "OpenStax Calculus Vol. 1 — 2.4: Continuity & Intermediate Value Theorem",
        "description": (
            "Classifies removable, jump, and infinite discontinuities and proves root existence "
            "on closed intervals using the Intermediate Value Theorem."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-1/pages/2-4-continuity",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "title": "Paul's Online Math Notes: Continuity & IVT Practice Problems",
        "description": (
            "Step-by-step practice set with full solutions on piecewise continuity parameters "
            "and Intermediate Value Theorem root bracketing."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Problems/CalcI/Continuity.aspx",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "title": "BUders Calculus I: Bir Noktada Limit Olma Şartı",
        "description": (
            "Sağdan ve soldan limit kavramlarını, parçalı fonksiyonlarda limit varlığını ve "
            "grafik okuma tekniklerini açıklayan Türkçe üniversite ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=dsr-1Z268fA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "title": "Khan Academy Türkçe: Limit ve Süreklilik Konu Anlatımı ve Alıştırmalar",
        "description": (
            "Limit kuralları, sonsuzda limit, asimptotlar ve ara değer teoremi üzerine etkileşimli "
            "Türkçe konu modülü ve soru setleri."
        ),
        "external_url": "https://tr.khanacademy.org/math/ap-calculus-ab/ab-limits-new",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- MATH 111 Unit 2: math111-derivatives-applications (5 EN + 2 TR) ---
    {
        "topic_slug": "math111-derivatives-applications",
        "title": "MIT OCW Calculus: Composite Functions f(g(x)) and the Chain Rule",
        "description": (
            "MIT OpenCourseWare lecture video explaining why nested derivatives multiply rates "
            "of change and how to avoid common chain-rule errors."
        ),
        "external_url": "https://www.youtube.com/watch?v=yQrKXo89nHA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "title": "OpenStax Calculus Vol. 1 — 3.6: The Chain Rule & Composite Derivatives",
        "description": (
            "Covers power-chain, exponential-chain, and trigonometric-chain derivatives alongside "
            "Leibniz dy/dx = (dy/du)(du/dx) notation."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-1/pages/3-6-the-chain-rule",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "title": "MIT 18.01SC Single Variable Calculus: Optimization, Related Rates & Newton's Method",
        "description": (
            "MIT Scholar study unit connecting critical points, first/second derivative tests, "
            "related rates, and iterative root approximation."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/pages/unit-2-applications-of-differentiation/part-b-optimization-related-rates-and-newtons-method/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "title": "OpenStax Calculus Vol. 1 — 4.7: Applied Optimization Problems",
        "description": (
            "Formulates geometric, cost, and engineering constraints into single-variable "
            "objective functions and verifies global maxima and minima."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-1/pages/4-7-applied-optimization-problems",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "title": "Paul's Online Math Notes: Optimization & Extrema Practice Set",
        "description": (
            "Worked calculus problem set practicing constrained area, volume, and distance "
            "optimization with complete derivative sign charts."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Problems/CalcI/Optimization.aspx",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "title": "BUders Calculus I: Optimizasyon (Maksimum ve Minimum) Problemleri",
        "description": (
            "Türev yardımıyla alan, hacim ve maliyet optimizasyonu problemlerinin denklem kurma "
            "ve kritik nokta adımlarını çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=q7JTh2eOYlo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "title": "Khan Academy Türkçe: Türev Tanımı ve Temel Türev Kuralları",
        "description": (
            "Türevin limit tanımı, çarpım/bölüm kuralları ve teğet doğrusu denklemleri üzerine "
            "Türkçe konu anlatımı ve etkileşimli sorular."
        ),
        "external_url": "https://tr.khanacademy.org/math/ap-calculus-ab/ab-differentiation-1-new",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    # --- MATH 111 Unit 3: math111-integrals-ftc (5 EN + 2 TR) ---
    {
        "topic_slug": "math111-integrals-ftc",
        "title": "3Blue1Brown Essence of Calculus: Integration & the Fundamental Theorem",
        "description": (
            "Geometric visualization showing how accumulating signed area under a rate curve "
            "inverts differentiation."
        ),
        "external_url": "https://www.youtube.com/watch?v=rfG8ce4nNh0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 21,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "title": "OpenStax Calculus Vol. 1 — 5.3: The Fundamental Theorem of Calculus",
        "description": (
            "Derives FTC Part 1 (differentiating integral-defined functions) and FTC Part 2 "
            "(evaluating definite integrals via antiderivatives) with Mean Value Theorem for integrals."
        ),
        "external_url": "https://openstax.org/books/calculus-volume-1/pages/5-3-the-fundamental-theorem-of-calculus",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "title": "Paul's Online Math Notes: Substitution Rule for Definite Integrals",
        "description": (
            "Demonstrates u-substitution with proper lower and upper limit transformation so "
            "back-substitution errors are eliminated."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Classes/CalcI/SubstitutionRuleDefinite.aspx",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "title": "Paul's Online Math Notes: Area Between Curves Practice Problems",
        "description": (
            "Problem set on finding intersection bounds, splitting regions where top and bottom "
            "curves cross, and integrating with respect to x or y."
        ),
        "external_url": "https://tutorial.math.lamar.edu/Problems/CalcI/AreaBetweenCurves.aspx",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "title": "PhET Interactive Simulation: Calculus Grapher (Derivatives & Integrals)",
        "description": (
            "Interactive browser lab plotting f(x), its derivative f'(x), and its net signed "
            "integral curve simultaneously as you reshape functions."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/calculus-grapher",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "title": "BUders Calculus I: Belirli İntegralin Türevi (Leibniz & Temel Teorem)",
        "description": (
            "Değişken sınırlı belirli integrallerin türevini alma kuralını (Kalkülüsün Temel "
            "Teoremi 1. Kısım) zincir kuralıyla birleştirerek anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=e_-ww29CRuc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "title": "Khan Academy Türkçe: İntegral ve Alan Hesaplama Alıştırmaları",
        "description": (
            "Riemann toplamları, belirli integral özellikleri, değişken değiştirme ve kalkülüsün "
            "temel teoremi üzerine Türkçe konu anlatımı ve uygulama soruları."
        ),
        "external_url": "https://tr.khanacademy.org/math/ap-calculus-ab/ab-integration-new",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    # --- MATH 213 Unit 1: math213-linear-systems-elimination (5 EN + 2 TR) ---
    {
        "topic_slug": "math213-linear-systems-elimination",
        "title": "MIT 18.06 Linear Algebra (Gilbert Strang): Elimination with Matrices",
        "description": (
            "Classic MIT lecture showing how forward elimination reduces Ax = b to upper-triangular "
            "form, identifies pivots, and handles row exchanges."
        ),
        "external_url": "https://www.youtube.com/watch?v=QVKj3LADCnA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 48,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "title": "Georgia Tech Interactive Linear Algebra: Row Reduction (REF & RREF)",
        "description": (
            "Interactive textbook chapter with step-by-step sliders illustrating Gaussian "
            "elimination, Gauss-Jordan RREF, and inconsistency criteria."
        ),
        "external_url": "https://textbooks.math.gatech.edu/ila/row-reduction.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "title": "Georgia Tech Interactive Linear Algebra: Parametric Solution Sets",
        "description": (
            "Explains pivot vs free variables and expresses infinite solution sets of Ax = b "
            "in parametric vector form."
        ),
        "external_url": "https://textbooks.math.gatech.edu/ila/parametric-form.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "title": "MIT 18.06SC Linear Algebra: Solving Ax = b with Row Reduced Form R",
        "description": (
            "MIT Scholar session combining lecture notes, worked recitation problems, and practice "
            "exercises on complete solutions x = x_p + x_n."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/ax-b-and-the-four-subspaces/solving-ax-b-row-reduced-form-r/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "title": "MIT 18.06SC Linear Algebra: Solving Ax = 0 — Pivot Variables & Special Solutions",
        "description": (
            "Guided notes and exercises constructing nullspace basis vectors directly from free "
            "columns of the reduced echelon matrix."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/ax-b-and-the-four-subspaces/solving-ax-0-pivot-variables-special-solutions/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "title": "BUders Lineer Cebir: Gauss Yok Etme Metodu (Gaussian Elimination)",
        "description": (
            "Genişletilmiş katsayılar matrisinde elementer satır işlemleriyle eşelon forma geçişi "
            "ve geri yerine koyma çözümünü anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=APaxPQTy8HY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "title": "BUders Lineer Cebir: Lineer Denklem Sistemleri ve Matris Gösterimi",
        "description": (
            "Denklem sistemlerinin Ax = b matris biçimine dönüştürülmesini ve çözüm varlığı "
            "(tek çözüm, sonsuz çözüm, çözümsüzlük) koşullarını açıklayan Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=DJ7DoGoU9E0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    # --- MATH 213 Unit 2: math213-matrices-determinants (5 EN + 2 TR) ---
    {
        "topic_slug": "math213-matrices-determinants",
        "title": "3Blue1Brown Essence of Linear Algebra: The Determinant",
        "description": (
            "Geometric explanation of determinants as signed area/volume scaling factors and "
            "why det(A) = 0 collapses space onto a lower dimension."
        ),
        "external_url": "https://www.youtube.com/watch?v=Ip3X9LOh2dk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "title": "Georgia Tech Interactive Linear Algebra: Matrix Inverses",
        "description": (
            "Covers the [A | I] -> [I | A^(-1)] Gauss-Jordan inversion algorithm, the 2x2 inverse "
            "formula, and solving systems via invertible matrices."
        ),
        "external_url": "https://textbooks.math.gatech.edu/ila/matrix-inverses.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "title": "Georgia Tech Interactive Linear Algebra: Cofactor Expansions",
        "description": (
            "Demonstrates cofactor expansion along sparse rows or columns and relates adjugates "
            "to determinant computation."
        ),
        "external_url": "https://textbooks.math.gatech.edu/ila/determinants-cofactors.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "title": "MIT 18.06SC Linear Algebra: Properties of Determinants",
        "description": (
            "MIT Scholar unit detailing how row swaps, scalar multiples, transposes, and matrix "
            "products govern det(A) with worked recitation exercises."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/properties-of-determinants/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "title": "MIT 18.06SC Linear Algebra: Cramer's Rule, Inverse Matrix & Volume",
        "description": (
            "Advanced exercises connecting cofactor inverses, Cramer's rule ratios det(B_i)/det(A), "
            "and parallelepiped volume."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/cramers-rule-inverse-matrix-and-volume/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "title": "BUders Lineer Cebir: Elementer Satır İşlemleriyle Ters Matris Bulma",
        "description": (
            "Birim matris eklenmiş [A | I] yapısıyla ters matris hesaplamayı ve tersinirlik "
            "şartlarını adım adım çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=LJ3WzHna3SM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "title": "Khan Academy Türkçe: Matris Dönüşümleri, Çarpım ve Ters Matrisler",
        "description": (
            "Matris çarpımı, determinant ve ters matris kavramlarını etkileşimli örneklerle "
            "pekiştiren Türkçe lineer cebir ünitesi."
        ),
        "external_url": "https://tr.khanacademy.org/math/linear-algebra/matrix-transformations",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    # --- MATH 213 Unit 3: math213-vector-spaces-eigenvalues (5 EN + 2 TR) ---
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "title": "3Blue1Brown Essence of Linear Algebra: Eigenvectors and Eigenvalues",
        "description": (
            "Builds visual intuition for invariant directions Av = lambda*v, characteristic "
            "polynomials det(A - lambda*I) = 0, and eigenbases."
        ),
        "external_url": "https://www.youtube.com/watch?v=PFDu9oVAE-g",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "title": "Georgia Tech Interactive Linear Algebra: Basis and Dimension",
        "description": (
            "Defines spanning sets, linear independence, and subspace dimension, showing how to "
            "extract bases for Col(A) and Nul(A)."
        ),
        "external_url": "https://textbooks.math.gatech.edu/ila/dimension.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "title": "Georgia Tech Interactive Linear Algebra: Diagonalization (A = P D P^-1)",
        "description": (
            "Explains algebraic vs geometric multiplicity, tests when an n x n matrix is "
            "diagonalizable, and computes matrix powers A^k efficiently."
        ),
        "external_url": "https://textbooks.math.gatech.edu/ila/diagonalization.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "title": "MIT 18.06SC Linear Algebra: Independence, Basis and Dimension",
        "description": (
            "MIT Scholar lecture and problem set testing rank-nullity, basis extraction, "
            "and subspace dimension calculations."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/ax-b-and-the-four-subspaces/independence-basis-and-dimension/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "title": "MIT 18.06SC Linear Algebra: Eigenvalues and Eigenvectors Practice",
        "description": (
            "Worked MIT problem session relating trace and determinant to eigenvalue sums "
            "and products and solving eigenspace systems."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-06sc-linear-algebra-fall-2011/pages/least-squares-determinants-and-eigenvalues/eigenvalues-and-eigenvectors/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "title": "BUders Lineer Cebir: Özdeğerler ve Özvektörler (Eigenvalues & Eigenvectors)",
        "description": (
            "Karakteristik denklem det(A - lambda*I) = 0 çözümüyle özdeğer ve özvektör bulma "
            "adımlarını örnekleyen Türkçe üniversite ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=M7_Uj42CDq4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "title": "Khan Academy Türkçe: Vektörler ve Vektör Uzayları",
        "description": (
            "Alt uzaylar, doğrusal bağımsızlık, germe (span), taban (basis) ve boyut kavramlarını "
            "içeren Türkçe lineer cebir modülü."
        ),
        "external_url": "https://tr.khanacademy.org/math/linear-algebra/vectors-and-spaces",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    # --- PHYS 101 Unit 1: phys101-vectors-kinematics (5 EN + 2 TR) ---
    {
        "topic_slug": "phys101-vectors-kinematics",
        "title": "OpenStax University Physics Vol. 1 — 2.2: Vector Components & Coordinate Systems",
        "description": (
            "Introduces unit vectors i, j, k, Cartesian component decomposition, vector magnitude, "
            "and directional angles in 2D and 3D."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-1/pages/2-2-coordinate-systems-and-components-of-a-vector",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "title": "Kinematics & 2D Projectile Motion Explained",
        "description": (
            "Video walkthrough decomposing launch velocity into independent horizontal constant-velocity "
            "and vertical constant-acceleration equations."
        ),
        "external_url": "https://www.youtube.com/watch?v=aY8z2qO44WA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 11,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "title": "OpenStax University Physics Vol. 1 — 4.3: Projectile Motion",
        "description": (
            "Derives time-of-flight, maximum apex height, horizontal range formulas, and trajectory "
            "parabolas with worked engineering examples."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-1/pages/4-3-projectile-motion",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "title": "MIT 8.01SC Classical Mechanics: Week 1 Kinematics Problem Set",
        "description": (
            "MIT OpenCourseWare problem set testing calculus-based 1D/2D position, velocity, "
            "and projectile intercept calculations."
        ),
        "external_url": "https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-1-kinematics/problem-set-1/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "title": "PhET Interactive Simulation: Projectile Motion Lab",
        "description": (
            "Interactive physics laboratory for testing launch angle, initial speed, elevation, "
            "and velocity/acceleration vectors in real time."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/projectile-motion",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "title": "Prof. Dr. Necati Çelik — Temel Fizik 1 (Ders 4): Vektörler",
        "description": (
            "Birim vektörler, skaler (nokta) çarpım ve vektörel çarpım işlemlerini üniversite "
            "Fizik 1 düzeyinde anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=6VAuyZd_j6c",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 38,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "title": "PhET Türkçe Simülasyon: Mermi ve Eğik Atış Hareketi",
        "description": (
            "Atış açısı, ilk hız ve yerçekimi ivmesinin menzil ve maksimum yüksekliğe etkisini "
            "deneyerek inceleyebileceğiniz Türkçe etkileşimli laboratuvar."
        ),
        "external_url": "https://phet.colorado.edu/tr/simulations/projectile-motion",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- PHYS 101 Unit 2: phys101-newton-work-energy (5 EN + 2 TR) ---
    {
        "topic_slug": "phys101-newton-work-energy",
        "title": "OpenStax University Physics Vol. 1 — 5.3: Newton's Second Law & Free-Body Diagrams",
        "description": (
            "Systematically constructs free-body diagrams on inclined planes, tension ropes, "
            "and coupled blocks using sum(F) = m*a."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-1/pages/5-3-newtons-second-law",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "title": "MIT 8.01SC Classical Mechanics: Lesson 4 — Newton's Laws of Motion",
        "description": (
            "MIT video and concept guide covering inertial frames, contact normal forces, "
            "and action-reaction pairs."
        ),
        "external_url": "https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-2-newtons-laws/4-1-newtons-first-and-second-laws/",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "title": "OpenStax University Physics Vol. 1 — 7.3 & 8.3: Work-Energy & Conservation of Energy",
        "description": (
            "Connects line-integral work W = integral F.dr to kinetic energy changes, Hooke's law "
            "spring potential energy, and non-conservative friction losses."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-1/pages/8-3-conservation-of-energy",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "title": "MIT 8.01SC Classical Mechanics: Week 7 Kinetic Energy & Work Problem Set",
        "description": (
            "Challenging university problems on pulley constraints, variable spring forces, "
            "and sliding blocks with kinetic friction."
        ),
        "external_url": "https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-7-kinetic-energy-and-work/problem-set-7/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "title": "PhET Interactive Simulation: Energy Skate Park",
        "description": (
            "Visualizes real-time bar graphs of kinetic, gravitational potential, and thermal "
            "friction energy on customizable tracks."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/energy-skate-park",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "title": "Prof. Dr. Necati Çelik — Temel Fizik 1 (Ders 10): İş ve Enerji Teoremi",
        "description": (
            "Sabit ve değişken kuvvetlerin yaptığı işi, kinetik enerji teoremini ve mekanik "
            "enerjinin korunumunu çözen Türkçe üniversite ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=_lCFR9oGM1Y",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 42,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "title": "Khan Academy Türkçe: İş, Güç ve Enerjinin Korunumu",
        "description": (
            "Yay potansiyel enerjisi, iş-enerji teoremi ve sürtünmeli yüzeylerde enerji kaybı "
            "üzerine Türkçe konu anlatımı ve alıştırmalar."
        ),
        "external_url": "https://tr.khanacademy.org/science/physics/work-and-energy",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    # --- PHYS 101 Unit 3: phys101-momentum-rotation (5 EN + 2 TR) ---
    {
        "topic_slug": "phys101-momentum-rotation",
        "title": "OpenStax University Physics Vol. 1 — 9.2: Impulse and Collisions",
        "description": (
            "Derives impulse J = delta_p, conservation of linear momentum, and velocity equations "
            "for elastic vs perfectly inelastic collisions."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "title": "MIT 8.01SC Classical Mechanics: Lesson 30 — Torque & Rotational Dynamics",
        "description": (
            "MIT video lesson deriving tau = r x F = I * alpha for rigid bodies rotating "
            "about a fixed axis."
        ),
        "external_url": "https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-10-rotational-motion/30-1-introduction-to-torque-and-rotational-dynamics/",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "title": "OpenStax University Physics Vol. 1 — 11.2: Angular Momentum & Its Conservation",
        "description": (
            "Covers angular momentum L = I * omega and r x p, explaining figure-skater spin-up, "
            "rolling motion, and isolated rotational collisions."
        ),
        "external_url": "https://openstax.org/books/university-physics-volume-1/pages/11-2-angular-momentum",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "title": "MIT 8.01SC Classical Mechanics: Week 10 Rotational Motion Problem Set",
        "description": (
            "University problem set featuring massive pulleys, moments of inertia, and combined "
            "translational-rotational energy."
        ),
        "external_url": "https://ocw.mit.edu/courses/8-01sc-classical-mechanics-fall-2016/pages/week-10-rotational-motion/problem-set-10/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "title": "PhET Interactive Simulation: Collision Lab (1D & 2D Momentum)",
        "description": (
            "Experiment with elasticity sliders from 0% to 100%, center-of-mass velocity "
            "markers, and momentum vectors in 1D and 2D collisions."
        ),
        "external_url": "https://phet.colorado.edu/en/simulations/collision-lab",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "title": "Prof. Dr. Necati Çelik — Temel Fizik 1 (Ders 13): Momentum ve Çarpışmalar",
        "description": (
            "İtme-momentum teoremini, esnek ve esnek olmayan çarpışmaları ve kütle merkezi "
            "hareketini anlatan Türkçe üniversite ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=Zq3tUlL7lYI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "title": "PhET Türkçe Simülasyon: Çarpışma Laboratuvarı",
        "description": (
            "Esnek ve esnek olmayan çarpışmalarda çizgisel momentum ve kinetik enerji değişimini "
            "gözlemleyebileceğiniz Türkçe etkileşimli simülasyon."
        ),
        "external_url": "https://phet.colorado.edu/tr/simulations/collision-lab",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 107 Unit 1: come107-java-fundamentals (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "come107-java-fundamentals",
        "question_text": "What does the following Java fragment print to standard output?",
        "code_snippet": (
            "int a = 17;\n"
            "int b = 5;\n"
            "System.out.println((a / b) + \" \" + (a % b));"
        ),
        "option_a": "3 2",
        "option_b": "3.4 2",
        "option_c": "3 3",
        "option_d": "4 2",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In Java, `/` between two `int` operands performs truncating integer division (`17 / 5 == 3`), "
            "while `%` computes the integer remainder (`17 % 5 == 2`), printing `3 2`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "question_text": (
            "Which declaration compiles without error when storing a 32-bit floating-point literal in Java?"
        ),
        "code_snippet": None,
        "option_a": "float ratio = 3.25;",
        "option_b": "float ratio = 3.25f;",
        "option_c": "boolean ratio = 1;",
        "option_d": "char ratio = \"A\";",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Decimal literals like `3.25` default to `double` (64-bit) in Java and require an `f` suffix "
            "or explicit cast to fit into `float`. Java also rejects `int`-to-`boolean` and double-quoted `char`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "question_text": "What is printed after executing this Java expression with string concatenation?",
        "code_snippet": (
            "int x = 4;\n"
            "int y = 6;\n"
            "System.out.println(\"Sum=\" + x + y + \", Prod=\" + (x * y));"
        ),
        "option_a": "Sum=10, Prod=24",
        "option_b": "Sum=10, Prod=46",
        "option_c": "Sum=46, Prod=24",
        "option_d": "Compilation error due to mixing String and int",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Java evaluates `+` left-to-right: `\"Sum=\" + 4` produces `\"Sum=4\"`, and `\"Sum=4\" + 6` "
            "concatenates to `\"Sum=46\"`, whereas parentheses force `x * y` (`24`) to evaluate numerically first."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "question_text": "What value is stored in `result` after the cast and division execute?",
        "code_snippet": (
            "int num = 7;\n"
            "int den = 2;\n"
            "double result = (double) (num / den) + (double) num / den;"
        ),
        "option_a": "7.0",
        "option_b": "6.0",
        "option_c": "3.5",
        "option_d": "6.5",
        "correct_option": AnswerOption.D,
        "explanation": (
            "In `(double) (num / den)`, integer division happens inside the parentheses first (`7 / 2 == 3`, "
            "then cast to `3.0`). In `(double) num / den`, unary cast has higher precedence than `/`, yielding "
            "`7.0 / 2 == 3.5`, so `3.0 + 3.5 == 6.5`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "question_text": "What are the final values of `flag` and `k` after short-circuit evaluation?",
        "code_snippet": (
            "int k = 3;\n"
            "boolean flag = (k > 5) && (++k > 3);\n"
            "boolean flag2 = (k == 3) || (++k == 10);\n"
            "System.out.println(flag + \" \" + flag2 + \" \" + k);"
        ),
        "option_a": "false true 5",
        "option_b": "false true 3",
        "option_c": "false true 4",
        "option_d": "true true 4",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Because `k > 5` is `false`, short-circuit `&&` skips `(++k > 3)`, leaving `k == 3`. Next, `k == 3` "
            "is `true`, so short-circuit `||` also skips `(++k == 10)`, printing `false true 3`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come107-java-fundamentals",
        "question_text": "What does Java print when a 32-bit signed `int` overflows `Integer.MAX_VALUE` by 1?",
        "code_snippet": (
            "int max = Integer.MAX_VALUE; // 2147483647\n"
            "int next = max + 1;\n"
            "System.out.println(next < 0);"
        ),
        "option_a": "Throws ArithmeticException at runtime",
        "option_b": "false",
        "option_c": "true",
        "option_d": "Fails to compile without Math.addExact",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Java `int` uses 32-bit two's-complement arithmetic without automatic overflow exceptions on `+`: "
            "`Integer.MAX_VALUE + 1` wraps around to `Integer.MIN_VALUE` (`-2147483648`), so `next < 0` is `true`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 107 Unit 2: come107-java-control-flow (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "come107-java-control-flow",
        "question_text": "How many times does the body of a `do { ... } while (n < 0);` loop run when `n` starts at `5`?",
        "code_snippet": (
            "int n = 5;\n"
            "int runs = 0;\n"
            "do {\n"
            "    runs++;\n"
            "} while (n < 0);"
        ),
        "option_a": "0",
        "option_b": "5",
        "option_c": "Infinitely many times",
        "option_d": "1",
        "correct_option": AnswerOption.D,
        "explanation": (
            "A `do-while` loop in Java is a post-test loop: its body always executes once before checking "
            "`n < 0`, which then evaluates to `false` and terminates with `runs == 1`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "question_text": "What value is printed by this counted `for` loop?",
        "code_snippet": (
            "int sum = 0;\n"
            "for (int i = 1; i <= 7; i += 2) {\n"
            "    sum += i;\n"
            "}\n"
            "System.out.println(sum);"
        ),
        "option_a": "16",
        "option_b": "9",
        "option_c": "28",
        "option_d": "15",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The loop visits odd values `i = 1, 3, 5, 7`, accumulating `1 + 3 + 5 + 7 = 16` before `i` becomes `9`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "question_text": "What is `score` after executing this classic `switch` statement without a `break` in `case 2`?",
        "code_snippet": (
            "int code = 2;\n"
            "int score = 0;\n"
            "switch (code) {\n"
            "    case 1:\n"
            "        score += 10;\n"
            "        break;\n"
            "    case 2:\n"
            "        score += 20;\n"
            "    case 3:\n"
            "        score += 5;\n"
            "        break;\n"
            "    default:\n"
            "        score += 1;\n"
            "}"
        ),
        "option_a": "20",
        "option_b": "25",
        "option_c": "26",
        "option_d": "35",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Execution jumps to `case 2` (`score += 20`), then falls through into `case 3` (`score += 5`) "
            "because `case 2` has no `break`, and exits at `case 3`'s `break` with `score == 25`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "question_text": "What does this loop with `continue` and `break` output?",
        "code_snippet": (
            "int total = 0;\n"
            "for (int i = 1; i <= 6; i++) {\n"
            "    if (i % 2 == 0) continue;\n"
            "    if (i == 5) break;\n"
            "    total += i;\n"
            "}\n"
            "System.out.println(total);"
        ),
        "option_a": "9",
        "option_b": "1",
        "option_c": "4",
        "option_d": "6",
        "correct_option": AnswerOption.C,
        "explanation": (
            "For `i = 1`, `total` becomes `1`; `i = 2` is skipped by `continue`; `i = 3` adds `3` (`total == 4`); "
            "`i = 4` is skipped; `i = 5` hits `break`, exiting the loop immediately with `4`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "question_text": "How many stars (`*`) are printed by the nested Java loops below?",
        "code_snippet": (
            "int count = 0;\n"
            "for (int r = 1; r <= 4; r++) {\n"
            "    for (int c = r; c <= 4; c++) {\n"
            "        count++;\n"
            "    }\n"
            "}\n"
            "System.out.println(count);"
        ),
        "option_a": "10",
        "option_b": "16",
        "option_c": "6",
        "option_d": "12",
        "correct_option": AnswerOption.A,
        "explanation": (
            "For `r = 1, 2, 3, 4`, the inner loop runs `4, 3, 2, 1` times respectively, summing to `4 + 3 + 2 + 1 = 10`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come107-java-control-flow",
        "question_text": "What integer does this base-10 digit reversal `while` loop print?",
        "code_snippet": (
            "int n = 4070;\n"
            "int rev = 0;\n"
            "while (n > 0) {\n"
            "    rev = rev * 10 + (n % 10);\n"
            "    n /= 10;\n"
            "}\n"
            "System.out.println(rev);"
        ),
        "option_a": "0704",
        "option_b": "47",
        "option_c": "740",
        "option_d": "704",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Across the four iterations: `(n=4070 -> rev=0)`, `(n=407 -> rev=7)`, `(n=40 -> rev=70)`, "
            "and `(n=4 -> rev=704)`, printing `704` because leading zeros are not part of an integer value."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 107 Unit 3: come107-java-methods-arrays (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "come107-java-methods-arrays",
        "question_text": "What are the initial element value and valid last index of `int[] data = new int[5];` in Java?",
        "code_snippet": None,
        "option_a": "Undefined garbage value, last index 5",
        "option_b": "0, last index 5",
        "option_c": "0, last index 4",
        "option_d": "null, last index 4",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Java zero-initializes newly allocated numeric arrays (`0` for `int[]`) and indexes `5` elements "
            "from `0` through `data.length - 1` (`4`). Accessing `data[5]` throws `ArrayIndexOutOfBoundsException`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "question_text": "Which method header is a valid overload of `public static int compute(int x, double y)` in the same class?",
        "code_snippet": None,
        "option_a": "public static double compute(int a, double b)",
        "option_b": "private static int compute(int x, double y)",
        "option_c": "public int compute(int x, double y)",
        "option_d": "public static int compute(double x, int y)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Method overloading in Java requires a distinct parameter list (number, types, or order of parameters). "
            "Changing only the return type, visibility, or `static` modifier causes a duplicate-method compile error."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "question_text": "What does `main` print when passing a primitive `int` and an `int[]` array to `mutate`?",
        "code_snippet": (
            "static void mutate(int x, int[] arr) {\n"
            "    x = 99;\n"
            "    arr[0] = 99;\n"
            "}\n"
            "public static void main(String[] args) {\n"
            "    int val = 10;\n"
            "    int[] nums = {10, 20};\n"
            "    mutate(val, nums);\n"
            "    System.out.println(val + \" \" + nums[0]);\n"
            "}"
        ),
        "option_a": "10 99",
        "option_b": "99 99",
        "option_c": "10 10",
        "option_d": "99 10",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Java passes all arguments by value: `x` receives a copy of `10` (so `val` stays `10`), whereas `arr` "
            "receives a copy of the reference pointing to the same heap array, so `arr[0] = 99` mutates `nums[0]`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "question_text": "What does `grid.length` and `grid[1].length` evaluate to for this ragged 2D Java array?",
        "code_snippet": (
            "int[][] grid = {\n"
            "    {1, 2},\n"
            "    {3, 4, 5, 6},\n"
            "    {7}\n"
            "};"
        ),
        "option_a": "3 and 2",
        "option_b": "3 and 4",
        "option_c": "4 and 3",
        "option_d": "7 and 4",
        "correct_option": AnswerOption.B,
        "explanation": (
            "In Java, a 2D array is an array of row references: `grid.length` is the number of rows (`3`), "
            "and `grid[1].length` is the length of the second row `{3, 4, 5, 6}` (`4`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "question_text": "Why does the enhanced `for-each` loop below leave the array unchanged?",
        "code_snippet": (
            "int[] prices = {10, 20, 30};\n"
            "for (int p : prices) {\n"
            "    p = p * 2;\n"
            "}\n"
            "System.out.println(prices[1]);"
        ),
        "option_a": "It prints 40 because `p` aliases each array slot",
        "option_b": "It throws ConcurrentModificationException at runtime",
        "option_c": "Enhanced for-each loops only work on `ArrayList`, not primitive arrays",
        "option_d": "It prints 20 because `p` is a local copy of each element, not a reference to the array slot",
        "correct_option": AnswerOption.D,
        "explanation": (
            "In `for (int p : prices)`, each iteration copies the current `int` element into local variable `p`. "
            "Reassigning `p` never writes back to `prices[i]`, so `prices[1]` remains `20`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come107-java-methods-arrays",
        "question_text": "What value is printed after computing the secondary (anti-diagonal) sum of `mat`?",
        "code_snippet": (
            "int[][] mat = {\n"
            "    {2, 1, 5},\n"
            "    {4, 3, 6},\n"
            "    {7, 8, 9}\n"
            "};\n"
            "int diag = 0;\n"
            "for (int i = 0; i < mat.length; i++) {\n"
            "    diag += mat[i][mat.length - 1 - i];\n"
            "}\n"
            "System.out.println(diag);"
        ),
        "option_a": "15",
        "option_b": "14",
        "option_c": "12",
        "option_d": "20",
        "correct_option": AnswerOption.A,
        "explanation": (
            "For `i = 0, 1, 2`, `mat[i][2 - i]` accesses `mat[0][2] = 5`, `mat[1][1] = 3`, and `mat[2][0] = 7`, "
            "whose sum is `5 + 3 + 7 = 15` (whereas the main diagonal sum would be `2 + 3 + 9 = 14`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 111 Unit 1: math111-limits-continuity (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "math111-limits-continuity",
        "question_text": "Evaluate the limit `lim_{x -> 3} (x^2 - 9) / (x - 3)`.",
        "code_snippet": None,
        "option_a": "6",
        "option_b": "0",
        "option_c": "3",
        "option_d": "Does not exist",
        "correct_option": AnswerOption.A,
        "explanation": (
            "For `x != 3`, `(x^2 - 9) / (x - 3) = (x - 3)(x + 3) / (x - 3) = x + 3`. "
            "Taking `x -> 3` gives `3 + 3 = 6` (a removable `0/0` indeterminate form, not an undefined limit)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "question_text": "What is the horizontal asymptote of `f(x) = (6x^3 - 4x + 1) / (2x^3 + 5x^2 - 3)` as `x -> +infinity`?",
        "code_snippet": None,
        "option_a": "y = 0",
        "option_b": "y = 3",
        "option_c": "y = -1/3",
        "option_d": "No horizontal asymptote",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Dividing numerator and denominator by the highest power `x^3` gives `(6 - 4/x^2 + 1/x^3) / (2 + 5/x - 3/x^3)`, "
            "which approaches `6 / 2 = 3`, so `y = 3` is the horizontal asymptote."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "question_text": "For what real constant `k` is the piecewise function below continuous at `x = 2`?",
        "code_snippet": (
            "f(x) = k*x + 1,   for x < 2\n"
            "f(x) = x^2 + 3,   for x >= 2"
        ),
        "option_a": "2",
        "option_b": "4",
        "option_c": "3",
        "option_d": "7/2",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Continuity at `x = 2` requires the left-hand limit `lim_{x -> 2-} (kx + 1) = 2k + 1` to equal "
            "`f(2) = 2^2 + 3 = 7`. Solving `2k + 1 = 7` yields `k = 3`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "question_text": "Evaluate the trigonometric limit `lim_{x -> 0} sin(5x) / (2x)`.",
        "code_snippet": None,
        "option_a": "0",
        "option_b": "1",
        "option_c": "2/5",
        "option_d": "5/2",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Rewriting `sin(5x) / (2x) = (5/2) * (sin(5x) / (5x))` and applying the fundamental limit "
            "`lim_{u -> 0} sin(u) / u = 1` with `u = 5x` gives `(5/2) * 1 = 5/2`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "question_text": "Evaluate `lim_{x -> 0} (sqrt(1 + 4x) - 1) / x`.",
        "code_snippet": None,
        "option_a": "4",
        "option_b": "2",
        "option_c": "1/2",
        "option_d": "0",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Multiplying numerator and denominator by the conjugate `sqrt(1 + 4x) + 1` simplifies the expression "
            "to `4x / (x * (sqrt(1 + 4x) + 1)) = 4 / (sqrt(1 + 4x) + 1)`. Setting `x = 0` yields `4 / (1 + 1) = 2`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math111-limits-continuity",
        "question_text": "Which statement correctly applies the Intermediate Value Theorem to `f(x) = x^3 - x - 1` on `[1, 2]`?",
        "code_snippet": None,
        "option_a": "f has no real root on [1, 2] because f'(1) > 0",
        "option_b": "f(1) = 1 and f(2) = 5, so IVT is inconclusive on [1, 2]",
        "option_c": "Because f is a polynomial with f(1) = -1 < 0 and f(2) = 5 > 0, there is at least one root c in (1, 2)",
        "option_d": "IVT guarantees exactly three roots in (1, 2) because degree(f) = 3",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Polynomials are continuous everywhere, and `f(1) = 1 - 1 - 1 = -1 < 0` while `f(2) = 8 - 2 - 1 = 5 > 0`. "
            "Since `0` lies strictly between `-1` and `5`, IVT guarantees at least one `c` in `(1, 2)` with `f(c) = 0`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 111 Unit 2: math111-derivatives-applications (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "math111-derivatives-applications",
        "question_text": "If `f(x) = 3x^4 - 5x^2 + 7x - 2`, what is `f'(1)`?",
        "code_snippet": None,
        "option_a": "3",
        "option_b": "11",
        "option_c": "7",
        "option_d": "9",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Differentiating term-by-term gives `f'(x) = 12x^3 - 10x + 7`. Evaluating at `x = 1` gives `12 - 10 + 7 = 9`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "question_text": "Using the Chain Rule, what is `g'(1)` for `g(x) = (2x^2 + 1)^3`?",
        "code_snippet": None,
        "option_a": "108",
        "option_b": "27",
        "option_c": "36",
        "option_d": "54",
        "correct_option": AnswerOption.A,
        "explanation": (
            "By the Chain Rule, `g'(x) = 3(2x^2 + 1)^2 * (4x) = 12x(2x^2 + 1)^2`. Forgetting the inner derivative `4x` "
            "gives `27`, whereas including it at `x = 1` yields `12(1)(3)^2 = 108`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "question_text": "What is the derivative `h'(0)` of `h(x) = e^x / (x + 1)`?",
        "code_snippet": None,
        "option_a": "1",
        "option_b": "0",
        "option_c": "-1",
        "option_d": "2",
        "correct_option": AnswerOption.B,
        "explanation": (
            "By the Quotient Rule, `h'(x) = (e^x(x + 1) - e^x(1)) / (x + 1)^2 = (x * e^x) / (x + 1)^2`. "
            "Evaluating at `x = 0` gives `0 / 1^2 = 0`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "question_text": "For the curve `x^2 + x*y + y^2 = 7`, what is the slope `dy/dx` at the point `(2, 1)`?",
        "code_snippet": None,
        "option_a": "-2",
        "option_b": "-4/5",
        "option_c": "-5/4",
        "option_d": "-1",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Implicit differentiation yields `2x + y + x(dy/dx) + 2y(dy/dx) = 0` (using the product rule on `x*y`). "
            "At `(2, 1)`, `4 + 1 + (2 + 2)(dy/dx) = 0`, so `dy/dx = -5/4`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "question_text": (
            "A rectangular enclosure is built against a straight stone wall (no fence needed along the wall) "
            "using `40 m` of fencing for the other three sides. What is the maximum possible enclosed area?"
        ),
        "code_snippet": "Constraint: x + 2y = 40,   Area: A(y) = x * y",
        "option_a": "200 m^2",
        "option_b": "100 m^2",
        "option_c": "160 m^2",
        "option_d": "400 m^2",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Substituting `x = 40 - 2y` gives `A(y) = 40y - 2y^2`. Setting `A'(y) = 40 - 4y = 0` gives `y = 10 m` "
            "(since `A''(y) = -4 < 0`), `x = 20 m`, and maximum area `20 * 10 = 200 m^2`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math111-derivatives-applications",
        "question_text": "Evaluate `lim_{x -> 0} (e^(2x) - 1 - 2x) / x^2`.",
        "code_snippet": None,
        "option_a": "0",
        "option_b": "1",
        "option_c": "4",
        "option_d": "2",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Direct substitution gives `0/0`. Applying L'Hospital's Rule once gives `lim_{x -> 0} (2e^(2x) - 2) / (2x)` "
            "(still `0/0`), and applying it a second time gives `lim_{x -> 0} 4e^(2x) / 2 = 4 / 2 = 2`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 111 Unit 3: math111-integrals-ftc (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "math111-integrals-ftc",
        "question_text": "Evaluate the definite integral `∫_0^2 (3x^2 + 4x + 1) dx`.",
        "code_snippet": None,
        "option_a": "16",
        "option_b": "20",
        "option_c": "18",
        "option_d": "14",
        "correct_option": AnswerOption.C,
        "explanation": (
            "An antiderivative is `x^3 + 2x^2 + x`. By FTC Part 2, evaluating from `0` to `2` gives "
            "`(8 + 8 + 2) - 0 = 18`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "question_text": (
            "What is the right-endpoint Riemann sum `R_4` for `f(x) = x^2` on `[0, 4]` using `n = 4` equal subintervals?"
        ),
        "code_snippet": "Delta_x = (4 - 0) / 4 = 1,   right endpoints: x_1=1, x_2=2, x_3=3, x_4=4",
        "option_a": "14",
        "option_b": "21.33",
        "option_c": "16",
        "option_d": "30",
        "correct_option": AnswerOption.D,
        "explanation": (
            "With `Delta_x = 1` and right endpoints `1, 2, 3, 4`, `R_4 = 1 * (1^2 + 2^2 + 3^2 + 4^2) = 1 + 4 + 9 + 16 = 30` "
            "(whereas `14` is the left-endpoint sum `0 + 1 + 4 + 9`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "question_text": "Evaluate `∫_0^1 2x * e^(x^2) dx` using substitution.",
        "code_snippet": None,
        "option_a": "e - 1",
        "option_b": "e",
        "option_c": "2e - 2",
        "option_d": "1",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Let `u = x^2`, so `du = 2x dx`, with transformed bounds `u(0) = 0` and `u(1) = 1`. "
            "The integral becomes `∫_0^1 e^u du = e^1 - e^0 = e - 1`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "question_text": "What is the average value `f_avg` of `f(x) = 3x^2` on the closed interval `[1, 3]`?",
        "code_snippet": None,
        "option_a": "26",
        "option_b": "13",
        "option_c": "9",
        "option_d": "15",
        "correct_option": AnswerOption.B,
        "explanation": (
            "By definition, `f_avg = (1 / (3 - 1)) * ∫_1^3 3x^2 dx = (1/2) * [x^3]_1^3 = (1/2) * (27 - 1) = 13`. "
            "Forgetting to divide by the interval length `b - a = 2` yields `26`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "question_text": "Let `F(x) = ∫_1^(x^2) sqrt(1 + t^3) dt`. What is `F'(x)`?",
        "code_snippet": None,
        "option_a": "sqrt(1 + x^6)",
        "option_b": "2x * sqrt(1 + x^3)",
        "option_c": "sqrt(1 + x^6) - sqrt(2)",
        "option_d": "2x * sqrt(1 + x^6)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Combining FTC Part 1 with the Chain Rule on the upper limit `u(x) = x^2` substitutes `t = x^2` "
            "into `sqrt(1 + t^3)` and multiplies by `u'(x) = 2x`, producing `2x * sqrt(1 + x^6)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math111-integrals-ftc",
        "question_text": "What is the total area enclosed between the parabola `y = 4 - x^2` and the x-axis `y = 0`?",
        "code_snippet": None,
        "option_a": "32/3",
        "option_b": "16/3",
        "option_c": "8",
        "option_d": "16",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The curve intersects `y = 0` at `x = -2` and `x = 2`. By symmetry, "
            "`Area = ∫_{-2}^2 (4 - x^2) dx = 2 * [4x - x^3/3]_0^2 = 2 * (8 - 8/3) = 32/3`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 213 Unit 1: math213-linear-systems-elimination (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "math213-linear-systems-elimination",
        "question_text": "What is the unique solution `(x, y)` of the linear system `x + 2y = 7` and `3x - y = 7`?",
        "code_snippet": None,
        "option_a": "(3, 2)",
        "option_b": "(2, 3)",
        "option_c": "(1, 3)",
        "option_d": "(5, 1)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Subtracting `3` times the first equation from the second gives `-7y = -14`, so `y = 2` and "
            "`x = 7 - 2(2) = 3`, giving `(3, 2)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "question_text": "How many solutions does the system represented by the augmented matrix below possess?",
        "code_snippet": (
            "[ 1   2  -1 |  3 ]\n"
            "[ 0   1   4 |  2 ]\n"
            "[ 0   0   0 |  5 ]"
        ),
        "option_a": "Exactly one unique solution",
        "option_b": "Zero solutions (inconsistent)",
        "option_c": "Infinitely many solutions with 1 free variable",
        "option_d": "Infinitely many solutions with 2 free variables",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The third row encodes `0*x + 0*y + 0*z = 5` (a pivot in the augmented right-hand column), "
            "which is impossible, making the linear system inconsistent."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "question_text": "Using back-substitution on the upper-triangular augmented matrix below, what is `x`?",
        "code_snippet": (
            "[ 1   1   1 |  6 ]\n"
            "[ 0   1   2 |  5 ]\n"
            "[ 0   0   3 |  6 ]"
        ),
        "option_a": "1",
        "option_b": "2",
        "option_c": "3",
        "option_d": "4",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Row 3 gives `z = 2`; substituting into Row 2 gives `y + 2(2) = 5 -> y = 1`; "
            "substituting both into Row 1 gives `x + 1 + 2 = 6 -> x = 3`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "question_text": "For what value of `k` does the system `x + 2y = 3` and `2x + 4y = k` have infinitely many solutions?",
        "code_snippet": None,
        "option_a": "k = 3",
        "option_b": "Any k != 6",
        "option_c": "k = 0",
        "option_d": "k = 6",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Applying `R2 <- R2 - 2*R1` produces `0*x + 0*y = k - 6`. If `k = 6`, the second equation becomes `0 = 0` "
            "with `y` free (infinitely many solutions); for any `k != 6`, the system has no solution."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "question_text": (
            "Suppose `A` is a `3 x 5` coefficient matrix whose RREF has exactly `3` pivot columns. "
            "How many free variables does the homogeneous system `A x = 0` have?"
        ),
        "code_snippet": None,
        "option_a": "0",
        "option_b": "2",
        "option_c": "3",
        "option_d": "5",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`A x = 0` has `5` unknowns (one per column of `A`) and `3` pivot variables, leaving `5 - 3 = 2` "
            "non-pivot columns corresponding to `2` free variables."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math213-linear-systems-elimination",
        "question_text": (
            "If `A` is a `4 x 6` matrix with `rank(A) = 3`, what is the dimension of the solution space of `A x = 0`?"
        ),
        "code_snippet": None,
        "option_a": "1",
        "option_b": "4",
        "option_c": "3",
        "option_d": "2",
        "correct_option": AnswerOption.C,
        "explanation": (
            "By the Rank-Nullity Theorem, `rank(A) + nullity(A) = n` (the number of columns `6`, not rows `4`). "
            "Hence `nullity(A) = 6 - 3 = 3`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 213 Unit 2: math213-matrices-determinants (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "math213-matrices-determinants",
        "question_text": "What is the determinant of the `2 x 2` matrix `A = [[4, 3], [2, 5]]`?",
        "code_snippet": None,
        "option_a": "26",
        "option_b": "-14",
        "option_c": "7",
        "option_d": "14",
        "correct_option": AnswerOption.D,
        "explanation": (
            "For `[[a, b], [c, d]]`, `det(A) = a*d - b*c = 4*5 - 3*2 = 20 - 6 = 14`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "question_text": "If `A = [[1, 2], [3, 4]]` and `B = [[5, 6], [7, 8]]`, what is entry `(A*B)_{1,2}` (row 1, column 2)?",
        "code_snippet": None,
        "option_a": "22",
        "option_b": "19",
        "option_c": "12",
        "option_d": "43",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Entry `(1, 2)` of `A*B` is the dot product of row 1 of `A` (`[1, 2]`) with column 2 of `B` (`[6, 8]^T`), "
            "which equals `1*6 + 2*8 = 22`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "question_text": "What is the inverse `A^(-1)` of `A = [[2, 1], [5, 3]]`?",
        "code_snippet": None,
        "option_a": "[[3, 1], [5, 2]]",
        "option_b": "[[3, -1], [-5, 2]]",
        "option_c": "[[-2, 1], [5, -3]]",
        "option_d": "[[1/2, 1], [1/5, 1/3]]",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Since `det(A) = 2*3 - 1*5 = 1`, swapping diagonal entries and negating off-diagonal entries gives "
            "`A^(-1) = (1/1) * [[3, -1], [-5, 2]]`, which satisfies `A * A^(-1) = I`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "question_text": (
            "An upper-triangular `4 x 4` matrix `U` has main-diagonal entries `2, -1, 3, 5`. "
            "If we swap row 1 and row 3 of `U` to obtain matrix `M`, what is `det(M)`?"
        ),
        "code_snippet": None,
        "option_a": "-30",
        "option_b": "0",
        "option_c": "30",
        "option_d": "-15",
        "correct_option": AnswerOption.C,
        "explanation": (
            "The determinant of triangular `U` is the product of its diagonal entries `2 * (-1) * 3 * 5 = -30`. "
            "A single row swap multiplies the determinant by `-1`, giving `det(M) = +30`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "question_text": (
            "Let `A` and `B` be `3 x 3` matrices with `det(A) = 2` and `det(B) = -3`. What is `det(2 * A * B^T)`?"
        ),
        "code_snippet": None,
        "option_a": "-48",
        "option_b": "-12",
        "option_c": "48",
        "option_d": "-24",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Scaling all `3` rows of a `3 x 3` matrix by `2` multiplies the determinant by `2^3 = 8` (not `2`), "
            "and `det(B^T) = det(B) = -3`, so `det(2 * A * B^T) = 8 * 2 * (-3) = -48`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math213-matrices-determinants",
        "question_text": "Using Cramer's Rule on `2x + y = 5` and `x - 3y = -8`, what is the value of `y`?",
        "code_snippet": None,
        "option_a": "1",
        "option_b": "-3",
        "option_c": "21/7 = -3",
        "option_d": "3",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Here `det(A) = 2(-3) - 1(1) = -7` and `det(A_y) = det([[2, 5], [1, -8]]) = -16 - 5 = -21`. "
            "By Cramer's Rule, `y = det(A_y) / det(A) = (-21) / (-7) = 3` (with `x = 1`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- MATH 213 Unit 3: math213-vector-spaces-eigenvalues (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "question_text": "Which subset of `R^3` is a valid vector subspace?",
        "code_snippet": None,
        "option_a": "{(x, y, z) : x + y + z = 1}",
        "option_b": "{(x, y, z) : x >= 0 and y >= 0}",
        "option_c": "{(x, y, z) : x - 2y + 3z = 0}",
        "option_d": "{(x, y, z) : x * y = 0}",
        "correct_option": AnswerOption.C,
        "explanation": (
            "A plane through the origin `x - 2y + 3z = 0` is the nullspace of `[1, -2, 3]`, so it contains `(0, 0, 0)` "
            "and is closed under addition and scalar multiplication; the other sets fail zero, negative scaling, or addition."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "question_text": "For `A = [[2, 1], [1, 2]]` and `v = [1, 1]^T`, `v` is an eigenvector of `A` with what eigenvalue `lambda`?",
        "code_snippet": None,
        "option_a": "1",
        "option_b": "2",
        "option_c": "4",
        "option_d": "3",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Multiplying `A * v` gives `[2(1) + 1(1), 1(1) + 2(1)]^T = [3, 3]^T = 3 * v`, so `lambda = 3`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "question_text": "For what real value of `k` are the vectors `v1 = (1, 2)` and `v2 = (3, k)` in `R^2` linearly dependent?",
        "code_snippet": None,
        "option_a": "6",
        "option_b": "3/2",
        "option_c": "-6",
        "option_d": "0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Two vectors in `R^2` are linearly dependent when one is a scalar multiple of the other (`det([[1, 3], [2, k]]) = k - 6 = 0`), "
            "which happens at `k = 6` (`v2 = 3 * v1`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "question_text": "What are the eigenvalues of `A = [[4, 1], [2, 3]]`?",
        "code_snippet": None,
        "option_a": "lambda = 1 and lambda = 6",
        "option_b": "lambda = 2 and lambda = 5",
        "option_c": "lambda = 3 and lambda = 4",
        "option_d": "lambda = -2 and lambda = 5",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The characteristic equation is `det(A - lambda*I) = (4 - lambda)(3 - lambda) - 2 = lambda^2 - 7*lambda + 10 = 0`, "
            "which factors as `(lambda - 2)(lambda - 5) = 0`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "question_text": "If a `3 x 3` matrix `A` has eigenvalues `-1`, `2`, and `4`, what are `trace(A)` and `det(A)`?",
        "code_snippet": None,
        "option_a": "trace(A) = -8, det(A) = 5",
        "option_b": "trace(A) = 7, det(A) = 8",
        "option_c": "trace(A) = 5, det(A) = 8",
        "option_d": "trace(A) = 5, det(A) = -8",
        "correct_option": AnswerOption.D,
        "explanation": (
            "For any square matrix, `trace(A)` equals the sum of eigenvalues (`-1 + 2 + 4 = 5`) and `det(A)` "
            "equals the product of eigenvalues (`(-1) * 2 * 4 = -8`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "math213-vector-spaces-eigenvalues",
        "question_text": (
            "A `3 x 3` real matrix `A` has characteristic polynomial `-(lambda - 2)^2 (lambda - 5)`. "
            "Under what exact condition is `A` diagonalizable over `R`?"
        ),
        "code_snippet": None,
        "option_a": "rank(A - 2I) = 1 (so dim Nul(A - 2I) = 2)",
        "option_b": "rank(A - 2I) = 2 (so dim Nul(A - 2I) = 1)",
        "option_c": "Never, because repeated eigenvalues forbid diagonalization",
        "option_d": "det(A) = 0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`A` is diagonalizable iff every eigenvalue's geometric multiplicity equals its algebraic multiplicity. "
            "For `lambda = 2` (algebraic multiplicity `2`), `dim Nul(A - 2I)` must be `2`, which by Rank-Nullity means `rank(A - 2I) = 3 - 2 = 1`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- PHYS 101 Unit 1: phys101-vectors-kinematics (6 questions: A, B, C, D, B, C) ---
    {
        "topic_slug": "phys101-vectors-kinematics",
        "question_text": "What is the magnitude `|A|` of the 3D displacement vector `A = 3 i - 4 j + 12 k` (in meters)?",
        "code_snippet": None,
        "option_a": "13 m",
        "option_b": "11 m",
        "option_c": "19 m",
        "option_d": "169 m",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The Euclidean norm is `|A| = sqrt(3^2 + (-4)^2 + 12^2) = sqrt(9 + 16 + 144) = sqrt(169) = 13 m`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "question_text": (
            "A car starts from rest (`v_0 = 0`) and accelerates uniformly along a straight test track at `3.0 m/s^2` "
            "for `4.0 s`. How far does it travel?"
        ),
        "code_snippet": None,
        "option_a": "12 m",
        "option_b": "24 m",
        "option_c": "48 m",
        "option_d": "6 m",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Using `Delta_x = v_0 * t + 0.5 * a * t^2` with `v_0 = 0`, `Delta_x = 0.5 * 3.0 * (4.0)^2 = 24 m`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "question_text": "For what scalar `c` are `A = 2 i + c j - 3 k` and `B = 4 i - 2 j + 2 k` perpendicular?",
        "code_snippet": None,
        "option_a": "7",
        "option_b": "-1",
        "option_c": "1",
        "option_d": "0",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Nonzero vectors are perpendicular iff `A . B = 0`: `2(4) + c(-2) + (-3)(2) = 8 - 2c - 6 = 0`, which gives `c = 1`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "question_text": (
            "A particle's position along the x-axis is `x(t) = 2t^3 - 9t^2 + 12t + 5` (in meters, `t` in seconds). "
            "What is its instantaneous acceleration `a(t)` at `t = 2.0 s`?"
        ),
        "code_snippet": None,
        "option_a": "0 m/s^2",
        "option_b": "-6 m/s^2",
        "option_c": "12 m/s^2",
        "option_d": "6 m/s^2",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Differentiating gives `v(t) = 6t^2 - 18t + 12` and `a(t) = 12t - 18`. At `t = 2.0 s`, `v(2) = 0` "
            "(momentarily at rest), while `a(2) = 12(2) - 18 = 6 m/s^2`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "question_text": (
            "Ignoring air resistance (`g = 10 m/s^2`), a ball is launched from level ground at `v_0 = 20 m/s` "
            "at `30 deg` above the horizontal (`sin 30 deg = 0.5`). What maximum height above ground does it reach?"
        ),
        "code_snippet": None,
        "option_a": "20 m",
        "option_b": "5.0 m",
        "option_c": "10 m",
        "option_d": "15 m",
        "correct_option": AnswerOption.B,
        "explanation": (
            "The initial vertical velocity component is `v_0y = 20 * sin(30 deg) = 10 m/s`. At the apex `v_y = 0`, "
            "so `H = v_0y^2 / (2g) = 100 / 20 = 5.0 m`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "phys101-vectors-kinematics",
        "question_text": (
            "A sensor pod moves at a constant speed of `6.0 m/s` around a horizontal circle of radius `3.0 m`. "
            "What are the magnitude and direction of its acceleration?"
        ),
        "code_snippet": None,
        "option_a": "0 m/s^2 because its speed is constant",
        "option_b": "2.0 m/s^2 tangent to the circle",
        "option_c": "12 m/s^2 directed radially inward toward the center",
        "option_d": "12 m/s^2 directed radially outward away from the center",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Even at constant speed, the velocity direction changes continuously, requiring centripetal acceleration "
            "`a_c = v^2 / r = 6.0^2 / 3.0 = 12 m/s^2` pointing radially inward toward the circle's center."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- PHYS 101 Unit 2: phys101-newton-work-energy (6 questions: D, A, B, C, A, D) ---
    {
        "topic_slug": "phys101-newton-work-energy",
        "question_text": "A net external force of `18 N` acts on a `6.0 kg` cart on a frictionless rail. What is its acceleration?",
        "code_snippet": None,
        "option_a": "108 m/s^2",
        "option_b": "0.33 m/s^2",
        "option_c": "12 m/s^2",
        "option_d": "3.0 m/s^2",
        "correct_option": AnswerOption.D,
        "explanation": (
            "By Newton's Second Law (`F_net = m * a`), `a = 18 N / 6.0 kg = 3.0 m/s^2`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "question_text": (
            "A rope pulls a crate `5.0 m` across a horizontal floor with a constant tension of `40 N` angled at "
            "`60 deg` above the horizontal (`cos 60 deg = 0.5`). How much work does the tension force perform?"
        ),
        "code_snippet": None,
        "option_a": "100 J",
        "option_b": "200 J",
        "option_c": "173 J",
        "option_d": "0 J",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Work by a constant force is `W = F * d * cos(theta) = 40 * 5.0 * 0.5 = 100 J` (only the horizontal "
            "component `F cos 60 deg` acts along the displacement)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "question_text": (
            "A `5.0 kg` block on a horizontal table (`g = 10 m/s^2`, kinetic friction coefficient `mu_k = 0.20`) "
            "is pulled horizontally by a `25 N` force. What is the block's acceleration?"
        ),
        "code_snippet": None,
        "option_a": "5.0 m/s^2",
        "option_b": "3.0 m/s^2",
        "option_c": "2.0 m/s^2",
        "option_d": "1.0 m/s^2",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Here `N = m*g = 50 N` and kinetic friction is `f_k = mu_k * N = 0.20 * 50 = 10 N`. "
            "Thus `a = (25 - 10) / 5.0 = 3.0 m/s^2`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "question_text": (
            "In an ideal Atwood machine (`g = 10 m/s^2`), masses `m_1 = 2.0 kg` and `m_2 = 3.0 kg` hang from a "
            "massless cord over a frictionless massless pulley. What is the magnitude of their acceleration?"
        ),
        "code_snippet": None,
        "option_a": "3.3 m/s^2",
        "option_b": "5.0 m/s^2",
        "option_c": "2.0 m/s^2",
        "option_d": "10 m/s^2",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Applying Newton's Second Law to the coupled system gives `a = (m_2 - m_1)g / (m_1 + m_2) = (1.0 * 10) / 5.0 = 2.0 m/s^2`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "question_text": (
            "A `0.50 kg` glider moving at `4.0 m/s` on a frictionless air track strikes an uncompressed ideal "
            "spring (`k = 200 N/m`). What is the maximum compression `x_max` of the spring?"
        ),
        "code_snippet": None,
        "option_a": "0.20 m",
        "option_b": "0.04 m",
        "option_c": "0.40 m",
        "option_d": "0.10 m",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Conserving mechanical energy (`0.5 * m * v^2 = 0.5 * k * x_max^2`) gives `0.5 * 0.50 * 16 = 4.0 J = 100 * x_max^2`, "
            "so `x_max^2 = 0.04` and `x_max = 0.20 m`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "phys101-newton-work-energy",
        "question_text": (
            "A `2.0 kg` particle starts from rest at `x = 0` and moves under a net position-dependent force "
            "`F_x(x) = 8x` (in N, with `x` in m). What is its speed at `x = 3.0 m`?"
        ),
        "code_snippet": None,
        "option_a": "12 m/s",
        "option_b": "36 m/s",
        "option_c": "4.9 m/s",
        "option_d": "6.0 m/s",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Net work is `W = ∫_0^3 8x dx = [4x^2]_0^3 = 36 J`. By the Work-Energy Theorem, `0.5 * 2.0 * v^2 = 36`, "
            "yielding `v = 6.0 m/s`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- PHYS 101 Unit 3: phys101-momentum-rotation (6 questions: C, D, A, B, D, A) ---
    {
        "topic_slug": "phys101-momentum-rotation",
        "question_text": (
            "A `0.50 kg` ball moving at `+6.0 m/s` hits a rigid wall head-on and rebounds at `-4.0 m/s`. "
            "What is the impulse `J_x` delivered to the ball by the wall?"
        ),
        "code_snippet": None,
        "option_a": "-1.0 N*s",
        "option_b": "+5.0 N*s",
        "option_c": "-5.0 N*s",
        "option_d": "-10 N*s",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Impulse equals change in vector momentum: `J_x = m * (v_f - v_i) = 0.50 * (-4.0 - 6.0) = -5.0 N*s` "
            "(subtracting speeds instead of velocities wrongly gives `-1.0 N*s`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "question_text": (
            "A `3.0 kg` cart moving at `4.0 m/s` collides with and latches onto a stationary `1.0 kg` cart "
            "on a frictionless track. What is their common speed immediately after the collision?"
        ),
        "code_snippet": None,
        "option_a": "4.0 m/s",
        "option_b": "2.0 m/s",
        "option_c": "1.33 m/s",
        "option_d": "3.0 m/s",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Linear momentum is conserved in a perfectly inelastic collision: `v_f = (3.0 * 4.0 + 0) / (3.0 + 1.0) = 12 / 4 = 3.0 m/s`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "question_text": (
            "A flywheel rotating at `omega_0 = 2.0 rad/s` undergoes constant angular acceleration `alpha = 3.0 rad/s^2` "
            "for `4.0 s`. Through what total angle `Delta_theta` does it turn?"
        ),
        "code_snippet": None,
        "option_a": "32 rad",
        "option_b": "14 rad",
        "option_c": "24 rad",
        "option_d": "56 rad",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Using `Delta_theta = omega_0 * t + 0.5 * alpha * t^2` gives `2.0(4.0) + 0.5(3.0)(16) = 8 + 24 = 32 rad`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "question_text": (
            "A uniform solid disk (`I = 0.5 * M * R^2`, `M = 4.0 kg`, `R = 0.50 m`) is free to rotate about its "
            "frictionless axle while a cord wrapped around its rim pulls tangentially with `T = 6.0 N`. What is `alpha`?"
        ),
        "code_snippet": None,
        "option_a": "3.0 rad/s^2",
        "option_b": "6.0 rad/s^2",
        "option_c": "12 rad/s^2",
        "option_d": "1.5 rad/s^2",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Here `I = 0.5 * 4.0 * (0.50)^2 = 0.50 kg*m^2` and `tau = R * T = 0.50 * 6.0 = 3.0 N*m`, "
            "so `alpha = tau / I = 3.0 / 0.50 = 6.0 rad/s^2`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "question_text": (
            "An isolated turntable-dumbbell system initially rotates at `omega_i = 2.0 rad/s` with `I_i = 6.0 kg*m^2`. "
            "Internal muscles pull the dumbbells inward until `I_f = 2.0 kg*m^2`. What are `omega_f` and the rotational kinetic energy change?"
        ),
        "code_snippet": None,
        "option_a": "omega_f = 6.0 rad/s, K_rot stays constant at 12 J",
        "option_b": "omega_f = 0.67 rad/s, K_rot decreases from 12 J to 4 J",
        "option_c": "omega_f = 18 rad/s, K_rot increases from 12 J to 324 J",
        "option_d": "omega_f = 6.0 rad/s, K_rot increases from 12 J to 36 J",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Zero external torque conserves `L = I * omega`, so `omega_f = (6.0 / 2.0) * 2.0 = 6.0 rad/s`. "
            "Internal work increases `K_rot = 0.5 * I * omega^2` from `0.5(6.0)(4) = 12 J` to `0.5(2.0)(36) = 36 J`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "phys101-momentum-rotation",
        "question_text": (
            "A solid cylinder (`I_cm = 0.5 * M * R^2`) starts from rest and rolls without slipping down a ramp of "
            "vertical height `h = 2.7 m` (`g = 10 m/s^2`). What is its center-of-mass speed at the bottom?"
        ),
        "code_snippet": None,
        "option_a": "6.0 m/s",
        "option_b": "7.35 m/s",
        "option_c": "5.2 m/s",
        "option_d": "36 m/s",
        "correct_option": AnswerOption.A,
        "explanation": (
            "With `v = omega * R`, total kinetic energy at the bottom is `0.5 M v^2 + 0.5 (0.5 M R^2)(v/R)^2 = (3/4) M v^2`. "
            "Setting `(3/4) M v^2 = M g h` gives `v = sqrt((4/3) * 10 * 2.7) = sqrt(36) = 6.0 m/s`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
