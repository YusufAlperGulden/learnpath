"""Departmental & Science electives Part 2: COME 404 (Automata) and COME 444 (Artificial Intelligence).

Covers confirmed `curYil=3146` Computer Engineering electives:
  - COME 404 Automata Theory and Formal Languages (`SEC VI` Science Elective: DFA/NFA/regex, CFG/CNF/PDA, Turing machines & decidability)
  - COME 444 Artificial Intelligence (`SEC III` Departmental Elective: heuristic/adversarial search & CSPs, logic/knowledge/expert systems, Bayesian networks/MDPs/RL)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 444: Artificial Intelligence (Semester 6 SEC III, 1641..1643) ---
    {
        "slug": "come444-search-heuristics-games",
        "name": "COME 444: State-Space Search, Admissible `A*` Heuristics, Minimax & CSPs",
        "description": (
            "PEAS rational agents, uninformed BFS/DFS/UCS/IDS vs informed greedy and `A*` search "
            "(admissibility & consistency), adversarial Minimax with Alpha-Beta pruning, and "
            "Constraint Satisfaction Problems (`AC-3` arc consistency, MRV/LCV backtracking)."
        ),
        "display_order": 1641,
        "prereqs": ["come218-graphs-sorting"],
    },
    {
        "slug": "come444-knowledge-logic-planning",
        "name": "COME 444: Knowledge Representation, First-Order Resolution, Expert Systems & Planning",
        "description": (
            "Propositional and First-Order Logic (`FOL`) model checking, Skolemization, unification, "
            "and resolution refutation, Horn clauses (`forward`/`backward` chaining), rule-based "
            "expert-system shells/ontologies, and classical STRIPS/PDDL planning."
        ),
        "display_order": 1642,
        "prereqs": ["come444-search-heuristics-games"],
    },
    {
        "slug": "come444-probabilistic-reasoning-ml",
        "name": "COME 444: Bayesian Networks, Markov Decision Processes & Reinforcement Learning",
        "description": (
            "Conditional independence and `d`-separation in Bayesian Networks, exact/approximate "
            "probabilistic inference, Markov Decision Processes (`Bellman` optimality, value/policy "
            "iteration), model-free `Q`-learning (`epsilon`-greedy), and perceptron/MLP foundations."
        ),
        "display_order": 1643,
        "prereqs": ["come444-knowledge-logic-planning"],
    },
    # --- COME 404: Automata Theory and Formal Languages (Semester 7 SEC VI, 1751..1753) ---
    {
        "slug": "come404-dfa-nfa-regular-languages",
        "name": "COME 404: Finite Automata (`DFA`/`NFA`), Regular Expressions & Pumping Lemma",
        "description": (
            "Alphabets, strings, and Chomsky hierarchy overview, `DFA` vs `epsilon-NFA` subset "
            "construction (`2^|Q|`), Kleene's theorem and regular expressions, DFA state minimization "
            "(Myhill-Nerode), regular closure properties, and the Pumping Lemma for regular languages."
        ),
        "display_order": 1751,
        "prereqs": ["come211-logic-proofs"],
    },
    {
        "slug": "come404-cfg-pda-parsing",
        "name": "COME 404: Context-Free Grammars, Chomsky Normal Form, Pushdown Automata & CFLs",
        "description": (
            "Context-Free Grammars (`CFG`), parse trees and syntactic ambiguity, Chomsky Normal Form "
            "(`CNF`) and `O(n^3)` CYK membership, nondeterministic vs deterministic Pushdown Automata "
            "(`NPDA` = `CFL`), CFL closure properties, and the Pumping Lemma for CFLs."
        ),
        "display_order": 1752,
        "prereqs": ["come404-dfa-nfa-regular-languages"],
    },
    {
        "slug": "come404-turing-decidability-complexity",
        "name": "COME 404: Turing Machines, Church-Turing Thesis, Undecidability & Complexity",
        "description": (
            "Standard vs multi-tape/nondeterministic Turing Machines, decidable (`R`) vs "
            "Turing-recognizable (`RE`) languages, diagonalization and Halting Problem (`A_TM`) "
            "undecidability, mapping reductions (`<=_m`), Rice's Theorem, and `TIME`/`SPACE` classes."
        ),
        "display_order": 1753,
        "prereqs": ["come404-cfg-pda-parsing"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 444 Unit 1: come444-search-heuristics-games (5 EN + 2 TR) ---
    {
        "topic_slug": "come444-search-heuristics-games",
        "title": "Harvard CS50 AI Lecture 0: Uninformed Search, `A*` Heuristics, Minimax & Alpha-Beta",
        "description": (
            "Full Harvard AI lecture tracing BFS/DFS frontiers, `A*` admissibility/consistency, "
            "and adversarial game-tree pruning."
        ),
        "external_url": "https://www.youtube.com/watch?v=WbzNRTTrX0g",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 55,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "title": "Sebastian Lague: Minimax & Alpha-Beta Pruning Visualized on Game Trees",
        "description": (
            "Step-by-step animation showing how `alpha >= beta` cutoffs prune subtrees without "
            "changing the optimal minimax root decision."
        ),
        "external_url": "https://www.youtube.com/watch?v=l-hh51ncgDI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "title": "Red Blob Games: Interactive Introduction to `A*`, Dijkstra & Greedy Best-First Search",
        "description": (
            "Interactive grid pathfinding guide contrasting frontier expansion under `g(n)`, `h(n)`, "
            "and `f(n) = g(n) + h(n)`."
        ),
        "external_url": "https://www.redblobgames.com/pathfinding/a-star/introduction.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "title": "Poole & Mackworth — Artificial Intelligence 3e Ch. 3: Searching for Solutions",
        "description": (
            "Open textbook chapter proving `A*` optimality, heuristic dominance, iterative deepening, "
            "and cycle pruning."
        ),
        "external_url": "https://artint.info/3e/html/ArtInt3e.Ch3.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "title": "Harvard CS50 AI Project 0: Implementing Optimal Minimax Tic-Tac-Toe Agent",
        "description": (
            "Hands-on Python AI lab implementing `actions`, `result`, `terminal`, `utility`, and "
            "minimax search."
        ),
        "external_url": "https://cs50.harvard.edu/ai/2024/projects/0/tictactoe/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "title": "BilgisayarKavramları: `A*` (A Yıldız) Sezgisel Arama Algoritması",
        "description": (
            "`f(n) = g(n) + h(n)` değerlendirme fonksiyonunu ve kabul edilebilir sezgiselleri "
            "örnek graf üzerinde çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=7daxVRoKwIA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "title": "BilgisayarKavramları: Oyun Ağaçları, `Minimax` ve Alfa-Beta Budaması",
        "description": (
            "İki oyunculu sıfır toplamlı oyunlarda `Minimax` karar ağacını anlatan Türkçe yapay "
            "zekâ dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=GwWLaMzXCVc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- COME 444 Unit 2: come444-knowledge-logic-planning (5 EN + 2 TR) ---
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "title": "Harvard CS50 AI Lecture 1: Knowledge Bases, Entailment, Resolution & FOL",
        "description": (
            "Covers model checking, conjunctive normal form (`CNF`), resolution refutation, "
            "and First-Order Logic representation."
        ),
        "external_url": "https://www.youtube.com/watch?v=HWQLez87vqM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "title": "Neso Academy: First-Order Predicate Logic — Quantifiers, Terms & Knowledge Bases",
        "description": (
            "Structured walkthrough translating natural-language domain rules into `forall` and "
            "`exists` predicate formulas."
        ),
        "external_url": "https://www.youtube.com/watch?v=ARywou8HLQk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "title": "Harvard CS50 AI Week 1 Notes: Propositional Inference, Horn Clauses & Resolution",
        "description": (
            "Detailed illustrated lecture notes on `KB |= alpha`, Modus Ponens, CNF conversion, "
            "and proof by contradiction."
        ),
        "external_url": "https://cs50.harvard.edu/ai/2024/weeks/1/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "title": "Poole & Mackworth — Artificial Intelligence 3e Ch. 5: Propositions & Inference",
        "description": (
            "Rigorous coverage of definite clauses, bottom-up forward chaining vs top-down "
            "backward-chaining expert reasoning, and knowledge debugging."
        ),
        "external_url": "https://artint.info/3e/html/ArtInt3e.Ch5.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "title": "Harvard CS50 AI Project 1 (`Knights`): Automated Logical Entailment Engine Lab",
        "description": (
            "Python programming exercise encoding logical puzzles into propositional knowledge "
            "bases and querying `model_check`."
        ),
        "external_url": "https://cs50.harvard.edu/ai/2024/projects/1/knights/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "title": "BilgisayarKavramları: Yapay Zekâ ve Bilgi Tabanlı Uzman Sistemlere Giriş",
        "description": (
            "Bilgi mühendisliği, kural tabanlı uzman sistem mimarisi ve çıkarım motorlarını "
            "anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=1xOe1vc-dJw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "title": "Yapay Zekâya Giriş: Bilgi Temsili, Semantik Ağlar ve Mantıksal Çıkarım",
        "description": (
            "Önermeler/yüklemler mantığı, ileri-geri zincirleme (`forward/backward chaining`) ve "
            "uzman sistem kabuklarını özetleyen Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=XG6z8tXV4LY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 32,
    },
    # --- COME 444 Unit 3: come444-probabilistic-reasoning-ml (5 EN + 2 TR) ---
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "title": "Harvard CS50 AI Lecture 2: Probability, Bayesian Networks & Markov Models",
        "description": (
            "Explains conditional probability tables (`CPTs`), joint factorization on DAGs, "
            "marginalization, and Hidden Markov Models."
        ),
        "external_url": "https://www.youtube.com/watch?v=D8RRq3TbtHU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 52,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "title": "Cyrill Stachniss: Markov Decision Processes (`MDPs`) & Bellman Equations in 5 Minutes",
        "description": (
            "Concise derivation of stochastic state transitions `P(s' | s, a)`, discount factor "
            "`gamma`, and optimal policy `pi*`."
        ),
        "external_url": "https://www.youtube.com/watch?v=4Fqt2Nk2lhY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 10,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "title": "Poole & Mackworth — Artificial Intelligence 3e Ch. 9: Reasoning with Uncertainty",
        "description": (
            "Covers belief networks, `d`-separation (chain, fork, and v-structure collider "
            "explaining-away), and variable elimination."
        ),
        "external_url": "https://artint.info/3e/html/ArtInt3e.Ch9.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "title": "Poole & Mackworth — Artificial Intelligence 3e Ch. 13: Reinforcement Learning",
        "description": (
            "Develops temporal-difference learning, `Q`-learning, SARSA, and `epsilon`-greedy "
            "exploration vs exploitation."
        ),
        "external_url": "https://artint.info/3e/html/ArtInt3e.Ch13.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "title": "Harvard CS50 AI Project 4 (`Shopping`): Supervised Classification & Sensitivity/Specificity Lab",
        "description": (
            "Hands-on Python AI assignment training a classifier on user session features and "
            "computing sensitivity and specificity."
        ),
        "external_url": "https://cs50.harvard.edu/ai/2024/projects/4/shopping/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "title": "BilgisayarKavramları: Yapay Sinir Ağları — Perceptron Kavramı ve Öğrenme Kuralı",
        "description": (
            "Tek katmanlı algılayıcı (`Perceptron`), ağırlık güncellemesi ve doğrusal ayrılabilirliği "
            "anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=5Lo_HUDtxtw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "title": "Prof. Dr. Serkan Akkoyun: Yapay Sinir Ağları ve Makine Öğrenmesi Temelleri",
        "description": (
            "İleri beslemeli yapay sinir ağları, aktivasyon fonksiyonları ve hata azaltma "
            "süreçlerini inceleyen Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=0QqPsA4JSF4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 404 Unit 1: come404-dfa-nfa-regular-languages (5 EN + 2 TR) ---
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "title": "MIT 18.404J (Michael Sipser) Lecture 1: Finite Automata & Regular Operations",
        "description": (
            "Michael Sipser's foundational MIT lecture defining formal `DFA` 5-tuples, state "
            "diagrams, and regular closure operations."
        ),
        "external_url": "https://www.youtube.com/watch?v=9syvZr-9xwk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "title": "MIT 18.404J (Michael Sipser) Lecture 2: Nondeterminism (`NFA`), Subset Construction & Regex",
        "description": (
            "Proves `NFA` = `DFA` equivalence via subset construction and Kleene's equivalence "
            "with regular expressions."
        ),
        "external_url": "https://www.youtube.com/watch?v=oNsscmUwjMU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "title": "Stanford Automata Theory Overview: Formal Languages, `DFA`s, `NFA`s & Chomsky Hierarchy",
        "description": (
            "Concise Stanford reference summarizing regular, context-free, context-sensitive, "
            "and recursively enumerable language classes."
        ),
        "external_url": "https://cs.stanford.edu/people/eroberts/courses/soco/projects/2004-05/automata-theory/basics.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "title": "MIT OCW 18.404J Theory of Computation Lecture Notes (Regular Languages & Pumping Lemma)",
        "description": (
            "Official MIT lecture notes covering `GNFA` state rip-out, regular non-membership "
            "adversary proofs via the Pumping Lemma, and Myhill-Nerode."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "title": "RegexOne: Interactive Regular Expression Lessons & Pattern-Matching Exercises",
        "description": (
            "Hands-on interactive lessons practicing Kleene closures, character classes, anchors, "
            "and capture groups."
        ),
        "external_url": "https://regexone.com/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "title": "Biçimsel Diller ve Otomata Teorisi: Sonlu Otomatalar (`DFA` ve `NFA`)",
        "description": (
            "Alfabe, dil, deterministik ve deterministik olmayan sonlu durum makinelerini örneklerle "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=T0i6-ipEuBw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "title": "Biçimsel Diller ve Otomata Teorisi: Düzenli İfadeler (`Regular Expressions`)",
        "description": (
            "Düzenli ifadelerin sözdizimi ve sonlu otomatalarla eşdeğerliğini inceleyen Türkçe "
            "üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=ziifeQUidMs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- COME 404 Unit 2: come404-cfg-pda-parsing (5 EN + 2 TR) ---
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "title": "Neso Academy: Context-Free Grammars (`CFG`) & Context-Free Languages",
        "description": (
            "Introduces terminals, nonterminals, production derivations, leftmost/rightmost "
            "derivations, and `L = {a^n b^n}`."
        ),
        "external_url": "https://www.youtube.com/watch?v=5_tfVe7ED3g",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "title": "Neso Academy: Pushdown Automata (`PDA`) — Stack Transitions & Acceptance Modes",
        "description": (
            "Explains the `7`-tuple `PDA` model, `epsilon`/pop/push stack transitions, and why "
            "nondeterminism strictly increases `PDA` power (`NPDA > DPDA`)."
        ),
        "external_url": "https://www.youtube.com/watch?v=4ejIAmp_Atw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "title": "Jeff Erickson — Models of Computation Notes: Context-Free Languages, `CNF` & `CYK`",
        "description": (
            "Rigorous university notes deriving Chomsky Normal Form conversion and the `O(n^3)` "
            "Cocke-Younger-Kasami dynamic-programming parser."
        ),
        "external_url": "https://jeffe.cs.illinois.edu/teaching/algorithms/models/05-context-free.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "title": "MIT OCW 18.404J Problem Sets: `CFG`, `PDA`, CFL Closure & Pumping Lemma Problems",
        "description": (
            "MIT Theory of Computation problem sets testing `CFG`/`PDA` constructions and non-CFL "
            "proofs (`{a^n b^n c^n}`)."
        ),
        "external_url": "https://ocw.mit.edu/courses/18-404j-theory-of-computation-fall-2020/pages/assignments/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "title": "Interactive Automata Toolbox: `CFG` to Chomsky Normal Form (`CNF`) Converter",
        "description": (
            "Browser lab converting user-entered context-free grammars step-by-step (`START`, "
            "`TERM`, `BIN`, `DEL`, `UNIT`) into Chomsky Normal Form."
        ),
        "external_url": "https://cyberzhg.github.io/toolbox/cfg2cnf",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "title": "Emre Sermutlu: Bağlamdan Bağımsız Gramerler (`Context-Free Grammars`)",
        "description": (
            "Türetim ağaçları, belirsizlik (`ambiguity`) ve bağlamdan bağımsız dilleri anlatan "
            "Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=e31sxzHmJRA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 23,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "title": "Emre Sermutlu: Yığıt Yapılı Otomatlar (`Pushdown Automata — PDA`)",
        "description": (
            "Yığıt (`stack`) belleği kullanan `PDA` geçişlerini ve `CFG` eşdeğerliğini örneklerle "
            "açıklayan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=_V3YVdSLqzk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    # --- COME 404 Unit 3: come404-turing-decidability-complexity (5 EN + 2 TR) ---
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "title": "Spanning Tree: Understanding Turing's Halting Problem Proof by Contradiction",
        "description": (
            "Visual diagonalization walkthrough constructing paradoxical machine `D(<M>)` to prove "
            "no general halt-decider can exist."
        ),
        "external_url": "https://www.youtube.com/watch?v=Kzx88YBF7dY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "title": "Neso Academy: Decidable (`Recursive`) vs. Turing-Recognizable (`RE`) Languages",
        "description": (
            "Clarifies total halting deciders vs semi-deciders that may loop forever on rejected "
            "inputs, plus complementation theorem (`L` decidable iff `L` and `co-L` are `RE`)."
        ),
        "external_url": "https://www.youtube.com/watch?v=JfX7VK7ocRU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "title": "Stanford Encyclopedia of Philosophy: Turing Machines, Universal TMs & Church-Turing Thesis",
        "description": (
            "Authoritative reference on formal Turing machine configurations, universal simulation, "
            "unsolvability, and the Church-Turing thesis."
        ),
        "external_url": "https://plato.stanford.edu/entries/turing-machine/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "title": "Stanford Encyclopedia of Philosophy: Computational Complexity (`P`, `NP`, `PSPACE`, `EXPTIME`)",
        "description": (
            "Comprehensive survey of time/space hierarchy theorems, Savitch's theorem (`NPSPACE = "
            "PSPACE`), Cook-Levin theorem, and `P` vs `NP`."
        ),
        "external_url": "https://plato.stanford.edu/entries/computational-complexity/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "title": "Turing Machine Simulator: Interactive Single- & Multi-Tape State Transition Lab",
        "description": (
            "Browser-based simulator where learners write transition rules `(q, sym) -> (q', sym', L/R)` "
            "and step tape heads visually."
        ),
        "external_url": "https://turingmachinesimulator.com/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "title": "Berat Ersarı: Turing Makinesi Tanımı ve Bant Geçiş Tasarımı",
        "description": (
            "Turing makinesinin 7-li tanımını ve `{a^n b^n c^n}` dili için bant okuma/yazma "
            "adımlarını gösteren Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=G0F3wJQd_VM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "title": "Ömer Üçer: Otomata Teorisi — Turing Makineleri ve Hesaplanabilirlik",
        "description": (
            "Çok bantlı Turing makineleri, Church-Turing tezi ve karar verilebilirlik kavramlarını "
            "işleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=UIMTjmaF5Ms",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 444 Unit 1: come444-search-heuristics-games (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "come444-search-heuristics-games",
        "question_text": (
            "In `A*` tree search (`f(n) = g(n) + h(n)`), what condition on heuristic `h(n)` "
            "guarantees that `A*` finds a minimum-cost path (assuming positive step costs `>= eps > 0`)?"
        ),
        "code_snippet": "f(n) = g(n) + h(n)",
        "option_a": "**Admissibility**: `0 <= h(n) <= h*(n)` (never overestimates true remaining cost `h*(n)` to a goal)",
        "option_b": "`h(n) >= h*(n)` for every node `n`",
        "option_c": "`h(n)` must equal `g(n)` at every depth",
        "option_d": "Only `h(n) = 0` guarantees optimality",
        "correct_option": AnswerOption.A,
        "explanation": (
            "An admissible heuristic never overestimates `h*(n)`, so no suboptimal goal `G_2` with "
            "`f(G_2) = g(G_2) > C*` can be popped before an ancestor `n` on an optimal path (`f(n) <= C*`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "question_text": (
            "Compare **Breadth-First Search (`BFS`)** and **Iterative Deepening Depth-First Search "
            "(`IDS`)** on a finite branching factor `b` and shallowest goal depth `d` (unit step cost):"
        ),
        "code_snippet": "Branching factor = b,   shallowest goal depth = d",
        "option_a": "`BFS` uses `O(b d)` memory and `IDS` uses `O(b^d)` memory",
        "option_b": (
            "Both find a shallowest goal in `O(b^d)` time, while `IDS` reduces frontier memory "
            "from `BFS`'s exponential `O(b^d)` down to linear `O(b d)`"
        ),
        "option_c": "`IDS` is incomplete when cycles exist even at finite depth",
        "option_d": "`IDS` takes `O(d * b^d)` asymptotically strictly worse time than `O(b^d)` for `b >= 2`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Because `(b / (b - 1))^2` is a small constant for `b >= 2`, regenerating upper levels "
            "in `IDS` still costs `O(b^d)` time while keeping only the current `O(b d)` DFS branch in memory."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "question_text": (
            "Consider a two-ply `MAX`–`MIN` game tree where root `MAX` chooses between left `MIN` "
            "node `L` (children `[3, 12, 8]`) and right `MIN` node `R` (children `[2, X, Y]`), "
            "evaluated left-to-right under **Alpha-Beta pruning**. What happens at node `R`?"
        ),
        "code_snippet": (
            "        MAX (alpha = ?, beta = +inf)\n"
            "       /                            \\\n"
            "  MIN L: [3, 12, 8]            MIN R: [2, X, Y]"
        ),
        "option_a": "Alpha-Beta must evaluate both `X` and `Y` before returning",
        "option_b": "`MAX` chooses `12` from `L` and prunes `2`, `X`, and `Y`",
        "option_c": (
            "`L` returns `min(3, 12, 8) = 3` (setting `alpha = 3`); at `R`, seeing first leaf `2` "
            "sets `beta = 2 <= alpha = 3`, immediately **pruning `X` and `Y`** and returning root value `3`"
        ),
        "option_d": "Pruning only occurs if `2 > 3`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Once `L` guarantees `MAX` at least `alpha = 3`, seeing `2` under `MIN` node `R` proves "
            "`R`'s value is `<= 2 < 3` regardless of `X` and `Y`, triggering an immediate beta-cutoff."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "question_text": (
            "In a Constraint Satisfaction Problem (`CSP`) solver, what is the difference between "
            "**Minimum Remaining Values (`MRV`)** and **Least Constraining Value (`LCV`)**?"
        ),
        "code_snippet": None,
        "option_a": "Both heuristics choose which variable to assign next",
        "option_b": "`MRV` succeeds-first on values; `LCV` fails-first on variables",
        "option_c": (
            "`MRV` is a **fail-first** variable-ordering heuristic (pick the unassigned variable "
            "with fewest legal values), whereas `LCV` is a **succeed-first** value-ordering heuristic "
            "(try the value ruling out the fewest choices in neighbors)"
        ),
        "option_d": "`AC-3` replaces both `MRV` and backtracking completely on NP-hard CSPs",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Every variable must eventually be assigned, so picking the most constrained variable "
            "(`MRV`) detects dead-ends early (*fail-first*); we only need *one* valid assignment, "
            "so trying the least constraining value (`LCV`) maximizes survival (*succeed-first*)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "question_text": (
            "In `A*` **graph search** (which maintains an `explored` / closed set without "
            "re-opening expanded states), why is **admissibility alone** insufficient and "
            "**consistency (monotonicity)** `h(n) <= c(n, a, n') + h(n')` required?"
        ),
        "code_snippet": "Consistency:  h(n) <= cost(n, a, n') + h(n')",
        "option_a": (
            "With an admissible but inconsistent heuristic, `A*` can expand a state `n'` first via "
            "a suboptimal `g(n')` path and permanently block a cheaper path discovered later unless "
            "closed nodes are re-opened; consistency guarantees `f` is non-decreasing so first expansion is optimal"
        ),
        "option_b": "Inconsistent heuristics always overestimate `h*(n)`",
        "option_c": "Consistency makes `A*` run in `O(V)` without a priority queue",
        "option_d": "Tree search also fails whenever `h` is admissible but inconsistent",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Consistency implies `f(n') = g(n) + c(n,a,n') + h(n') >= g(n) + h(n) = f(n)`, so "
            "whenever `A*` pops a state `s` for expansion, `g(s) = g*(s)` is already optimal."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come444-search-heuristics-games",
        "question_text": (
            "Under **ideal move ordering** (best moves examined first at every node) on a uniform "
            "game tree of branching factor `b` and depth `d`, Alpha-Beta pruning reduces leaf "
            "evaluations from Minimax's `O(b^d)` down to:"
        ),
        "code_snippet": "Minimax leaves = b^d   --->   Optimal Alpha-Beta leaves = ?",
        "option_a": "`O(b * d)`",
        "option_b": "`O(d log b)`",
        "option_c": "`O(b^(d / 4))`",
        "option_d": "`O(b^(d / 2))` (effectively **doubling** the searchable lookahead depth within the same time budget)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "With perfect move ordering, Alpha-Beta examines `b^(ceil(d/2)) + b^(floor(d/2)) - 1 = "
            "Theta(b^(d/2))` leaves — reducing effective branching factor from `b` to `sqrt(b)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 444 Unit 2: come444-knowledge-logic-planning (6 questions: A:1, B:2, C:1, D:2) ---
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "question_text": (
            "What does semantic entailment `KB |= alpha` mean for a logical knowledge base `KB` "
            "and query sentence `alpha`?"
        ),
        "code_snippet": "KB |= alpha",
        "option_a": "`alpha` is true in at least one model where `KB` is true",
        "option_b": "In **every** model (truth assignment / world) in which `KB` is true, `alpha` is also true",
        "option_c": "`alpha` can be derived in one step of Modus Ponens without negation",
        "option_d": "`KB` and `alpha` contain the exact same propositional symbols",
        "correct_option": AnswerOption.B,
        "explanation": (
            "By definition, `KB |= alpha` iff `Models(KB)` is a subset of `Models(alpha)` — every "
            "possible world satisfying `KB` also satisfies `alpha`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "question_text": (
            "In rule-based expert systems over definite Horn clauses, how do **forward chaining** "
            "and **backward chaining** differ?"
        ),
        "code_snippet": "Rule: HasFever(x) ^ HasRash(x) => SuspectMeasles(x)",
        "option_a": (
            "Forward chaining is **data-driven** (firing rules from known facts until reaching the "
            "goal or fixed point), whereas backward chaining is **goal-driven** (working backward "
            "from a query hypothesis to subgoals)"
        ),
        "option_b": "Forward chaining is goal-driven and backward chaining is data-driven",
        "option_c": "Backward chaining works on arbitrary non-Horn `3-SAT` clauses in linear time",
        "option_d": "Forward chaining requires Skolem functions even in propositional logic",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Data-driven forward chaining derives consequences from asserted observations (ideal "
            "for monitoring/event triggers), while goal-driven backward chaining (as in Prolog/MYCIN) "
            "only queries subgoals relevant to proving a specific diagnosis."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "question_text": (
            "To prove `KB |= alpha` by **propositional resolution refutation**, which formula is "
            "converted to Conjunctive Normal Form (`CNF`) and resolved until deriving the empty clause `{}`?"
        ),
        "code_snippet": "Resolution step:  (P v Q)  and  (~Q v R)  ==>  (P v R)",
        "option_a": "`KB ^ alpha`",
        "option_b": "`~KB ^ alpha`",
        "option_c": "`KB ^ ~alpha` (proving `KB ^ ~alpha` is unsatisfiable)",
        "option_d": "`KB => ~alpha`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`KB |= alpha` holds if and only if `KB ^ ~alpha` is **unsatisfiable** (proof by "
            "contradiction): negating `alpha`, converting `KB ^ ~alpha` to `CNF`, and deriving the "
            "empty clause `{}` proves entailment."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "question_text": (
            "Which First-Order Logic (`FOL`) sentence accurately expresses *'Every student takes "
            "at least one course'* (avoiding the classic `forall ... ^` error)?"
        ),
        "code_snippet": "Predicates: Student(x), Course(y), Takes(x, y)",
        "option_a": "`forall x (Student(x) ^ exists y (Course(y) => Takes(x, y)))`",
        "option_b": "`exists y forall x (Student(x) => (Course(y) ^ Takes(x, y)))`",
        "option_c": "`forall x exists y (Student(x) ^ Course(y) ^ Takes(x, y))`",
        "option_d": "`forall x (Student(x) => exists y (Course(y) ^ Takes(x, y)))`",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Universal quantification pairs with `=>` (`Student(x) => ...`), while existential "
            "quantification pairs with `^` (`exists y (Course(y) ^ Takes(x, y))`). Note that "
            "Option B swaps quantifiers ('there is ONE single course taken by every student'), and "
            "Option C falsely asserts everything in the universe is a student!"
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "question_text": (
            "During `FOL`-to-`CNF` conversion of `forall x exists y Loves(x, y)`, why must "
            "**Skolemization** replace `y` with a **Skolem function** `f(x)` (`Loves(x, f(x))`) "
            "rather than a single Skolem constant `C` (`Loves(x, C)`)?"
        ),
        "code_snippet": "forall x exists y Loves(x, y)   --->   forall x Loves(x, f(x))",
        "option_a": "Because FOL forbids constants with uppercase names",
        "option_b": (
            "Because `exists y` lies **inside the scope of `forall x`**, so the witness `y` may "
            "depend on `x`; replacing `y` with a constant `C` strengthens the claim to `exists y forall x Loves(x, y)`"
        ),
        "option_c": "Skolem functions are only needed when `exists y` appears before `forall x`",
        "option_d": "`Loves(x, C)` and `Loves(x, f(x))` are logically equivalent",
        "correct_option": AnswerOption.B,
        "explanation": (
            "'Everyone loves someone' allows each person `x` to love a different `f(x)`; using a "
            "constant `C` changes the meaning to 'Everyone loves the same individual `C`', which "
            "fails equisatisfiability."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come444-knowledge-logic-planning",
        "question_text": (
            "In FOL unification `UNIFY(P(x, f(y)), P(g(y), x))`, why must a sound unifier reject "
            "matching `x` with `g(y)` and `f(y)` simultaneously (via the **occurs check**)?"
        ),
        "code_snippet": "UNIFY( P(x, f(y)),  P(g(y), x) )",
        "option_a": "Because `P` is a binary predicate",
        "option_b": "Unification succeeds with `{x / g(y), y / g(y)}`",
        "option_c": "Because two distinct function symbols `f` and `g` can never appear in one atom",
        "option_d": (
            "Substituting `x = g(y)` into the second argument yields `UNIFY(f(y), g(y))` (clash) — "
            "and in cases like `UNIFY(x, f(x))`, the **occurs check** rejects infinite cyclic terms `f(f(f(...)))`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "First argument binds `x -> g(y)`, turning the second argument into `f(y)` vs `g(y)` "
            "(functor clash `f != g`), and whenever a variable `v` occurs inside term `t` (`v` vs `f(v)`), "
            "the occurs check prevents unsound infinite terms in finite Herbrand universes."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 444 Unit 3: come444-probabilistic-reasoning-ml (6 questions: A:2, B:1, C:1, D:2 -> total COME 444 = A:5, B:4, C:4, D:5) ---
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "question_text": (
            "A **Bayesian Network** has `5` Boolean variables formatted as `Burglary -> Alarm <- "
            "Earthquake`, `Alarm -> JohnCalls`, and `Alarm -> MaryCalls`. How many independent "
            "probability parameters do its Conditional Probability Tables (`CPTs`) store, compared "
            "with `2^5 - 1 = 31` in the full joint table?"
        ),
        "code_snippet": (
            "B -> A <- E\n"
            "     |---> J\n"
            "     +---> M"
        ),
        "option_a": "`1 + 1 + 4 + 2 + 2 = 10` independent parameters",
        "option_b": "`5` parameters (`1` per node)",
        "option_c": "`16` parameters",
        "option_d": "`31` parameters",
        "correct_option": AnswerOption.A,
        "explanation": (
            "A Boolean node with `k` Boolean parents needs `2^k` conditional probabilities: "
            "`B (2^0 = 1) + E (2^0 = 1) + A|B,E (2^2 = 4) + J|A (2^1 = 2) + M|A (2^1 = 2) = 10` "
            "parameters instead of `31`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "question_text": (
            "In a Markov Decision Process (`MDP`) with reward `R(s, a, s')` and discount factor "
            "`gamma in [0, 1)`, what happens to the optimal policy as `gamma -> 0` versus `gamma -> 1`?"
        ),
        "code_snippet": "G_t = R_{t+1} + gamma * R_{t+2} + gamma^2 * R_{t+3} + ...",
        "option_a": "`gamma -> 0` maximizes long-term horizon; `gamma -> 1` ignores future steps",
        "option_b": (
            "`gamma -> 0` makes the agent **myopic** (valuing only immediate one-step reward), "
            "whereas `gamma -> 1` weights farsighted future rewards heavily"
        ),
        "option_c": "`gamma = 0` causes infinite utility divergence",
        "option_d": "`gamma` controls transition randomness rather than reward horizon",
        "correct_option": AnswerOption.B,
        "explanation": (
            "At `gamma = 0`, `G_t = R_{t+1}` (purely greedy 1-step reward); as `gamma` approaches `1`, "
            "delayed downstream rewards retain almost full weight while `gamma < 1` bounds infinite sums."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "question_text": (
            "Consider one **Q-learning** update step with learning rate `alpha = 0.5`, discount "
            "`gamma = 0.8`, current `Q(s, a) = 4.0`, observed reward `r = 6.0`, and "
            "`max_{a'} Q(s', a') = 10.0`. What is the updated `Q(s, a)`?"
        ),
        "code_snippet": "Q(s, a) <- Q(s, a) + alpha * (r + gamma * max_a' Q(s', a') - Q(s, a))",
        "option_a": "`7.0`",
        "option_b": "`11.0`",
        "option_c": "`9.0` (`4.0 + 0.5 * (6.0 + 0.8 * 10.0 - 4.0) = 4.0 + 5.0`)",
        "option_d": "`14.0`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "The TD target is `6.0 + 0.8 * 10.0 = 14.0`; TD error is `14.0 - 4.0 = 10.0`; "
            "multiplying by `alpha = 0.5` adds `5.0`, updating `Q(s, a)` from `4.0` to `9.0`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "question_text": (
            "Why is tabular **Q-learning** classified as an **off-policy** reinforcement learning "
            "algorithm whereas **SARSA** is **on-policy**?"
        ),
        "code_snippet": (
            "Q-learning: target = r + gamma * max_a' Q(s', a')\n"
            "SARSA:      target = r + gamma * Q(s', a_next)   # where a_next ~ behavior policy"
        ),
        "option_a": (
            "Q-learning updates toward the greedy `max_{a'} Q(s', a')` optimal target policy "
            "regardless of which exploratory (`epsilon`-greedy) behavior policy chose actions, "
            "whereas SARSA backs up the actual action `a_next` taken by the behavior policy"
        ),
        "option_b": "Q-learning requires knowing the transition matrix `P(s' | s, a)` in advance",
        "option_c": "SARSA never explores and always sets `epsilon = 0`",
        "option_d": "Off-policy means learning offline without environment rewards",
        "correct_option": AnswerOption.A,
        "explanation": (
            "On the classic Cliff-Walking grid, exploratory `SARSA` learns a safer path away from "
            "the cliff (accounting for its own `epsilon` random slips), whereas off-policy `Q-learning` "
            "learns the optimal greedy cliff-edge value `Q*`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "question_text": (
            "In a Bayesian Network **collider (v-structure)** `Burglary -> Alarm <- Earthquake`, "
            "`Burglary` and `Earthquake` are marginally independent (`B _|_ E`). What happens when "
            "`Alarm = true` (or its descendant `JohnCalls = true`) is observed?"
        ),
        "code_snippet": "Burglary ---> Alarm <--- Earthquake",
        "option_a": "`Burglary` and `Earthquake` remain conditionally independent given `Alarm`",
        "option_b": "Observing `Alarm` blocks the path between `Burglary` and `Earthquake`",
        "option_c": "`d`-separation treats colliders identically to chains `X -> Y -> Z`",
        "option_d": (
            "Conditioning on collider `Alarm` (or any of its descendants) **activates** the path, "
            "making `Burglary` and `Earthquake` conditionally **dependent** (*explaining away*)"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Unlike chains and forks (where conditioning on the middle node blocks dependence), a "
            "v-structure `B -> A <- E` is blocked when unobserved and *unblocked* when `A` (or a "
            "descendant) is observed: learning an earthquake occurred *explains away* the alarm."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come444-probabilistic-reasoning-ml",
        "question_text": (
            "Why cannot a **single-layer Perceptron** (linear threshold unit `y = step(w . x + b)`) "
            "represent Boolean `XOR`, and what minimal architectural change resolves this?"
        ),
        "code_snippet": "XOR: (0,0)->0, (0,1)->1, (1,0)->1, (1,1)->0",
        "option_a": "Training for more epochs with smaller learning rate lets one Perceptron solve `XOR`",
        "option_b": "Replacing `step` with a monotonic `sigmoid` in a single neuron without hidden units solves `XOR`",
        "option_c": "`XOR` requires recurrent feedback connections",
        "option_d": (
            "A single neuron induces only one linear hyperplane `w . x + b = 0` (`XOR` is not "
            "linearly separable in `R^2`); adding at least **one hidden layer with nonlinear activations** (`MLP`) solves `XOR`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Minsky & Papert proved no single half-space separates `{(0,1), (1,0)}` from `{(0,0), "
            "(1,1)}`; even a 2-neuron nonlinear hidden layer (`NAND` + `OR` -> `AND`) separates `XOR` cleanly."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 404 Unit 1: come404-dfa-nfa-regular-languages (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "question_text": (
            "Which strings over alphabet `Sigma = {0, 1}` match the regular expression `(0 | 1)* 01`?"
        ),
        "code_snippet": "Regex: (0 | 1)* 01",
        "option_a": "All binary strings that **end with the suffix `01`**",
        "option_b": "Only the two-character string `\"01\"`",
        "option_c": "All binary strings that start with `01`",
        "option_d": "All binary strings with an equal number of `0`s and `1`s",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`(0 | 1)*` matches any prefix of zero or more `0`s and `1`s, followed mandatorily by "
            "`01`, recognizing every string in `{0, 1}*` ending in `01`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "question_text": (
            "How does an `NFA` (`Nondeterministic Finite Automaton`) compare in **language-"
            "recognition power** and **state count** to a `DFA`?"
        ),
        "code_snippet": None,
        "option_a": "`NFA`s recognize context-free languages like `{0^n 1^n}` that no `DFA` can recognize",
        "option_b": (
            "`NFA`s and `DFA`s recognize the **exact same class of regular languages**, though converting "
            "an `n`-state `NFA` via subset construction can require up to `2^n` `DFA` states in the worst case"
        ),
        "option_c": "Every `n`-state `NFA` converts to an `(n + 1)`-state `DFA`",
        "option_d": "`DFA`s recognize strictly more languages than `NFA`s",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Rabin-Scott subset construction simulates the set of active `NFA` states (`P(Q)`, "
            "size `2^n`), proving `NFA` = `DFA` = Regular Languages while demonstrating exponential "
            "conciseness (e.g., `k`-th symbol from end uses `k + 1` `NFA` states vs `2^k` `DFA` states)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "question_text": (
            "Which of the following languages over `{a, b}` is **NOT regular**?"
        ),
        "code_snippet": None,
        "option_a": "`L_1 = { w in {a, b}* | w contains an even number of a's }`",
        "option_b": "`L_2 = { a^n b^m | n >= 0, m >= 0 }` (`a* b*`)",
        "option_c": "`L_3 = { a^n b^n | n >= 0 }` (equal counts of `a`s followed by `b`s for unbounded `n`)",
        "option_d": "`L_4 = { a^n b^n | 0 <= n <= 100 }` (bounded `n <= 100`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Note the crucial distinction between `L_3` and `L_4`: every *finite* language (`L_4`) "
            "is regular, whereas unbounded `{a^n b^n | n >= 0}` requires unbounded counting memory "
            "impossible for a finite-state machine."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "question_text": (
            "The class of **regular languages** is closed under ALL of the following operations EXCEPT:"
        ),
        "code_snippet": None,
        "option_a": "Union (`L_1 union L_2`) and Concatenation (`L_1 . L_2`)",
        "option_b": "Complement (`Sigma* \\ L`) and Intersection (`L_1 intersect L_2`)",
        "option_c": "**Infinite** union `union_{k >= 0} { a^k b^k }` of regular singleton languages",
        "option_d": "Reversal (`L^R`) and Kleene star (`L*`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Regular languages are closed under finite union, concatenation, Kleene star, "
            "complement (flip `DFA` accept states), intersection (product `DFA`), and reversal, "
            "but NOT infinite unions — otherwise every language (a union of singletons `{w}`) would be regular!"
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "question_text": (
            "When proving `L = {0^n 1^n | n >= 0}` is non-regular via the **Pumping Lemma** "
            "(given pumping length `p`), why is choosing `s = 0^p 1^p` valid whereas choosing "
            "`s = 0^(p/2) 1^(p/2)` fails?"
        ),
        "code_snippet": "Pumping Lemma conditions on s = xyz:  (1) |xy| <= p,  (2) |y| >= 1,  (3) xy^i z in L for all i >= 0",
        "option_a": (
            "With `s = 0^p 1^p` (`|s| = 2p >= p`), condition `|xy| <= p` forces `y` to consist "
            "**purely of `0`s** (`y = 0^k`, `k >= 1`), so pumping to `x y^2 z = 0^(p+k) 1^p` "
            "escapes `L` for EVERY legal split `xyz`"
        ),
        "option_b": "`s = 0^(p/2) 1^(p/2)` fails only when `p` is odd",
        "option_c": "In the Pumping Lemma proof, you get to pick `x`, `y`, and `z` yourself",
        "option_d": "With `s = 0^p 1^p`, `y` always straddles the `01` boundary",
        "correct_option": AnswerOption.A,
        "explanation": (
            "In `s = 0^(p/2) 1^(p/2)`, the adversary can pick `y = 01` straddling the middle "
            "(WAIT: `0(01)^i 1` isn't in `0*1*`, or if `|s| < p` when `p=1` or if `s` allows a "
            "pumpable `y`); more importantly, `s = 0^p 1^p` pins the entire `xy` prefix (`|xy| <= p`) "
            "inside the leading `0^p` block, making `x y^2 z` cleanly impossible."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come404-dfa-nfa-regular-languages",
        "question_text": (
            "What is the **minimum number of states** in any `DFA` over `Sigma = {0, 1}` that "
            "accepts binary integers (read MSB-first, empty string rejected or value `0` accepted) "
            "whose value is divisible by `3` (`n mod 3 == 0`, treating empty string as value `0`)?"
        ),
        "code_snippet": "Value update on reading bit b in {0, 1}:  rem_next = (2 * rem + b) mod 3",
        "option_a": "`2` states",
        "option_b": "`4` states",
        "option_c": "`6` states",
        "option_d": "`3` states (`q_0`, `q_1`, `q_2` tracking `rem in {0, 1, 2}`, pairwise distinguishable by Myhill-Nerode)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Three states representing remainder `0`, `1`, `2` modulo `3` suffice (`delta(q_r, b) "
            "= q_{(2r + b) mod 3}`), and `q_0, q_1, q_2` are pairwise distinguishable (`epsilon` "
            "accepts `q_0`, `'1'` accepts `q_1` since `2*1+1=3`, `'01'` accepts `q_2`), proving `3` is minimal."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 404 Unit 2: come404-cfg-pda-parsing (6 questions: A:1, B:2, C:1, D:2) ---
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "question_text": (
            "Which rule shapes are permitted in strict **Chomsky Normal Form (`CNF`)** for a "
            "Context-Free Grammar (with start variable `S_0` never appearing on any RHS)?"
        ),
        "code_snippet": None,
        "option_a": "`A -> B C D` and `A -> a B`",
        "option_b": "`A -> B C` (two nonterminals), `A -> a` (one terminal), and optionally `S_0 -> epsilon`",
        "option_c": "Only right-linear rules `A -> a B` and `A -> a`",
        "option_d": "Arbitrary `epsilon`-productions `A -> epsilon` for every variable `A`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Chomsky Normal Form restricts every rule to `A -> B C` (`B, C != S_0`) or `A -> a` "
            "(plus `S_0 -> epsilon` if `epsilon in L`), ensuring binary parse trees of `2n - 1` "
            "derivation steps for any string of length `n >= 1`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "question_text": (
            "When is a Context-Free Grammar `G` formally defined as **ambiguous**?"
        ),
        "code_snippet": "E -> E + E | E * E | id     # string: id + id * id",
        "option_a": (
            "There exists at least one string `w in L(G)` that has **two or more distinct parse "
            "trees** (equivalently, two or more distinct leftmost derivations)"
        ),
        "option_b": "A single parse tree has both a leftmost derivation and a rightmost derivation",
        "option_c": "`G` contains recursive productions",
        "option_d": "`G` generates an infinite language",
        "correct_option": AnswerOption.A,
        "explanation": (
            "*Every* multi-branch parse tree has both a leftmost and a rightmost derivation — "
            "ambiguity specifically means a string `w` admits two *distinct parse trees* (two "
            "distinct leftmost derivations), as `id + id * id` does in `E -> E + E | E * E | id`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "question_text": (
            "Unlike `DFA` vs `NFA`, how do **Deterministic Pushdown Automata (`DPDA`)** compare in "
            "expressive power to **Nondeterministic Pushdown Automata (`NPDA`)**?"
        ),
        "code_snippet": "L_wwR = { w w^R | w in {0, 1}* }   (even-length unmarked palindromes)",
        "option_a": "`DPDA` and `NPDA` recognize the exact same class of Context-Free Languages",
        "option_b": "`DPDA` recognizes `{a^n b^n c^n}`, which `NPDA` cannot",
        "option_c": (
            "`NPDA` (= all `CFL`s) is **strictly more powerful** than `DPDA` (`DCFL`s): unmarked "
            "palindromes `{w w^R}` require nondeterministically guessing the midpoint and have no `DPDA`"
        ),
        "option_d": "`DPDA` recognizes only regular languages",
        "correct_option": AnswerOption.C,
        "explanation": (
            "With a center marker `{w c w^R}`, a `DPDA` switches from pushing to popping deterministically "
            "at `c`; without a marker (`{w w^R}`), only an `NPDA` can guess the midpoint, proving `DCFL` "
            "is a strict subset of `CFL`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "question_text": (
            "The class of **Context-Free Languages (`CFL`s)** is closed under union, concatenation, "
            "and Kleene star, **AND** intersection with a *regular* language, yet NOT closed under:"
        ),
        "code_snippet": (
            "L_1 = { a^i b^j c^k | i = j }   (CFL)\n"
            "L_2 = { a^i b^j c^k | j = k }   (CFL)"
        ),
        "option_a": "Union (`L_1 union L_2`)",
        "option_b": "Concatenation (`L_1 . L_2`)",
        "option_c": "Intersection with a regular language (`CFL intersect Regular`)",
        "option_d": "**General intersection** (`L_1 intersect L_2 = {a^n b^n c^n}`, not a `CFL`) and **complementation**",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Both `L_1` and `L_2` are easily generated by CFGs, yet `L_1 intersect L_2 = {a^n b^n c^n}` "
            "is a classic non-CFL; since `L_1 intersect L_2 = ~(~L_1 union ~L_2)` and CFLs are closed "
            "under union, CFLs cannot be closed under complementation either."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "question_text": (
            "Given a grammar `G` in Chomsky Normal Form (`|G|` rules) and an input string `w` of "
            "length `n >= 1`, what is the time complexity of the **Cocke-Younger-Kasami (`CYK`)** "
            "dynamic-programming membership algorithm?"
        ),
        "code_snippet": "table[i][j] = { A | A -> B C and B in table[i][k], C in table[k+1][j] }",
        "option_a": "`O(2^n)`",
        "option_b": "`O(|G| * n^3)` (`Theta(n^2)` substring cells `(i, j)`, each trying `O(n)` split points `k`)",
        "option_c": "`O(n)`",
        "option_d": "Undecidable for ambiguous CFGs",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Every `CFG` is decidable! `CYK` fills an upper-triangular `n x n` table of substrings "
            "`w[i..j]`, checking `j - i` split points `k` and binary rules `A -> B C`, running in "
            "`O(|G| * n^3)` even on ambiguous grammars."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come404-cfg-pda-parsing",
        "question_text": (
            "In the **Pumping Lemma for CFLs** (`s = u v x y z` with `|v x y| <= p` and `|v y| >= 1`) "
            "applied to `s = a^p b^p c^p`, why can NO choice of `v` and `y` preserve membership in "
            "`{a^n b^n c^n}` when pumped to `u v^2 x y^2 z`?"
        ),
        "code_snippet": "s = a^p b^p c^p,   |v x y| <= p,   |v y| >= 1",
        "option_a": "Because `|v y|` must always equal `p`",
        "option_b": "Because `v` and `y` must both sit entirely inside `a^p`",
        "option_c": "Because `{a^n b^n c^n}` is undecidable",
        "option_d": (
            "Since the window `v x y` has length `<= p` and `b^p` has length `p`, `v x y` can "
            "touch **at most two** of the three symbol blocks (`a`s/`b`s or `b`s/`c`s, never both "
            "`a` and `c` unless mixed out of order), so `u v^2 x y^2 z` increases 1 or 2 counts while leaving at least 1 symbol count at `p`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "A window of width `<= p` cannot span across all of `b^p` to reach both an `a` and a `c`; "
            "if `v` or `y` contains mixed symbols (`ab`), `v^2` breaks `a*b*c*` order, and otherwise "
            "at least one of `#a, #b, #c` stays `p` while another grows `> p`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 404 Unit 3: come404-turing-decidability-complexity (6 questions: A:2, B:1, C:1, D:2 -> total COME 404 = A:5, B:4, C:4, D:5) ---
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "question_text": (
            "What distinguishes a **decidable** (`recursive`) language `L` from a language that is "
            "merely **Turing-recognizable** (`recursively enumerable`, `RE`)?"
        ),
        "code_snippet": None,
        "option_a": (
            "A decider Turing Machine **halts on every input** (accepting `w in L` and rejecting "
            "`w not in L`), whereas a recognizer accepts `w in L` but may **loop forever** on `w not in L`"
        ),
        "option_b": "A decider uses a finite tape whereas a recognizer uses an infinite tape",
        "option_c": "Multi-tape Turing Machines decide strictly more languages than single-tape Turing Machines",
        "option_d": "`A_TM` (the Acceptance/Halting language) is neither decidable nor Turing-recognizable",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Universal simulation recognizes `A_TM = {<M, w> | M accepts w}` (`RE`), yet may loop "
            "forever when `M` loops on `w`; a decider must terminate in `q_accept` or `q_reject` "
            "on *every* `w in Sigma*`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "question_text": (
            "How does adding **multiple tapes** or **nondeterminism** to a standard single-tape "
            "Turing Machine affect the set of **decidable languages**?"
        ),
        "code_snippet": None,
        "option_a": "Multi-tape TMs decide the Halting Problem",
        "option_b": (
            "Neither changes decidability at all — every multi-tape TM (`O(t^2)` slowdown) and "
            "every nondeterministic TM (BFS tree simulation) can be simulated by a standard single-tape deterministic TM"
        ),
        "option_c": "Nondeterministic TMs decide `co-RE` languages that deterministic TMs cannot",
        "option_d": "Single-tape TMs recognize only Context-Sensitive Languages",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Robustness under multi-tape and nondeterministic variants (changing complexity bounds "
            "but *never* decidability/recognizability) underpins the **Church-Turing Thesis**."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "question_text": (
            "By Post's Complementation Theorem, a language `L` is **decidable** if and only if:"
        ),
        "code_snippet": "co-L = Sigma* \\ L",
        "option_a": "`L` is infinite",
        "option_b": "`L` is Turing-recognizable (`RE`)",
        "option_c": "**Both `L` and its complement `co-L`** are Turing-recognizable (`L in RE` and `co-L in RE`)",
        "option_d": "`co-L` is undecidable",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Dovetailing (interleaving one step of recognizer `M_1` for `L` with one step of "
            "recognizer `M_2` for `co-L`) is guaranteed to halt on every `w`, proving `R = RE intersect co-RE` "
            "(and hence `co-A_TM` is not even `RE`!)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "question_text": (
            "Which emptiness / equivalence problem IS **decidable**, and which is **undecidable**?"
        ),
        "code_snippet": (
            "E_DFA = { <D> | D is a DFA and L(D) = empty }\n"
            "E_CFG = { <G> | G is a CFG and L(G) = empty }\n"
            "EQ_CFG = { <G1, G2> | G1, G2 are CFGs and L(G1) = L(G2) }\n"
            "E_TM  = { <M> | M is a TM and L(M) = empty }"
        ),
        "option_a": (
            "`E_DFA` and `E_CFG` are **decidable** (graph reachability / productive-variable marking), "
            "whereas `EQ_CFG` and `E_TM` are **undecidable**"
        ),
        "option_b": "All four problems are undecidable",
        "option_c": "`E_TM` is decidable by running `M` on `epsilon` for 1,000 steps",
        "option_d": "`EQ_CFG` is decidable in `O(n^3)` via `CYK`, while `E_CFG` is undecidable",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`E_DFA` (BFS to accept states) and `E_CFG` (bottom-up marking of terminal-generating "
            "variables) are polynomial-time decidable, whereas `EQ_CFG` (via computation histories) "
            "and `E_TM` (Rice's theorem / reduction from `A_TM`) are undecidable."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "question_text": (
            "**Rice's Theorem** states that every nontrivial semantic property `P` of Turing-"
            "recognizable languages `L(M)` is undecidable. Which language below IS decidable "
            "**without violating Rice's Theorem**, and why?"
        ),
        "code_snippet": None,
        "option_a": "`{ <M> | L(M) is a regular language }`",
        "option_b": "`{ <M> | L(M) contains at least two strings }`",
        "option_c": "`{ <M> | L(M) = Sigma* }`",
        "option_d": (
            "`{ <M> | M has at most 50 states (or halts on epsilon within 100 steps) }` — because "
            "this is a **syntactic / step-bounded machine property** of `<M>`, NOT a semantic property of `L(M)`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Rice's Theorem applies ONLY to properties where `L(M_1) = L(M_2)` implies `<M_1> in P "
            "<=> <M_2> in P` (*semantic* properties like Options A–C, all undecidable); inspecting "
            "state count or simulating 100 steps on `epsilon` depends on machine implementation `<M>`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come404-turing-decidability-complexity",
        "question_text": (
            "Suppose `A <=_m B` (`A` is mapping-reducible to `B` via computable total function `f`). "
            "Which implication is ALWAYS valid, and which common converse is a fallacy?"
        ),
        "code_snippet": "w in A   <==>   f(w) in B",
        "option_a": "If `A` is decidable, then `B` must be decidable",
        "option_b": "If `B` is undecidable, then `A` must be undecidable",
        "option_c": "`A <=_m B` implies `B <=_m A`",
        "option_d": (
            "If `B` is decidable then `A` is decidable — contrapositively, **if `A` is undecidable "
            "(e.g. `A = A_TM`), then `B` MUST be undecidable** (whereas `B` undecidable tells us nothing if `A` is easy)"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "A decider `M_B` for `B` immediately decides `A` via `M_B(f(w))`; taking the "
            "contrapositive proves that reducing a known undecidable `A` (`A <=_m B`) forces `B` "
            "to be undecidable."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
