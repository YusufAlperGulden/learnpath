"""Expanded multi-disciplinary curriculum catalog for LearnPath.

Adds 12 DAG-connected topics, 84 curated resources (EN + TR across VIDEO, ARTICLE, EXERCISE),
and 72 detailed multiple-choice questions with snippets and explanations across:
  - Computer Networks Engineering (OSI/TCP-IP, Subnetting & Routing, TCP/UDP/DNS/TLS)
  - MATLAB & Numerical Computing (Matrices & Vectorization, 2D/3D Plotting, ODEs & Functions)
  - Introduction to Italian (Pronunciation & Greetings, Gender/Articles/Essere-Avere, Everyday Conversation)
  - SQL, Linux & Applied Cybersecurity (Relational SQL, Linux/Git CLI, Network & App Defense)
"""

from __future__ import annotations

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage

EXTRA_TOPICS_DATA: list[dict] = [
    # --- TRACK 2: COMPUTER NETWORKS ENGINEERING (7..9) ---
    {
        "slug": "net-osi-tcpip",
        "name": "Computer Networks: OSI & TCP/IP Architecture",
        "description": (
            "Layered protocol architectures (7-layer OSI vs TCP/IP), protocol data unit (PDU) "
            "encapsulation, Ethernet II frames, MAC learning switches, ARP resolution, and VLAN tagging."
        ),
        "display_order": 7,
        "prereqs": [],
    },
    {
        "slug": "net-ip-routing",
        "name": "Computer Networks: IPv4/IPv6 Subnetting & Routing",
        "description": (
            "CIDR prefix notation, VLSM subnet masks, broadcast/network address calculation, "
            "longest-prefix match forwarding, NAT/PAT, ICMP traceroute, OSPF link-state, and BGP routing."
        ),
        "display_order": 8,
        "prereqs": ["net-osi-tcpip"],
    },
    {
        "slug": "net-transport-security",
        "name": "Computer Networks: TCP/UDP, DNS & TLS Security",
        "description": (
            "TCP 3-way handshake, sequence/ACK numbers, flow vs congestion control (Slow Start, AIMD), "
            "UDP datagrams, recursive/authoritative DNS, HTTP/3 QUIC, TLS 1.3, and firewall ACLs."
        ),
        "display_order": 9,
        "prereqs": ["net-ip-routing"],
    },
    # --- TRACK 3: MATLAB & NUMERICAL COMPUTING (10..12) ---
    {
        "slug": "matlab-matrices",
        "name": "MATLAB: Arrays, Matrices & Vectorization",
        "description": (
            "1-based matrix indexing, colon slicing, logical masks, element-wise operators (.*, ./, .^) "
            "versus linear-algebraic multiplication (*), transpose (' vs .'), and backslash Ax = b solving."
        ),
        "display_order": 10,
        "prereqs": [],
    },
    {
        "slug": "matlab-plotting",
        "name": "MATLAB: 2D/3D Plotting & Signal Visualization",
        "description": (
            " Creating multi-panel figures with plot, tiledlayout, semilogx, meshgrid/surf 3D surfaces, "
            "contour maps, discrete Fourier transform (fft) frequency spectra, and figure annotations."
        ),
        "display_order": 11,
        "prereqs": ["matlab-matrices"],
    },
    {
        "slug": "matlab-numerical",
        "name": "MATLAB: Functions, Scripts & Numerical ODE Solvers",
        "description": (
            "Writing multi-output .m functions, anonymous @(t,y) handles, solving differential equations "
            "with ode45, root finding with fzero, curve fitting with polyfit, and numerical integration."
        ),
        "display_order": 12,
        "prereqs": ["matlab-matrices", "matlab-plotting"],
    },
    # --- TRACK 4: INTRODUCTION TO ITALIAN (13..15) ---
    {
        "slug": "italian-greetings",
        "name": "Introduction to Italian: Pronunciation & Greetings",
        "description": (
            "Italian phonetic rules (c/ch, g/gh, gli, gn, sc), formal Lei vs informal tu register, "
            "essential greetings (Buongiorno, Piacere), polite expressions, numbers 0–100, and introductions."
        ),
        "display_order": 13,
        "prereqs": [],
    },
    {
        "slug": "italian-grammar",
        "name": "Italian Grammar: Nouns, Articles & Essere/Avere",
        "description": (
            "Noun gender and plural formation (-o/-i, -a/-e, -e/-i), the seven definite articles "
            "(il, lo, l', la, i, gli, le), indefinite articles, and present-tense essere, avere, and -are verbs."
        ),
        "display_order": 14,
        "prereqs": ["italian-greetings"],
    },
    {
        "slug": "italian-conversation",
        "name": "Everyday Italian: Café, Travel & Present Verbs",
        "description": (
            "Ordering food and espresso in Italy (Vorrei..., Il conto), asking directions, telling time, "
            "idiomatic avere expressions, regular -ere/-ire (-isc-) verbs, and modal verbs (potere, volere, dovere)."
        ),
        "display_order": 15,
        "prereqs": ["italian-grammar"],
    },
    # --- TRACK 5: SQL, LINUX & APPLIED CYBERSECURITY (16..18) ---
    {
        "slug": "sql-relational",
        "name": "SQL & Relational Database Engineering",
        "description": (
            "Relational keys and normalization, INNER/LEFT JOINs, GROUP BY and HAVING clauses, "
            "NULL three-valued logic, window functions, composite B-tree indexes, and ACID transactions."
        ),
        "display_order": 16,
        "prereqs": [],
    },
    {
        "slug": "git-linux-cli",
        "name": "Linux Shell & Git Version Control Engineering",
        "description": (
            "POSIX file permissions (chmod), standard stream pipelines (stdin/stdout/stderr), "
            "process management, Git commit DAGs, feature branching, rebase vs --no-ff merge, and SSH keys."
        ),
        "display_order": 17,
        "prereqs": [],
    },
    {
        "slug": "cyber-network-defense",
        "name": "Applied Cybersecurity & Network Defense",
        "description": (
            "Memory-hard password hashing (Argon2id), symmetric AES-GCM vs asymmetric TLS key exchange, "
            "SQL injection & XSS/CSRF defenses, principle of least privilege, and SSH/firewall hardening."
        ),
        "display_order": 18,
        "prereqs": ["net-osi-tcpip", "git-linux-cli"],
    },
]


def _make_topic_resources(
    topic_slug: str,
    specs: list[tuple[str, str, ContentType, DifficultyLevel, SupportedLanguage, int]],
) -> list[dict]:
    out: list[dict] = []
    for idx, (title, desc, ctype, diff, lang, mins) in enumerate(specs, start=1):
        out.append(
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
        )
    return out


def build_extra_resources() -> list[dict]:
    """Builds 84 curated resources (7 per new topic: 5 EN + 2 TR across formats and levels)."""
    res: list[dict] = []

    # 7. net-osi-tcpip
    res.extend(
        _make_topic_resources(
            "net-osi-tcpip",
            [
                (
                    "OSI 7-Layer & TCP/IP Encapsulation Visual Walkthrough",
                    "Step-by-step packet animation tracing payload encapsulation from Application data to segments, IP packets, Ethernet frames, and physical bits.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Ethernet II Frames, MAC Learning Switches, and ARP Explained",
                    "Comprehensive engineering guide to 48-bit MAC addresses, switch CAM tables, broadcast domains, ARP request/reply frames, and Wireshark filters.",
                    ContentType.ARTICLE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    20,
                ),
                (
                    "Interactive Lab: Packet Header & PDU Layer Identification",
                    "Hands-on networking drills matching protocols (HTTP, TCP, IPv4, ICMP, ARP, 802.1Q VLAN) to their exact OSI and TCP/IP layers.",
                    ContentType.EXERCISE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    15,
                ),
                (
                    "802.1Q VLAN Trunking and Collision vs Broadcast Domains",
                    "Intermediate network engineering article comparing Layer-2 switch segmentation, trunk native VLANs, and Layer-3 router boundaries.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "Wireshark Hex Dump Dissection: Ethernet + ARP + IPv4",
                    "Advanced packet-capture exercise decoding EtherType `0x0800` vs `0x0806`, MTU fragmentation flags, and header checksums.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    25,
                ),
                (
                    "Bilgisayar Ağları: OSI 7 Katman ve TCP/IP Kapsülleme Rehberi",
                    "Uygulama katmanından fiziksel katmana veri kapsülleme (PDU), MAC adresleme, ARP protokolü ve anahtarlama mantığını anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    19,
                ),
                (
                    "Wireshark ile Ethernet Çerçevesi ve VLAN Etiketi İncelemesi",
                    "802.1Q VLAN etiketleme, yayın (broadcast) alanları ve ARP tablosu çözümleme alıştırmaları içeren Türkçe mühendislik makalesi.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    21,
                ),
            ],
        )
    )

    # 8. net-ip-routing
    res.extend(
        _make_topic_resources(
            "net-ip-routing",
            [
                (
                    "IPv4 CIDR Subnetting & Usable Host Math in 15 Minutes",
                    "Fast visual method for computing subnet masks, block sizes, network IDs, broadcast addresses, and `2^h - 2` usable hosts.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    16,
                ),
                (
                    "VLSM Subnet Design & Longest-Prefix Match Forwarding Tables",
                    "Detailed computer networks article walking through Variable-Length Subnet Masking and how routers resolve overlapping prefix entries.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "Practice Lab: CIDR `/24` to `/30` Subnetting & Routing Drills",
                    "Interactive subnetting workbench covering point-to-point `/30` links, NAT overload (PAT), and next-hop forwarding decisions.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    25,
                ),
                (
                    "OSPF Link-State Dijkstra vs BGP Inter-Domain Path Vector",
                    "Deep-dive video comparing intra-AS OSPF cost metrics (`10^8 / bandwidth`) against inter-AS BGP policy attributes (`AS_PATH`, `LOCAL_PREF`).",
                    ContentType.VIDEO,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    28,
                ),
                (
                    "IPv6 Addressing, SLAAC, and Dual-Stack Routing Architecture",
                    "Engineering guide to 128-bit IPv6 compression rules, link-local `fe80::/10` addresses, ICMPv6 Neighbor Discovery, and `/64` prefixes.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "IPv4 Alt Ağlara Bölme (CIDR ve VLSM) Pratik Çözüm Teknikleri",
                    "CIDR önek hesaplama, ağ ve yayın adresi bulma ile en uzun önek eşleşmesi (longest-prefix match) kurallarını anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    20,
                ),
                (
                    "OSPF ve BGP Yönlendirme Protokolleri Karşılaştırma Alıştırmaları",
                    "İç ağ (IGP) Dijkstra en kısa yol hesaplaması ve otonom sistemler arası BGP rota seçimi üzerine Türkçe interaktif uygulama.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    23,
                ),
            ],
        )
    )

    # 9. net-transport-security
    res.extend(
        _make_topic_resources(
            "net-transport-security",
            [
                (
                    "TCP 3-Way Handshake, Sequence Numbers, and Reliable Delivery",
                    "Animated walkthrough of `SYN`, `SYN-ACK`, `ACK`, cumulative acknowledgments, retransmission timers, and `FIN`/`RST` teardown.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "TCP vs UDP, Port Multiplexing, and DNS Resolution Hierarchy",
                    "Clear engineering guide contrasting connection-oriented TCP streams with low-latency UDP datagrams across DNS, VoIP, and HTTP/3 QUIC.",
                    ContentType.ARTICLE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    19,
                ),
                (
                    "TCP Congestion Control Lab: Slow Start, `ssthresh`, and AIMD",
                    "Interactive numerical exercises tracing `cwnd` growth, triple-duplicate ACK fast recovery, timeout drops, and `min(cwnd, rwnd)` limits.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    26,
                ),
                (
                    "TLS 1.3 Handshake, X.509 Certificates, and Stateful Firewalls",
                    "Advanced security article detailing 1-RTT ECDHE ephemeral key exchange, forward secrecy, SNI, and 5-tuple firewall ACL rule ordering.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "DNS Record Diagnostics (`dig`, `A`, `CNAME`, `MX`) & Socket Lab",
                    "Hands-on troubleshooting exercises inspecting authoritative DNS responses, TTL caching, and `ss -tulnp` socket states.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    20,
                ),
                (
                    "TCP Üçlü El Sıkışma, Akış ve Tıkanıklık Kontrolü (AIMD)",
                    "TCP sıra numaraları, pencere boyutu (`rwnd`, `cwnd`), UDP farkları ve DNS çözümleme adımlarını anlatan Türkçe ders videosu.",
                    ContentType.VIDEO,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    22,
                ),
                (
                    "TLS 1.3 Şifreleme ve Güvenlik Duvarı (ACL) Kural Tasarımı",
                    "Modern HTTPS/TLS el sıkışması ve port bazlı güvenlik duvarı erişim listesi kurallarını kapsayan Türkçe rehber.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.TR,
                    20,
                ),
            ],
        )
    )

    # 10. matlab-matrices
    res.extend(
        _make_topic_resources(
            "matlab-matrices",
            [
                (
                    "MATLAB Onramp Companion: Vectors, Matrices, and 1-Based Indexing",
                    "Beginner video introducing MATLAB workspace arrays, semicolon output suppression, `linspace`, `zeros`/`eye`, and `A(row, col)` slicing.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    17,
                ),
                (
                    "Matrix Multiplication (`*`) vs Element-Wise Operations (`.*`, `.^`)",
                    "Essential MATLAB guide explaining inner-dimension compatibility, dot operators for vectorized signal math, and `' ` vs `.'` transpose.",
                    ContentType.ARTICLE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    15,
                ),
                (
                    "Interactive Drills: MATLAB Slicing, Logical Indexing & `A \\ b`",
                    "Practice exercises rewriting slow `for` loops into vectorized expressions, boolean mask filtering `x(x > 0)`, and solving linear systems.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "Implicit Expansion (Broadcasting), `reshape`, and Matrix Conditioning",
                    "Intermediate numerical linear algebra article covering `det`, `rank`, `cond(A)`, eigenvalues `eig(A)`, and avoiding `inv(A)*b`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "MATLAB Matrix Manipulation & Linear System Benchmark Lab",
                    "Hands-on coding challenges testing submatrix extraction `A(2:end, 1:2:end)`, `repmat`, and LU/QR backslash solvers.",
                    ContentType.EXERCISE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "MATLAB Giriş: Matris Tanımlama, İndeksleme ve Nokta Operatörleri",
                    "MATLAB ortamında vektör ve matris oluşturma, `1` tabanlı indeksleme, `.*` nokta çarpımı ve `A\\b` doğrusal denklem çözümünü anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    18,
                ),
                (
                    "MATLAB Vektörizasyon ve Mantıksal İndeksleme Alıştırmaları",
                    "Döngü kullanmadan hızlı matris filtreleme ve doğrusal cebir işlemleri üzerine Türkçe uygulamalı çalışma.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    20,
                ),
            ],
        )
    )

    # 11. matlab-plotting
    res.extend(
        _make_topic_resources(
            "matlab-plotting",
            [
                (
                    "MATLAB 2D Scientific Plotting: `plot`, `hold on`, and `tiledlayout`",
                    "Visual tutorial on line styles, markers, `xlabel`/`ylabel`/`legend`, `grid on`, logarithmic axes, and modern `tiledlayout` multi-plots.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    16,
                ),
                (
                    "3D Surface Visualization with `meshgrid`, `surf`, and `contourf`",
                    "Step-by-step MATLAB article demonstrating how `meshgrid(x, y)` builds 2D coordinate matrices for 3D surfaces, colormaps, and contour plots.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    20,
                ),
                (
                    "Signal Processing Visualization Lab: Time Domain & `fft` Spectra",
                    "Interactive MATLAB exercises sampling noisy sinusoids, computing single-sided `abs(fft(x))/N` magnitude spectra, and plotting frequency in Hz.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    26,
                ),
                (
                    "Publication-Quality Figures, Handle Graphics (`gca`/`gcf`), and Export",
                    "Guide to customizing font sizes, LaTeX axis interpreters, error bars, and high-DPI vector PDF export via `exportgraphics`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "MATLAB Plot Debugging & Coordinate Grid Practice",
                    "Hands-on drills diagnosing dimension mismatches in `plot(t, y)` and `surf(X, Y, Z)`.",
                    ContentType.EXERCISE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    15,
                ),
                (
                    "MATLAB ile 2B ve 3B Grafik Çizimi (`plot`, `tiledlayout`, `surf`)",
                    "Mühendislik verilerini 2B çizgi, logaritmik eksen ve `meshgrid` tabanlı 3B yüzey grafikleriyle görselleştirmeyi anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    19,
                ),
                (
                    "MATLAB `fft` Frekans Spektrumu ve Sinyal Görselleştirme Rehberi",
                    "Zaman bölgesi sinyallerinin Fourier dönüşümü ile frekans ekseninde çizdirilmesi üzerine Türkçe makale.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    21,
                ),
            ],
        )
    )

    # 12. matlab-numerical
    res.extend(
        _make_topic_resources(
            "matlab-numerical",
            [
                (
                    "Writing Modular MATLAB Functions, Local Scope, and `@(x)` Handles",
                    "Clear video walkthrough comparing MATLAB scripts vs `.m` functions with multiple outputs `[val, idx] = myfun(x)` and anonymous function handles.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Solving Ordinary Differential Equations in MATLAB with `ode45`",
                    "Engineering tutorial showing how to convert second-order ODEs (mass-spring-damper, RLC circuits) into first-order state vectors for `ode45`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    25,
                ),
                (
                    "Numerical Methods Lab: `fzero`, `integral`, and `polyfit`",
                    "Hands-on MATLAB problem set finding nonlinear roots, numerically integrating non-elementary functions, and fitting least-squares polynomials.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "Stiff vs Non-Stiff ODE Solvers (`ode15s` vs `ode45`) & Event Detection",
                    "Advanced numerical simulation guide analyzing adaptive Runge-Kutta step sizing, relative/absolute tolerances (`odeset`), and stiff dynamics.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    23,
                ),
                (
                    "State-Space Simulation Challenge: Damped Pendulum in MATLAB",
                    " Guided exercise implementing `@(t, y) [y(2); -b*y(2) - k*sin(y(1))]` and verifying energy decay.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    27,
                ),
                (
                    "MATLAB Fonksiyonlar, `@(x)` İfadeleri ve `ode45` ile Diferansiyel Denklemler",
                    "İkinci mertebe mühendislik diferansiyel denklemlerini durum uzayına dönüştürüp `ode45` ile çözmeyi anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    22,
                ),
                (
                    "MATLAB Sayısal Yöntemler: `fzero`, `polyfit` ve `integral` Uygulamaları",
                    "Kök bulma, eğri uydurma ve sayısal integral hesaplama alıştırmaları içeren Türkçe pratik seti.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    20,
                ),
            ],
        )
    )

    # 13. italian-greetings
    res.extend(
        _make_topic_resources(
            "italian-greetings",
            [
                (
                    "Italian Pronunciation Masterclass: `C`, `G`, `GLI`, `GN`, and `SC`",
                    "Beginner audio-visual lesson demystifying Italian phonetic rules (`ciao` vs `chiesa`, `gelato` vs `spaghetti`, `famiglia`, `gnocchi`, `pesce`).",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    15,
                ),
                (
                    "Essential Italian Greetings, Polite Phrases, and `Tu` vs `Lei`",
                    "Structured guide to `Buongiorno`, `Buonasera`, `Arrivederci`, `Per favore`, `Grazie / Prego`, and choosing informal `tu` vs formal `Lei`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    14,
                ),
                (
                    "Interactive Practice: Self-Introductions & Italian Numbers 0–100",
                    "Dialogue drills practicing `Mi chiamo...`, `Di dove sei?`, `Sono di...`, `Piacere!`, and counting from `zero` to `cento`.",
                    ContentType.EXERCISE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Formal vs Informal Register in Italian Universities and Workplaces",
                    "Intermediate cultural & linguistic article explaining titles (`Dottore`, `Professoressa`), `Come sta?` vs `Come stai?`, and `Le presento...`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    16,
                ),
                (
                    "Listening & Spelling Drill: Double Consonants (`Doppie`) in Italian",
                    "Practice distinguishing minimal pairs such as `pala` vs `palla`, `nono` vs `nonno`, and `casa` vs `cassa`.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    15,
                ),
                (
                    "İtalyancaya Giriş: Telaffuz Kuralları, Selamlaşma ve Tanışma",
                    "İtalyanca okunuş kuralları (`c/ch`, `g/gh`, `gli`, `gn`), resmi `Lei` ve samimi `tu` kullanımı ile temel selamlaşma kalıplarını anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    17,
                ),
                (
                    "İtalyanca Sayılar (0–100) ve Günlük Nezaket İfadeleri Alıştırması",
                    "`Grazie`, `Prego`, `Mi scusi`, `Piacere` ve sayılar üzerine Türkçe açıklamalı interaktif pratik.",
                    ContentType.EXERCISE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    16,
                ),
            ],
        )
    )

    # 14. italian-grammar
    res.extend(
        _make_topic_resources(
            "italian-grammar",
            [
                (
                    "Mastering the 7 Italian Definite Articles (`il, lo, l', la, i, gli, le`)",
                    "Visual grammar video showing exactly when masculine nouns take `lo`/`gli` (`s` + consonant, `z`, `ps`, `gn`) versus `il`/`i` and `l'`.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Italian Noun Gender, Plurals (`-o/-i`, `-a/-e`, `-e/-i`), and Adjectives",
                    "Clear reference guide with examples (`il libro -> i libri`, `la pizza -> le pizze`, `lo studente -> gli studenti`) and adjective agreement.",
                    ContentType.ARTICLE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    17,
                ),
                (
                    "Conjugation Drills: `Essere` (To Be), `Avere` (To Have) & `-are` Verbs",
                    "Interactive grammar exercises practicing `sono, sei, è, siamo, siete, sono`, `ho, hai, ha, abbiamo, avete, hanno`, and regular `-are` verbs.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    20,
                ),
                (
                    "Idiomatic `Avere` Expressions & Articulated Prepositions (`del, nel, al`)",
                    "Intermediate guide explaining why Italians say `Ho fame`, `Ho vent'anni`, and `Ho bisogno di...`, plus combining `in + il -> nel`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    21,
                ),
                (
                    "Challenge Quiz: Irregular Nouns & Preposition-Article Contractions",
                    "Advanced drills testing invariable nouns (`il caffè -> i caffè`, `la città -> le città`) and `su + lo -> sullo`.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    19,
                ),
                (
                    "İtalyanca Dilbilgisi: İsimlerde Tekil/Çoğul, Artikeller ve `Essere`/`Avere`",
                    "`il, lo, la, l', i, gli, le` artikellerinin seçimi, isim-sıfat uyumu ve `essere`/`avere` şimdiki zaman çekimlerini anlatan Türkçe ders.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    20,
                ),
                (
                    "İtalyanca `-are` Grubu Fiiller ve `Avere` Kalıpları Pratiği",
                    "`parlare`, `studiare`, `abitare` çekimleri ve `avere fame / sete / caldo` deyimleri üzerine Türkçe alıştırmalar.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    18,
                ),
            ],
        )
    )

    # 15. italian-conversation
    res.extend(
        _make_topic_resources(
            "italian-conversation",
            [
                (
                    "At an Italian Bar & Trattoria: Ordering Coffee and Meals Naturally",
                    "Real-life dialogue video covering `Un caffè, per favore`, `Vorrei...`, `Prendo...`, `Acqua naturale o frizzante?`, and `Il conto, per favore`.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    16,
                ),
                (
                    "Asking Directions, Train Travel, and Telling Time in Italian",
                    "Practical travel article teaching `Dov'è la stazione?`, `Giri a destra / a sinistra`, `Sempre dritto`, `A che ora parte il treno?`, and `Sono le...`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Present-Tense Practice: `-ere`, `-ire` (`-isc-`), and Modal Verbs",
                    "Interactive verb & dialogue drills on `prendere`, `vedere`, `partire`, `capire` (`capisco`), `preferire`, `potere`, `volere`, and `dovere`.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "Daily Routines with Italian Reflexive Verbs (`svegliarsi`, `alzarsi`)",
                    "Intermediate conversation guide showing reflexive pronoun placement (`mi alzo alle sette`, `ci vediamo domani`) across everyday scenarios.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    20,
                ),
                (
                    "Role-Play Challenge: Navigating Rome, Tickets & Restaurant Reservations",
                    "Scenario-based exercises completing multi-turn Italian dialogues with polite conditional `Vorrei prenotare un tavolo per due`.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    21,
                ),
                (
                    "Günlük İtalyanca Konuşma: Kafede Sipariş, Yön Sorma ve Saatler",
                    "İtalya'da kahve ve yemek siparişi (`Vorrei...`), tren istasyonunda bilet alma ve saat sorma diyaloglarını içeren Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    18,
                ),
                (
                    "İtalyanca `-ere` / `-ire` Fiilleri ve `Potere / Volere / Dovere` Alıştırmaları",
                    "Günlük diyaloglarda modal fiiller ve `-isc-` eki alan fiiller üzerine Türkçe açıklamalı pratik.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    19,
                ),
            ],
        )
    )

    # 16. sql-relational
    res.extend(
        _make_topic_resources(
            "sql-relational",
            [
                (
                    "Relational Schemas, Primary/Foreign Keys, and `SELECT` Foundations",
                    "Beginner SQL video explaining tables, composite keys, `WHERE` filtering, `ORDER BY`, `LIMIT`, and `NULL`-safe `IS NULL` predicates.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    17,
                ),
                (
                    "Visualizing `INNER JOIN`, `LEFT JOIN`, and `GROUP BY` / `HAVING`",
                    "Clear SQL engineering article illustrating join cardinality, why `WHERE` runs before aggregation while `HAVING` filters groups, and `COALESCE`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    21,
                ),
                (
                    "Interactive SQL Query Lab: Joins, Aggregations & Subqueries",
                    "Hands-on relational query exercises finding top-performing records, unmatched left-join rows, and `COUNT(col)` vs `COUNT(*)`.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "Window Functions (`OVER`, `PARTITION BY`), B-Tree Indexes & ACID",
                    "Advanced database engineering guide covering `ROW_NUMBER()`, leftmost-prefix composite indexing, `EXPLAIN ANALYZE`, and transaction isolation.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    26,
                ),
                (
                    "Database Performance & Concurrency Lab: Indexes and Deadlocks",
                    "Advanced exercises diagnosing full table scans and race conditions under concurrent `READ COMMITTED` transactions.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    23,
                ),
                (
                    "SQL ve İlişkisel Veritabanı Mühendisliği: `JOIN` ve `GROUP BY` Rehberi",
                    "Birincil/yabancı anahtarlar, `INNER` ve `LEFT JOIN` farkları ile `GROUP BY` / `HAVING` sorgularını anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    19,
                ),
                (
                    "İleri SQL: Pencere Fonksiyonları (`OVER`) ve B-Tree İndeksleme",
                    "Sorgu optimizasyonu, bileşik indeks sırası ve ACID işlemleri üzerine Türkçe mühendislik makalesi.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.TR,
                    22,
                ),
            ],
        )
    )

    # 17. git-linux-cli
    res.extend(
        _make_topic_resources(
            "git-linux-cli",
            [
                (
                    "Linux Command Line Essentials: Navigation, Streams, and `chmod`",
                    "Practical video walkthrough covering filesystem paths, `rwx` octal permissions (`chmod 755`, `600`), pipes `|`, and `>` vs `2>&1` redirection.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    18,
                ),
                (
                    "Git Under the Hood: Commits, Branches, `--no-ff` Merge, and Rebase",
                    "Illustrated developer guide explaining Git's content-addressable commit DAG, `HEAD`, three-way merges, conflict resolution, and `git reflog`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "Hands-On Shell & Git Lab: Pipelines, `grep`, and Branch Workflows",
                    "Interactive CLI exercises combining `find`, `grep`, process inspection, staging hunks, and recovering detached `HEAD` commits.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "Linux Processes, Signals (`SIGTERM` vs `SIGKILL`), and `systemd`",
                    "Advanced systems article covering PIDs, exit codes (`$?`), `set -euo pipefail` defensive shell scripting, and service journals.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    20,
                ),
                (
                    "Git History Surgery & Team Release Hygiene Lab",
                    "Practice resolving divergent branches, `git bisect` bug hunting, and SSH commit verification.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    21,
                ),
                (
                    "Linux Terminal Temelleri: Dosya İzinleri (`chmod`) ve Pipe Akışları",
                    "Linux dizin yapısı, izin bitleri, `grep` filtreleme ve standart çıktı/hata yönlendirmelerini anlatan Türkçe eğitim videosu.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.TR,
                    18,
                ),
                (
                    "Git Versiyon Kontrolü: Dallanma (`branch`), `merge` ve `rebase` Pratiği",
                    "Ekip projelerinde çakışma çözümü ve temiz Git geçmişi yönetimi üzerine Türkçe interaktif alıştırma.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    20,
                ),
            ],
        )
    )

    # 18. cyber-network-defense
    res.extend(
        _make_topic_resources(
            "cyber-network-defense",
            [
                (
                    "Modern Password Storage: Why Salted Argon2id Replaces Raw SHA-256",
                    "Security engineering video demonstrating rainbow tables, GPU brute-force attacks, per-user cryptographic salts, and memory-hard Argon2id.",
                    ContentType.VIDEO,
                    DifficultyLevel.BEGINNER,
                    SupportedLanguage.EN,
                    16,
                ),
                (
                    "OWASP Top Web Defenses: Preventing SQL Injection, XSS, and CSRF",
                    "Actionable application security guide comparing parameterized SQL binds, context-aware output encoding, `Content-Security-Policy`, and CSRF tokens.",
                    ContentType.ARTICLE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    23,
                ),
                (
                    "Interactive AppSec Lab: Spot the Vulnerability & Patch the Code",
                    "Hands-on security drills identifying SQLi string concatenation, missing RBAC object-ownership checks (IDOR), and insecure JWT handling.",
                    ContentType.EXERCISE,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.EN,
                    25,
                ),
                (
                    "Applied Cryptography & Linux/SSH Network Hardening",
                    "Advanced guide contrasting authenticated encryption (`AES-256-GCM`) with `Ed25519` signatures, SSH `PasswordAuthentication no`, and `ufw`/`nftables`.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    24,
                ),
                (
                    "Incident Triage Lab: Analyzing Auth Logs & Brute-Force Mitigation",
                    "Practical defense challenge correlating HTTP/SSH logs, rate-limiting strategies, and least-privilege service accounts.",
                    ContentType.EXERCISE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.EN,
                    22,
                ),
                (
                    "Uygulamalı Siber Güvenlik: Argon2 Parola Özeti, SQLi ve XSS Savunması",
                    "Modern web uygulamalarında parola güvenliği, parametreli sorgular, XSS ve CSRF koruma mekanizmalarını anlatan Türkçe video.",
                    ContentType.VIDEO,
                    DifficultyLevel.INTERMEDIATE,
                    SupportedLanguage.TR,
                    21,
                ),
                (
                    "Ağ ve Sunucu Sıkılaştırma: SSH Anahtar Doğrulama ve Güvenlik Duvarı",
                    "Linux sunucularda en az yetki ilkesi, SSH yapılandırması ve şifreleme temelleri üzerine Türkçe makale.",
                    ContentType.ARTICLE,
                    DifficultyLevel.ADVANCED,
                    SupportedLanguage.TR,
                    20,
                ),
            ],
        )
    )

    return res


EXTRA_QUESTIONS_DATA: list[dict] = [
    # =========================================================================
    # 7. COMPUTER NETWORKS: OSI & TCP/IP ARCHITECTURE (6 questions)
    # =========================================================================
    {
        "topic_slug": "net-osi-tcpip",
        "question_text": "During encapsulation down the OSI stack, what is the correct top-to-bottom order of Protocol Data Units (PDUs) from Layer 4 to Layer 1?",
        "code_snippet": "Application Data -> [Layer 4] -> [Layer 3] -> [Layer 2] -> [Layer 1]",
        "option_a": "Packet -> Segment -> Frame -> Bits",
        "option_b": "Segment (or Datagram) -> Packet -> Frame -> Bits",
        "option_c": "Frame -> Packet -> Segment -> Bits",
        "option_d": "Segment -> Frame -> Packet -> Symbols",
        "correct_option": AnswerOption.B,
        "explanation": "Transport (L4) encapsulates application data into TCP Segments or UDP Datagrams, Network (L3) wraps them into IP Packets, Data Link (L2) adds header/FCS trailer to form Frames, and Physical (L1) transmits raw Bits.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "net-osi-tcpip",
        "question_text": "What is the exact purpose of the Address Resolution Protocol (`ARP`) on a local IPv4 Ethernet LAN?",
        "code_snippet": "Who has 192.168.10.1? Tell 192.168.10.42  (Broadcast FF:FF:FF:FF:FF:FF)",
        "option_a": "Resolving a human-readable domain name like `example.com` to an IPv4 address",
        "option_b": "Mapping a known local IPv4 address to its corresponding 48-bit Layer-2 MAC address",
        "option_c": "Assigning a dynamic IP address lease to a newly booted host",
        "option_d": "Encrypting Ethernet frames between a host and its default gateway",
        "correct_option": AnswerOption.B,
        "explanation": "ARP dynamically discovers the 48-bit Data Link MAC address associated with a known IPv4 address within the same broadcast domain so an Ethernet frame can be addressed.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "net-osi-tcpip",
        "question_text": "A Layer-2 Ethernet switch with an empty MAC address table receives a unicast frame from `AA:AA:AA:00:00:01` on port `Gi0/1` destined for `BB:BB:BB:00:00:09`. What does the switch do?",
        "code_snippet": "Ingress Port: Gi0/1\nSrc MAC: AA:AA:AA:00:00:01\nDst MAC: BB:BB:BB:00:00:09 (not in CAM table)",
        "option_a": "Drops the frame immediately and sends an ICMP Destination Unreachable message",
        "option_b": "Records `AA:AA:AA:00:00:01` on `Gi0/1` and floods the frame out all other active ports in the same VLAN",
        "option_c": "Records `BB:BB:BB:00:00:09` on `Gi0/1` and forwards the frame only to the default gateway",
        "option_d": "Rewrites the source MAC address to the switch's own MAC address before forwarding",
        "correct_option": AnswerOption.B,
        "explanation": "Switches learn source MAC addresses on ingress (`AA:AA:AA:00:00:01 -> Gi0/1`) and flood unknown unicast frames out every other port in that VLAN without modifying Layer-2 MAC addresses.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "net-osi-tcpip",
        "question_text": "When an IPv4 packet travels from Host A across three Layer-3 routers to Host B, which addresses change at every router hop and which remain end-to-end (assuming no NAT)?",
        "code_snippet": "Host A -> Router 1 -> Router 2 -> Router 3 -> Host B",
        "option_a": "Source/Destination IP addresses change at every hop; MAC addresses stay constant",
        "option_b": "Layer-2 Source/Destination MAC addresses are rewritten at each hop; Source/Destination IP addresses stay constant (while IP TTL decrements)",
        "option_c": "Both IP and MAC addresses remain unchanged across all router hops",
        "option_d": "Only the TCP destination port changes at each router hop",
        "correct_option": AnswerOption.B,
        "explanation": "Each router decapsulates the incoming Layer-2 frame, decrements the IPv4 TTL (recomputing the IP header checksum), and re-encapsulates the packet in a new Layer-2 frame with the next-hop's MAC address.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "net-osi-tcpip",
        "question_text": "How many bytes does an IEEE `802.1Q` VLAN tag add to an Ethernet frame header, and why must the switch recompute the trailing FCS (`CRC-32`)?",
        "code_snippet": "[Dst MAC 6B][Src MAC 6B][802.1Q Tag ?B][EtherType 2B][Payload][FCS 4B]",
        "option_a": "2 bytes; FCS covers only the VLAN ID",
        "option_b": "4 bytes (`TPID 0x8100` + `PCP/DEI/12-bit VID`); inserting the tag alters the frame bytes protected by the CRC-32 FCS",
        "option_c": "8 bytes; switches encrypt the payload on trunk links",
        "option_d": "12 bytes; one byte per VLAN supported",
        "correct_option": AnswerOption.B,
        "explanation": "An 802.1Q tag is 4 bytes (2-byte Tag Protocol Identifier `0x8100` plus 3-bit priority, 1-bit DEI, and 12-bit VLAN ID `0..4095`). Because the frame header changed, the 4-byte CRC-32 Frame Check Sequence must be recalculated.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "net-osi-tcpip",
        "question_text": "A 24-port Layer-2 switch has 12 ports in `VLAN 10` and 12 ports in `VLAN 20` (with no Layer-3 router connected), all operating in full-duplex mode. How many broadcast domains exist?",
        "code_snippet": "Ports 1-12  : access VLAN 10\nPorts 13-24 : access VLAN 20",
        "option_a": "1 broadcast domain",
        "option_b": "2 broadcast domains (one for `VLAN 10` and one for `VLAN 20`)",
        "option_c": "24 broadcast domains",
        "option_d": "0 broadcast domains because full-duplex eliminates broadcasts",
        "correct_option": AnswerOption.B,
        "explanation": "Each VLAN forms an isolated Layer-2 broadcast domain, so `VLAN 10` and `VLAN 20` create 2 separate broadcast domains (while full-duplex eliminates half-duplex collisions on each link).",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 8. COMPUTER NETWORKS: IPv4/IPv6 SUBNETTING & ROUTING (6 questions)
    # =========================================================================
    {
        "topic_slug": "net-ip-routing",
        "question_text": "How many usable IPv4 host addresses exist in a `/26` subnet (`255.255.255.192`)?",
        "code_snippet": "Subnet: 10.20.30.0/26\nHost bits h = 32 - 26 = 6",
        "option_a": "64",
        "option_b": "62",
        "option_c": "30",
        "option_d": "126",
        "correct_option": AnswerOption.B,
        "explanation": "With `32 - 26 = 6` host bits, total addresses are `2^6 = 64`. Subtracting the network address (`10.20.30.0`) and directed broadcast address (`10.20.30.63`) leaves `64 - 2 = 62` usable hosts.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "net-ip-routing",
        "question_text": "What are the network address and broadcast address for host `192.168.10.130/25`?",
        "code_snippet": "IP: 192.168.10.130\nMask: /25 (255.255.255.128)",
        "option_a": "Network `192.168.10.0`, Broadcast `192.168.10.255`",
        "option_b": "Network `192.168.10.128`, Broadcast `192.168.10.255`",
        "option_c": "Network `192.168.10.128`, Broadcast `192.168.10.191`",
        "option_d": "Network `192.168.10.129`, Broadcast `192.168.10.254`",
        "correct_option": AnswerOption.B,
        "explanation": "A `/25` mask splits the fourth octet into two blocks of 128 (`0..127` and `128..255`). Because `130` falls in the second block, the network ID is `.128` and the broadcast address is `.255`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "net-ip-routing",
        "question_text": "A router inspects a packet destined for `10.1.2.65` against the four routing table entries below. Which next-hop interface is selected?",
        "code_snippet": "0.0.0.0/0       via eth0 (metric 1)\n10.0.0.0/8      via eth1 (metric 5)\n10.1.2.0/24     via eth2 (metric 20)\n10.1.2.64/26    via eth3 (metric 100)",
        "option_a": "`eth0` because it has the lowest metric (`1`)",
        "option_b": "`eth2` because `/24` is standard class C",
        "option_c": "`eth3` because `10.1.2.64/26` (`10.1.2.64–127`) is the longest matching prefix",
        "option_d": "`eth1` because `/8` matches first from top to bottom",
        "correct_option": AnswerOption.C,
        "explanation": "IP forwarding always applies Longest-Prefix Match BEFORE comparing administrative distance or metrics. `10.1.2.65` matches `/0`, `/8`, `/24`, and `/26` (`64..127`), so the `/26` route via `eth3` wins.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "net-ip-routing",
        "question_text": "How does `traceroute` discover each intermediate Layer-3 router along a path to a destination?",
        "code_snippet": "Probe 1: TTL=1  -> Router 1 replies ICMP Time Exceeded\nProbe 2: TTL=2  -> Router 2 replies ICMP Time Exceeded",
        "option_a": "By sending ARP broadcasts across the Internet",
        "option_b": "By sending probes with incrementally increasing IP `TTL` (`1, 2, 3, ...`) and recording `ICMP Time Exceeded` replies from each hop",
        "option_c": "By downloading the global BGP routing table via SNMP",
        "option_d": "By embedding a list of all router MAC addresses inside the TCP payload",
        "correct_option": AnswerOption.B,
        "explanation": "When the `k`-th router decrements a probe's `TTL` to `0`, it discards the packet and returns an `ICMP Time Exceeded` (Type 11, Code 0) message whose source IP reveals that hop.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "net-ip-routing",
        "question_text": "Which statement accurately contrasts `OSPF` and `BGP` in Internet routing?",
        "code_snippet": "Intra-AS (IGP): OSPF\nInter-AS (EGP): BGP-4",
        "option_a": "OSPF is a distance-vector EGP using hop count; BGP is a link-state IGP using Dijkstra",
        "option_b": "OSPF is an intra-AS link-state IGP running Dijkstra over bandwidth cost; BGP is an inter-AS path-vector protocol routing by policy and `AS_PATH`",
        "option_c": "Both OSPF and BGP operate at Layer 2 using MAC addresses",
        "option_d": "BGP floods full link-state topology databases to every router on the Internet every 10 seconds",
        "correct_option": AnswerOption.B,
        "explanation": "OSPF floods Link-State Advertisements within an Autonomous System so routers compute shortest-cost trees via Dijkstra, whereas BGP exchanges reachability and `AS_PATH` vectors across Autonomous Systems driven by business/routing policy.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "net-ip-routing",
        "question_text": "Which compressed representation of the IPv6 address `2001:0db8:0000:0000:0050:0000:0000:0001` is valid under RFC 5952?",
        "code_snippet": "Full IPv6: 2001:0db8:0000:0000:0050:0000:0000:0001",
        "option_a": "`2001:db8::50::1`",
        "option_b": "`2001:db8::50:0:0:1`",
        "option_c": "`2001:db8:0:0:5:0:0:1`",
        "option_d": "`2001:0db8::50:1`",
        "correct_option": AnswerOption.B,
        "explanation": "Leading zeros in each hextet are dropped (`0db8 -> db8`, `0050 -> 50`, trailing zero in `50` must NEVER be dropped!), and `::` may appear AT MOST ONCE in an IPv6 address to avoid ambiguity (`2001:db8::50:0:0:1`).",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 9. COMPUTER NETWORKS: TCP/UDP, DNS & TLS SECURITY (6 questions)
    # =========================================================================
    {
        "topic_slug": "net-transport-security",
        "question_text": "During a TCP 3-way handshake, Client sends `SYN (Seq = 1000)` and Server replies `SYN-ACK (Seq = 5000, Ack = 1001)`. What values are in the Client's third handshake segment (`ACK`)?",
        "code_snippet": "1. Client -> Server : SYN, Seq=1000\n2. Server -> Client : SYN-ACK, Seq=5000, Ack=1001\n3. Client -> Server : ACK, Seq=?, Ack=?",
        "option_a": "`Seq = 1000, Ack = 5000`",
        "option_b": "`Seq = 1001, Ack = 5001`",
        "option_c": "`Seq = 5001, Ack = 1001`",
        "option_d": "`Seq = 1002, Ack = 5002`",
        "correct_option": AnswerOption.B,
        "explanation": "Each `SYN` flag consumes 1 sequence number. After the server acknowledges `1001` and sends `Seq = 5000`, the client sends `Seq = 1001` and acknowledges the server's `SYN` with `Ack = 5000 + 1 = 5001`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "net-transport-security",
        "question_text": "Why do real-time DNS lookups and HTTP/3 (`QUIC`) build over `UDP` rather than `TCP`?",
        "code_snippet": "DNS (port 53/UDP), QUIC / HTTP/3 (port 443/UDP)",
        "option_a": "UDP automatically guarantees in-order retransmission in kernel hardware",
        "option_b": "UDP avoids mandatory TCP 3-way handshake latency and stream-wide head-of-line blocking",
        "option_c": "UDP datagrams can be routed without IP addresses",
        "option_d": "TCP does not support port numbers above 1024",
        "correct_option": AnswerOption.B,
        "explanation": "UDP is connectionless with an 8-byte header, avoiding TCP's handshake RTT for single-packet DNS queries and allowing QUIC to multiplex independent streams in user space without TCP head-of-line blocking.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "net-transport-security",
        "question_text": "A TCP sender has Congestion Window `cwnd = 24 KB` and receives a Receiver Advertised Window `rwnd = 16 KB` from the peer. What is the maximum unacknowledged data allowed in flight?",
        "code_snippet": "cwnd = 24 KB (network congestion estimate)\nrwnd = 16 KB (receiver buffer space)",
        "option_a": "`40 KB` (`cwnd + rwnd`)",
        "option_b": "`24 KB` (`max(cwnd, rwnd)`)",
        "option_c": "`16 KB` (`min(cwnd, rwnd)`)",
        "option_d": "`8 KB` (`cwnd - rwnd`)",
        "correct_option": AnswerOption.C,
        "explanation": "TCP simultaneously respects receiver buffer capacity (flow control, `rwnd`) and network path capacity (congestion control, `cwnd`), capping bytes in flight at `min(cwnd, rwnd) = 16 KB`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "net-transport-security",
        "question_text": "Which DNS record type maps a hostname directly to a 128-bit IPv6 address?",
        "code_snippet": "api.learnpath.example.org.  300  IN  ?  2001:db8::42",
        "option_a": "`A`",
        "option_b": "`AAAA`",
        "option_c": "`CNAME`",
        "option_d": "`PTR`",
        "correct_option": AnswerOption.B,
        "explanation": "An `A` record maps a name to a 32-bit IPv4 address, whereas an `AAAA` ('quad-A') record maps a name to a 128-bit (4 x 32-bit) IPv6 address.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "net-transport-security",
        "question_text": "In classic TCP Reno congestion control, how does the sender react differently to **3 duplicate ACKs** versus a **retransmission timeout (RTO)**?",
        "code_snippet": "Current cwnd = 32 MSS\nEvent A: 3 duplicate ACKs\nEvent B: Retransmission Timeout",
        "option_a": "Both events reset `cwnd` to `1 MSS`",
        "option_b": "3 dup ACKs halves `cwnd` (`16 MSS`, Fast Recovery); a timeout sets `ssthresh = 16 MSS` and resets `cwnd = 1 MSS` (Slow Start)",
        "option_c": "3 dup ACKs doubles `cwnd`; a timeout halves `cwnd`",
        "option_d": "TCP closes the socket immediately on a retransmission timeout",
        "correct_option": AnswerOption.B,
        "explanation": "Triple duplicate ACKs prove later segments are still arriving, triggering multiplicative decrease (`cwnd = cwnd / 2`) and Fast Recovery; an RTO signals severe congestion, resetting `cwnd` to `1 MSS`.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "net-transport-security",
        "question_text": "What security property did TLS 1.3 make mandatory by removing static RSA key transport in favor of ephemeral Diffie-Hellman (`ECDHE`)?",
        "code_snippet": "TLS 1.3 Cipher Suite: TLS_AES_256_GCM_SHA384 + X25519 (ECDHE)",
        "option_a": "Forward Secrecy (compromise of the server's long-term private key later cannot decrypt past recorded sessions)",
        "option_b": "Compression of HTTP headers before encryption",
        "option_c": "Elimination of X.509 server certificates",
        "option_d": "3-RTT handshake negotiation",
        "correct_option": AnswerOption.A,
        "explanation": "With ephemeral `ECDHE`, each TLS 1.3 session derives symmetric keys from single-use Diffie-Hellman secrets that are discarded after the session, guaranteeing Forward Secrecy in a 1-RTT handshake.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 10. MATLAB: ARRAYS, MATRICES & VECTORIZATION (6 questions)
    # =========================================================================
    {
        "topic_slug": "matlab-matrices",
        "question_text": "What is stored in `y` after running the following MATLAB expression?",
        "code_snippet": "% MATLAB\nx = 2:3:11;\ny = x(2);",
        "option_a": "`2`",
        "option_b": "`3`",
        "option_c": "`5`",
        "option_d": "`8`",
        "correct_option": AnswerOption.C,
        "explanation": "In MATLAB, `2:3:11` generates `[2, 5, 8, 11]` (`start:step:stop`), and MATLAB uses **1-based indexing**, so `x(1)` is `2` and `x(2)` is `5`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "matlab-matrices",
        "question_text": "Given row vectors `a = [1, 2, 3]` and `b = [4, 5, 6]` in MATLAB, why does `a * b` throw an error while `a .* b` returns `[4, 10, 18]`?",
        "code_snippet": "% MATLAB\na = [1, 2, 3];   % 1x3\nb = [4, 5, 6];   % 1x3\nc = a .* b;",
        "option_a": "`*` performs integer division in MATLAB",
        "option_b": "`*` is matrix multiplication (requiring inner dimensions to match, e.g. `1x3 * 3x1`), whereas `.*` performs element-by-element multiplication",
        "option_c": "`*` only works on complex numbers",
        "option_d": "`.*` computes the cross product of 3D vectors",
        "correct_option": AnswerOption.B,
        "explanation": "In MATLAB, `*` is linear-algebraic matrix multiplication (`1x3` cannot multiply `1x3` because `3 != 1`), whereas the dot operator `.*` multiplies corresponding elements (`[1*4, 2*5, 3*6]`).",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "matlab-matrices",
        "question_text": "What submatrix `S` is extracted by `A(2:3, [1, 3])` in MATLAB?",
        "code_snippet": "% MATLAB\nA = [10 20 30;\n     40 50 60;\n     70 80 90];\nS = A(2:3, [1, 3]);",
        "option_a": "`[40 60; 70 90]`",
        "option_b": "`[10 30; 40 60]`",
        "option_c": "`[50 60; 80 90]`",
        "option_d": "`[40 70; 60 90]`",
        "correct_option": AnswerOption.A,
        "explanation": "`2:3` selects rows 2 and 3 (`[40 50 60; 70 80 90]`), and `[1, 3]` selects columns 1 and 3, producing `[40 60; 70 90]`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "matlab-matrices",
        "question_text": "What is the recommended idiomatic MATLAB expression to solve a nonsingular linear system $Ax = b$ accurately and efficiently?",
        "code_snippet": "% Solve A * x = b for column vector x\nA = [4 1; 2 3];\nb = [9; 7];",
        "option_a": "`x = b / A`",
        "option_b": "`x = A \\ b`",
        "option_c": "`x = inv(A) .* b`",
        "option_d": "`x = det(A) * b`",
        "correct_option": AnswerOption.B,
        "explanation": "MATLAB's backslash operator `x = A \\ b` (`mldivide`) uses Gaussian elimination / LU / Cholesky factorization directly and is both faster and numerically more accurate than computing `inv(A) * b`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "matlab-matrices",
        "question_text": "For a complex vector `z = [1 + 2i, 3 - 4i]` in MATLAB, what is the difference between `z'` and `z.'`?",
        "code_snippet": "% MATLAB\nz = [1 + 2i, 3 - 4i];\nu = z';\nv = z.';",
        "option_a": "They are identical in all cases",
        "option_b": "`z'` computes the complex-conjugate (Hermitian) transpose `[1 - 2i; 3 + 4i]`, whereas `z.'` computes the non-conjugate transpose `[1 + 2i; 3 - 4i]`",
        "option_c": "`z.'` conjugates the imaginary part while `z'` does not",
        "option_d": "`z'` returns a row vector while `z.'` returns a scalar norm",
        "correct_option": AnswerOption.B,
        "explanation": "In MATLAB, `'` (`ctranspose`) takes the Hermitian conjugate transpose, negating imaginary parts, whereas `.'` (`transpose`) rearranges dimensions without conjugating complex entries.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "matlab-matrices",
        "question_text": "What column vector does logical indexing `v(v > 3)` return on a `2x2` matrix `v = [1, 5; 4, 2]` in MATLAB?",
        "code_snippet": "% MATLAB (column-major memory layout)\nv = [1, 5;\n     4, 2];\nr = v(v > 3);",
        "option_a": "`[5; 4]`",
        "option_b": "`[4; 5]`",
        "option_c": "`[0, 5; 4, 0]`",
        "option_d": "`[1; 2]`",
        "correct_option": AnswerOption.B,
        "explanation": "MATLAB stores 2D matrices in **column-major** order (`[1; 4; 5; 2]`). Scanning column 1 (`1, 4`) then column 2 (`5, 2`) for elements `> 3` yields `[4; 5]`.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 11. MATLAB: 2D/3D PLOTTING & SIGNAL VISUALIZATION (6 questions)
    # =========================================================================
    {
        "topic_slug": "matlab-plotting",
        "question_text": "In MATLAB, what happens if you call `plot(x, y2)` after `plot(x, y1)` WITHOUT calling `hold on` first?",
        "code_snippet": "% MATLAB\nx = linspace(0, 2*pi, 100);\nplot(x, sin(x));\nplot(x, cos(x));",
        "option_a": "Both `sin(x)` and `cos(x)` appear overlaid on the same axes",
        "option_b": "The second `plot` replaces the existing axes contents, leaving only `cos(x)` visible",
        "option_c": "MATLAB opens a 3D surface window automatically",
        "option_d": "MATLAB throws a figure lock error",
        "correct_option": AnswerOption.B,
        "explanation": "By default (`NextPlot = 'replace'`), calling `plot` clears the current curve. Issuing `hold on` retains existing curves so multiple series can be overlaid on the same axes.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "matlab-plotting",
        "question_text": "Which MATLAB line specification plots red dashed lines with circular data markers?",
        "code_snippet": "% MATLAB\nplot(t, v, '???');",
        "option_a": "`'r--o'`",
        "option_b": "`'b:s'`",
        "option_c": "`'g-*'`",
        "option_d": "`'k.x'`",
        "correct_option": AnswerOption.A,
        "explanation": "In MATLAB's LineSpec syntax, `'r'` sets color red, `'--'` selects a dashed line style, and `'o'` places circle markers at each data point.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "matlab-plotting",
        "question_text": "Why is `[X, Y] = meshgrid(x, y)` used before calling `surf(X, Y, Z)` in MATLAB?",
        "code_snippet": "% MATLAB\nx = -2:0.5:2;       % 1x9\ny = -1:0.5:1;       % 1x5\n[X, Y] = meshgrid(x, y);\nZ = exp(-(X.^2 + Y.^2));\nsurf(X, Y, Z);",
        "option_a": "To sort `x` and `y` in descending order",
        "option_b": "To expand 1D vectors `x` (`1x9`) and `y` (`1x5`) into `5x9` 2D coordinate matrices so `Z(i,j)` can be evaluated at every `(x_j, y_i)` grid point",
        "option_c": "To convert Cartesian coordinates into polar coordinates",
        "option_d": "To compute the surface normal vectors in hardware",
        "correct_option": AnswerOption.B,
        "explanation": "`meshgrid(x, y)` replicates `x` across `length(y)` rows and `y` across `length(x)` columns (`5x9` matrices), allowing vectorized evaluation of `Z` over the entire 2D domain for `surf` or `contour`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "matlab-plotting",
        "question_text": "Which modern MATLAB layout function replaces legacy `subplot` with configurable spacing and shared labels?",
        "code_snippet": "% MATLAB R2019b+\nt = tiledlayout(2, 1, 'TileSpacing', 'compact');\nnexttile; plot(x, y1);\nnexttile; plot(x, y2);",
        "option_a": "`gridplot` / `panel`",
        "option_b": "`tiledlayout` paired with `nexttile`",
        "option_c": "`meshgrid` paired with `view(2)`",
        "option_d": "`figure_split`",
        "correct_option": AnswerOption.B,
        "explanation": "`tiledlayout(rows, cols)` and `nexttile` are MathWorks' modern replacement for `subplot`, offering compact padding, shared `title(t, ...)`/`xlabel(t, ...)`, and spanning tiles.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "matlab-plotting",
        "question_text": "A real-valued signal `x` of length `N = 1000` is sampled at `Fs = 500 Hz`. When plotting `Y = fft(x)`, what frequency corresponds to the Nyquist limit?",
        "code_snippet": "% MATLAB\nFs = 500;       % Sampling rate (Hz)\nN = 1000;       % Samples\nY = fft(x);",
        "option_a": "`1000 Hz`",
        "option_b": "`500 Hz`",
        "option_c": "`250 Hz` (`Fs / 2`)",
        "option_d": "`0.5 Hz` (`Fs / N`)",
        "correct_option": AnswerOption.C,
        "explanation": "By the Nyquist-Shannon sampling theorem, a signal sampled at `Fs = 500 Hz` unambiguously represents frequencies up to `Fs / 2 = 250 Hz` (with bin spacing `df = Fs / N = 0.5 Hz`).",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "matlab-plotting",
        "question_text": "Which plotting function displays magnitude Bode-style data with a logarithmic horizontal frequency axis and linear vertical decibel axis?",
        "code_snippet": "% Frequency f spans 10^0 to 10^5 Hz; gain_dB is in dB",
        "option_a": "`loglog(f, gain_dB)`",
        "option_b": "`semilogx(f, gain_dB)`",
        "option_c": "`semilogy(f, gain_dB)`",
        "option_d": "`polarplot(f, gain_dB)`",
        "correct_option": AnswerOption.B,
        "explanation": "Because decibels (`20*log10(|H|)`) are already logarithmic, Bode magnitude plots use a base-10 logarithmic x-axis for frequency and a linear y-axis via `semilogx(f, gain_dB)`.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 12. MATLAB: FUNCTIONS, SCRIPTS & NUMERICAL ODE SOLVERS (6 questions)
    # =========================================================================
    {
        "topic_slug": "matlab-numerical",
        "question_text": "What is stored in `[a, b]` when calling the MATLAB function below as `[a, b] = stats_pair([2, 6, 10])`?",
        "code_snippet": "% File: stats_pair.m\nfunction [m, span] = stats_pair(v)\n    m = mean(v);\n    span = max(v) - min(v);\nend",
        "option_a": "`a = 6, b = 8`",
        "option_b": "`a = 18, b = 10`",
        "option_c": "`a = 6, b = 10`",
        "option_d": "Error because MATLAB functions can only return one output",
        "correct_option": AnswerOption.A,
        "explanation": "`mean([2, 6, 10])` is `18 / 3 = 6`, and `max(v) - min(v)` is `10 - 2 = 8`. Calling `[a, b] = stats_pair(...)` captures both declared outputs.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "matlab-numerical",
        "question_text": "Which syntax defines an anonymous MATLAB function handle `f` for $f(x) = x^2 - 5$ and finds its root near `x0 = 2`?",
        "code_snippet": "% Find x near 2 where x^2 - 5 = 0",
        "option_a": "`f = lambda x: x.^2 - 5; root = fzero(f, 2);`",
        "option_b": "`f = @(x) x.^2 - 5; root = fzero(f, 2);`",
        "option_c": "`f = def(x) x^2 - 5; root = roots(f, 2);`",
        "option_d": "`f = &(x) x^2 - 5; root = ode45(f, 2);`",
        "correct_option": AnswerOption.B,
        "explanation": "MATLAB defines anonymous function handles with `@(arg) expr`, and `fzero(f, 2)` converges to the nonlinear root $\\sqrt{5} \\approx 2.2361$ near initial guess `2`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "matlab-numerical",
        "question_text": "To solve the second-order ODE $y'' + 3y' + 2y = 0$ with `ode45`, we define state vector $z = [y;\\; y']$. What column vector must `odefun(t, z)` return?",
        "code_snippet": "% Let z(1) = y, z(2) = y'\n% y'' = -3*y' - 2*y",
        "option_a": "`[z(2); -3*z(2) - 2*z(1)]`",
        "option_b": "`[z(1), -3*z(2) - 2*z(1)]` (a row vector)",
        "option_c": "`[-2*z(1); -3*z(2)]`",
        "option_d": "`z(2) - 3*z(2) - 2*z(1)`",
        "correct_option": AnswerOption.A,
        "explanation": "`ode45` requires `dzdt` as a **column vector** (`;`): `dz(1)/dt = y' = z(2)` and `dz(2)/dt = y'' = -3*z(2) - 2*z(1)`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "matlab-numerical",
        "question_text": "What does `p = polyfit(x, y, 1)` return in MATLAB?",
        "code_snippet": "% MATLAB\nx = [0, 1, 2, 3];\ny = [1, 3, 5, 7];\np = polyfit(x, y, 1);",
        "option_a": "Coefficients `[1, 2]` in ascending powers (`p(1) + p(2)*x`)",
        "option_b": "Coefficients `[2, 1]` in descending powers (`2*x + 1`) minimizing squared error",
        "option_c": "The interpolated values at `x`",
        "option_d": "The correlation coefficient `R^2`",
        "correct_option": AnswerOption.B,
        "explanation": "MATLAB represents polynomials in **descending** powers of `x`: `p(1)*x + p(2)`. For `y = 2x + 1`, `polyfit(x, y, 1)` returns `[2, 1]`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "matlab-numerical",
        "question_text": "When solving a chemically reacting or multi-timescale **stiff** ODE system where `ode45` takes millions of tiny steps, which MATLAB solver is designed specifically for stiff equations?",
        "code_snippet": "% Rapidly decaying mode (-1000*y1) coupled with slow mode (-0.1*y2)",
        "option_a": "`ode23`",
        "option_b": "`ode15s`",
        "option_c": "`fsolve`",
        "option_d": "`trapz`",
        "correct_option": AnswerOption.B,
        "explanation": "`ode45` and `ode23` are explicit Runge-Kutta methods whose stability region shrinks on stiff eigenvalues; `ode15s` uses implicit numerical differentiation formulas (NDF/BDF) suited for stiff ODEs.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "matlab-numerical",
        "question_text": "Why must the integrand passed to MATLAB's adaptive quadrature function `q = integral(fun, 0, 1)` use element-wise operators like `x .* exp(-x.^2)`?",
        "code_snippet": "% MATLAB\nq = integral(@(x) x .* exp(-x.^2), 0, 1);",
        "option_a": "`integral` evaluates `fun(x)` on arrays of quadrature nodes simultaneously rather than one scalar at a time",
        "option_b": "`integral` requires symbolic toolbox variables",
        "option_c": "Scalar operators are deprecated in `.m` files",
        "option_d": "`exp` only accepts row vectors when preceded by `.*`",
        "correct_option": AnswerOption.A,
        "explanation": "`integral` passes vectors of Gauss-Kronrod quadrature abscissas `x` into `fun` for vectorized evaluation, so `x * exp(-x^2)` fails with a matrix dimension error unless `.*` and `.^` are used.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 13. INTRODUCTION TO ITALIAN: PRONUNCIATION & GREETINGS (6 questions)
    # =========================================================================
    {
        "topic_slug": "italian-greetings",
        "question_text": "How is the consonant cluster `ch` pronounced in the Italian word `chiave` (key) or `bruschetta`?",
        "code_snippet": "chiave  •  che  •  bruschetta  •  amichi (X) -> amici / amiche",
        "option_a": "Like `'ch'` in English *cheese* (`/tʃ/`)",
        "option_b": "Like a hard `'k'` in English *key* (`/k/`)",
        "option_c": "Like `'sh'` in English *shoe* (`/ʃ/`)",
        "option_d": "Silent, like `'h'` in `ho`",
        "correct_option": AnswerOption.B,
        "explanation": "Before `e` or `i`, plain `c` is soft (`/tʃ/`, as in `ciao`, `cena`), while adding `h` (`che`, `chi`) keeps the hard `/k/` sound (`chiave` = *KYAH-veh*, `bruschetta` = *broo-SKET-tah*).",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "italian-greetings",
        "question_text": "You meet your university professor in Milan at 10:00 AM. Which greeting and pronoun register is polite and natural?",
        "code_snippet": "10:00 AM — Meeting Professoressa Rossi for the first time",
        "option_a": "`Ciao! Come stai tu?`",
        "option_b": "`Buongiorno, Professoressa! Come sta?` (formal `Lei` register)",
        "option_c": "`Buonanotte, Professoressa!`",
        "option_d": "`Prego, arrivederci!`",
        "correct_option": AnswerOption.B,
        "explanation": "`Buongiorno` is used in the morning/early afternoon, and addressing a professor uses the formal third-person singular `Lei` register (`Come sta?`), whereas `Ciao` and `Come stai?` (`tu`) are informal.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "italian-greetings",
        "question_text": "When someone thanks you in Italian with `Grazie mille!`, what is the standard polite reply meaning *'You're welcome'*?",
        "code_snippet": "— Grazie mille per l'aiuto!\n— _________!",
        "option_a": "`Prego!` (or `Di niente!`)",
        "option_b": "`Scusa!`",
        "option_c": "`Permesso!`",
        "option_d": "`Magari!`",
        "correct_option": AnswerOption.A,
        "explanation": "`Prego!` is the universal Italian response to `Grazie` ('You're welcome', and also used in shops/restaurants to mean 'Go ahead / How may I help you?').",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "italian-greetings",
        "question_text": "How do you write the number **48** in Italian?",
        "code_snippet": "40 = quaranta\n8  = otto (starts with a vowel)",
        "option_a": "`quarantaotto`",
        "option_b": "`quarantotto` (dropping the final vowel of `quaranta` before `otto`)",
        "option_c": "`quattrodieciotto`",
        "option_d": "`ottantaquattro`",
        "correct_option": AnswerOption.B,
        "explanation": "In Italian compound numbers, tens (`venti`, `trenta`, `quaranta`, ...) drop their final vowel before `uno` (`1`) and `otto` (`8`), giving `quarantotto` (`48`) and `quarantuno` (`41`).",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "italian-greetings",
        "question_text": "Which Italian word contains the palatal `/ɲ/` sound (like Spanish `ñ` in *señor* or `'ny'` in *canyon*)?",
        "code_snippet": "Compare: famiglia  •  gnocchi  •  scienza  •  ghiaccio",
        "option_a": "`famiglia` (`gli` -> `/ʎ/`)",
        "option_b": "`gnocchi` / `bagno` (`gn` -> `/ɲ/`)",
        "option_c": "`ghiaccio` (`gh` -> `/g/`)",
        "option_d": "`scienza` (`sci` -> `/ʃ/`)",
        "correct_option": AnswerOption.B,
        "explanation": "In Italian, `gn` (`gnocchi`, `bagno`, `lavagna`) represents `/ɲ/`, while `gli` (`famiglia`) is `/ʎ/`, `gh` (`ghiaccio`) is hard `/g/`, and `sc` before `e/i` (`scienza`, `pesce`) is `/ʃ/`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "italian-greetings",
        "question_text": "Why do `Buonasera` and `Buonanotte` NOT mean the same thing in Italian conversation?",
        "code_snippet": "8:30 PM — Arriving at a friend's dinner party",
        "option_a": "`Buonasera` is a greeting ('Good evening') used on arrival; `Buonanotte` is said ONLY when parting for bed/sleep",
        "option_b": "`Buonanotte` is used from 5:00 PM onward when entering shops",
        "option_c": "`Buonasera` is strictly plural",
        "option_d": "They are completely interchangeable greetings",
        "correct_option": AnswerOption.A,
        "explanation": "Arriving at 8:30 PM requires `Buonasera!` ('Good evening'). `Buonanotte` ('Good night') is strictly a farewell when going to sleep or leaving late at night.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 14. ITALIAN GRAMMAR: NOUNS, ARTICLES & ESSERE/AVERE (6 questions)
    # =========================================================================
    {
        "topic_slug": "italian-grammar",
        "question_text": "Which definite article correctly precedes the masculine singular noun `studente` (and what is its plural)?",
        "code_snippet": "___ studente  ->  ___ studenti   (masculine noun starting with s + consonant)",
        "option_a": "`il studente` -> `i studenti`",
        "option_b": "`lo studente` -> `gli studenti`",
        "option_c": "`la studente` -> `le studenti`",
        "option_d": "`l'studente` -> `li studenti`",
        "correct_option": AnswerOption.B,
        "explanation": "Masculine nouns starting with `s` + consonant (`studente`, `sport`), `z` (`zaino`), `ps`, or `gn` take `lo` in the singular and `gli` in the plural (`lo studente -> gli studenti`).",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "italian-grammar",
        "question_text": "What is the correct plural of `la ragazza italiana` (*the Italian girl*)?",
        "code_snippet": "Singular : la ragazza italiana\nPlural   : ___________________",
        "option_a": "`le ragazze italiane`",
        "option_b": "`i ragazzi italiani`",
        "option_c": "`la ragazze italiana`",
        "option_d": "`gli ragazze italiani`",
        "correct_option": AnswerOption.A,
        "explanation": "Feminine singular `la` becomes `le`, and feminine `-a` nouns and adjectives change `-a` to `-e`: `le ragazze italiane`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "italian-grammar",
        "question_text": "Complete the sentence with the correct present-tense forms of `essere` and `avere`: *'Noi ______ italiani e ______ ventuno anni.'*",
        "code_snippet": "Noi ______ (essere) italiani e ______ (avere) ventuno anni.",
        "option_a": "`siete` / `avete`",
        "option_b": "`siamo` / `abbiamo`",
        "option_c": "`sono` / `hanno`",
        "option_d": "`siamo` / `siamo`",
        "correct_option": AnswerOption.B,
        "explanation": "For `noi` ('we'), `essere` conjugates to `siamo` ('we are') and `avere` conjugates to `abbiamo` ('we have' — Italian expresses age using `avere`, never `essere`!).",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "italian-grammar",
        "question_text": "How do you say *'I am hungry and cold'* in idiomatic Italian?",
        "code_snippet": "English uses 'to be' (I am hungry / cold).\nItalian uses idiomatic expressions with nouns `fame` and `freddo`.",
        "option_a": "`Sono fame e freddo.`",
        "option_b": "`Ho fame e ho freddo.`",
        "option_c": "`Faccio fame e freddo.`",
        "option_d": "`Sto fame e freddo.`",
        "correct_option": AnswerOption.B,
        "explanation": "Italian expresses physical sensations like hunger (`fame`), thirst (`sete`), heat (`caldo`), cold (`freddo`), and sleepiness (`sonno`) with `avere`: `Ho fame e ho freddo` (literally 'I have hunger and cold').",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "italian-grammar",
        "question_text": "Why is the plural of `il caffè` written `i caffè` and `l'università` written `le università` (without changing the noun ending)?",
        "code_snippet": "il caffè -> i caffè\nla città -> le città\nl'università -> le università",
        "option_a": "Only the article changes because accented final-vowel nouns and loanwords ending in consonants are **invariable** in the plural",
        "option_b": "All masculine nouns are invariable in Italian",
        "option_c": "Food and university words have no plural in Italian",
        "option_d": "`caffè` is already plural in the singular",
        "correct_option": AnswerOption.A,
        "explanation": "In Italian, nouns with a written accent on the final vowel (`città`, `università`, `caffè`) and consonant-ending loanwords (`il film -> i film`, `lo sport -> gli sport`) keep the exact same spelling in the plural; only the article/adjectives change.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "italian-grammar",
        "question_text": "Which contracted preposition (`preposizione articolata`) correctly combines `in + gli` in *'Vivo ______ Stati Uniti'*?",
        "code_snippet": "in + il  = nel\nin + la  = nella\nin + gli = _____",
        "option_a": "`in gli`",
        "option_b": "`negli`",
        "option_c": "`nei`",
        "option_d": "`nello`",
        "correct_option": AnswerOption.B,
        "explanation": "`Stati Uniti` starts with `St-` (`s` + consonant), taking plural article `gli`. Combining `in + gli` forms the mandatory contraction `negli` (`Vivo negli Stati Uniti`).",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 15. EVERYDAY ITALIAN: CAFÉ, TRAVEL & PRESENT VERBS (6 questions)
    # =========================================================================
    {
        "topic_slug": "italian-conversation",
        "question_text": "At a café in Rome, which phrase is the polite way to say *'I would like a cappuccino and a croissant, please'*?",
        "code_snippet": "Al bar a Roma — Ordering breakfast politely",
        "option_a": "`Voglio dai cappuccino, grazie.`",
        "option_b": "`Vorrei un cappuccino e un cornetto, per favore.`",
        "option_c": "`Sono un cappuccino e cornetto.`",
        "option_d": "`Il conto un cappuccino, prego.`",
        "correct_option": AnswerOption.B,
        "explanation": "`Vorrei` ('I would like', conditional of `volere`) is far more polite than blunt `Voglio` ('I want'), and in Italy a breakfast croissant at a bar is called `un cornetto`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "italian-conversation",
        "question_text": "At the end of dinner in a trattoria, what do you say to the waiter to ask for the bill?",
        "code_snippet": "— Tutto bene?\n— Sì, ottimo! _______________________",
        "option_a": "`Il menù, per favore.`",
        "option_b": "`Il conto, per favore.`",
        "option_c": "`Lo scontrino è chiuso.`",
        "option_d": "`Un tavolo per due, grazie.`",
        "correct_option": AnswerOption.B,
        "explanation": "`Il conto, per favore` (or `Possiamo avere il conto?`) means 'The bill/check, please.'",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "italian-conversation",
        "question_text": "Which verb conjugation correctly completes *'Io non ______ bene, parli più lentamente per favore?'* using `capire` (*to understand*)?",
        "code_snippet": "Infinitive: capire (-ire verb of the -isc- subgroup)\nio _______, tu capisci, lui/lei capisce, noi capiamo, voi capite, loro capiscono",
        "option_a": "`capo`",
        "option_b": "`capisco`",
        "option_c": "`capiamo`",
        "option_d": "`capire`",
        "correct_option": AnswerOption.B,
        "explanation": "Many `-ire` verbs (`capire`, `finire`, `preferire`, `pulire`) insert `-isc-` in the `io`, `tu`, `lui/lei`, and `loro` present-tense forms: `io capisco` ('I understand').",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "italian-conversation",
        "question_text": "A passerby answers your question *'Scusi, dov'è la stazione?'* with: *'Vada sempre dritto e poi giri a sinistra.'* What should you do?",
        "code_snippet": "— Scusi, dov'è la stazione centrale?\n— Vada sempre dritto e poi giri a sinistra.",
        "option_a": "Turn around and take the bus",
        "option_b": "Go straight ahead and then turn left",
        "option_c": "Turn right immediately and go downstairs",
        "option_d": "Wait at the traffic light on the right",
        "correct_option": AnswerOption.B,
        "explanation": "`Sempre dritto` means 'straight ahead', `e poi` means 'and then', and `giri a sinistra` (formal imperative) means 'turn left' (`a destra` = to the right).",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "italian-conversation",
        "question_text": "How is **1:30** expressed when answering *'Che ore sono?'* (*What time is it?*) in Italian?",
        "code_snippet": "Compare: Sono le tre (3:00) vs 1:30",
        "option_a": "`Sono le uno e trenta.`",
        "option_b": "`È l'una e mezza.`",
        "option_c": "`È il uno e mezzo.`",
        "option_d": "`Hanno l'una e mezza.`",
        "correct_option": AnswerOption.B,
        "explanation": "While plural hours use `Sono le due / le tre...`, **1 o'clock** (plus `mezzogiorno` and `mezzanotte`) is singular in Italian: `È l'una e mezza` ('It is half past one').",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "italian-conversation",
        "question_text": "Choose the grammatically accurate sentence using modal verb `dovere` (*must / have to*) and reflexive verb `alzarsi` (*to get up*) for *'Tomorrow I have to get up early'*:",
        "code_snippet": "Modal + reflexive pronoun placement:\nDomani (io) ...",
        "option_a": "`Domani devo alzarmi presto.` (or `Domani mi devo alzare presto.`)",
        "option_b": "`Domani devo alzarsi presto.`",
        "option_c": "`Domani dovere mi alzo presto.`",
        "option_d": "`Domani ho alzarmi presto.`",
        "correct_option": AnswerOption.A,
        "explanation": "With modal verbs (`dovere`, `potere`, `volere`) + a reflexive infinitive, the first-person pronoun `mi` must agree with `io` and either attach to the infinitive (`devo alzarmi`) or precede the modal (`mi devo alzare`).",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 16. SQL & RELATIONAL DATABASE ENGINEERING (6 questions)
    # =========================================================================
    {
        "topic_slug": "sql-relational",
        "question_text": "In SQL, why does `WHERE bonus = NULL` fail to match rows whose `bonus` column is `NULL`?",
        "code_snippet": "-- SQL\nSELECT employee_id FROM employees WHERE bonus = NULL;",
        "option_a": "SQL requires `== NULL` instead of `= NULL`",
        "option_b": "`NULL = NULL` evaluates to `UNKNOWN` under SQL's three-valued logic; `WHERE bonus IS NULL` must be used",
        "option_c": "`NULL` values can only be filtered inside `HAVING`",
        "option_d": "`bonus` is automatically converted to `0`",
        "correct_option": AnswerOption.B,
        "explanation": "In SQL three-valued logic (`TRUE`, `FALSE`, `UNKNOWN`), any arithmetic or `=`/`!=` comparison with `NULL` yields `UNKNOWN`, which `WHERE` filters out. Always test `IS NULL` / `IS NOT NULL`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "sql-relational",
        "question_text": "Given `students` (`10` rows) and `attempts` (only `4` students have taken a test), what does `SELECT s.student_id, a.attempt_id FROM students s LEFT JOIN attempts a ON a.student_id = s.student_id` return for the `6` untested students?",
        "code_snippet": "SELECT s.student_id, a.attempt_id\nFROM students s\nLEFT JOIN attempts a ON a.student_id = s.student_id;",
        "option_a": "Excludes the 6 untested students completely",
        "option_b": "Includes all 6 untested students with `a.attempt_id` set to `NULL`",
        "option_c": "Raises a foreign-key violation error",
        "option_d": "Produces a 40-row Cartesian product",
        "correct_option": AnswerOption.B,
        "explanation": "A `LEFT OUTER JOIN` preserves every row from the left table (`students`), filling columns from the unmatched right table (`attempts`) with `NULL`.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "sql-relational",
        "question_text": "What is the key execution difference between `WHERE` and `HAVING` in a `GROUP BY` query?",
        "code_snippet": "SELECT topic_id, AVG(score_percent) AS avg_score\nFROM topic_scores\nWHERE question_count >= 2\nGROUP BY topic_id\nHAVING AVG(score_percent) < 70;",
        "option_a": "`HAVING` runs before `GROUP BY`; `WHERE` runs after `ORDER BY`",
        "option_b": "`WHERE` filters individual rows before grouping; `HAVING` filters aggregated groups after `GROUP BY`",
        "option_c": "`HAVING` is faster than `WHERE` on non-aggregated columns",
        "option_d": "They are aliases in PostgreSQL",
        "correct_option": AnswerOption.B,
        "explanation": "Logical SQL query evaluation executes `FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY`, so row-level predicates belong in `WHERE` and aggregate predicates (`AVG(...) < 70`) belong in `HAVING`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "sql-relational",
        "question_text": "On table `feedback(student_id, resource_id, rating, created_at)` with composite B-tree index `idx_fb_student_created (student_id, created_at)`, which query CANNOT directly seek on the leading edge of that index?",
        "code_snippet": "CREATE INDEX idx_fb_student_created ON feedback (student_id, created_at DESC);",
        "option_a": "`WHERE student_id = $1 AND created_at > $2`",
        "option_b": "`WHERE student_id = $1 ORDER BY created_at DESC`",
        "option_c": "`WHERE rating = 5` (does not reference leading column `student_id` or `created_at`)",
        "option_d": "`WHERE student_id = $1`",
        "correct_option": AnswerOption.C,
        "explanation": "A composite B-tree index is ordered lexicographically by `(student_id, created_at)`. A predicate solely on unindexed `rating = 5` cannot use `idx_fb_student_created`.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "sql-relational",
        "question_text": "Unlike `GROUP BY`, what does the SQL window function `ROW_NUMBER() OVER (PARTITION BY student_id ORDER BY submitted_at DESC)` do to the result rows?",
        "code_snippet": "SELECT attempt_id, student_id,\n       ROW_NUMBER() OVER (PARTITION BY student_id ORDER BY submitted_at DESC) AS rn\nFROM test_attempts;",
        "option_a": "Collapses each student's attempts into a single summary row",
        "option_b": "Preserves all individual `test_attempts` rows while numbering each student's attempts `1, 2, ...` from newest to oldest",
        "option_c": "Deletes older rows in place",
        "option_d": "Requires a `HAVING rn = 1` clause in the same `SELECT` block",
        "correct_option": AnswerOption.B,
        "explanation": "Window functions compute rankings/aggregates across a partition (`PARTITION BY student_id`) without collapsing detail rows (wrap in a CTE/subquery with `WHERE rn = 1` to pick the latest attempt per student).",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "sql-relational",
        "question_text": "In `ACID` database transactions, which property guarantees that if the third statement of a 4-statement exam submission fails, none of the earlier inserts remain persisted?",
        "code_snippet": "BEGIN;\n  INSERT INTO test_attempts ...;\n  INSERT INTO answers ...;\n  -- Error occurs here!\nROLLBACK;",
        "option_a": "Atomicity",
        "option_b": "Isolation",
        "option_c": "Durability",
        "option_d": "Availability",
        "correct_option": AnswerOption.A,
        "explanation": "**Atomicity** ensures 'all-or-nothing' execution: either every operation inside the transaction commits together or the entire transaction rolls back cleanly.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 17. LINUX SHELL & GIT VERSION CONTROL ENGINEERING (6 questions)
    # =========================================================================
    {
        "topic_slug": "git-linux-cli",
        "question_text": "What permissions does `chmod 750 deploy.sh` grant on a Linux file?",
        "code_snippet": "# Bash\nchmod 750 deploy.sh\n# Octal digits: owner=7, group=5, others=0",
        "option_a": "Owner `rwx` (`4+2+1`), Group `r-x` (`4+0+1`), Others `---` (`0`)",
        "option_b": "Owner `rw-`, Group `r--`, Others `r--`",
        "option_c": "Everyone gets full read, write, and execute access",
        "option_d": "Owner `r-x`, Group `rwx`, Others `---`",
        "correct_option": AnswerOption.A,
        "explanation": "In POSIX octal notation (`r=4, w=2, x=1`), `7 = rwx` for the file owner, `5 = r-x` for the group, and `0 = ---` (no access) for other users.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "git-linux-cli",
        "question_text": "In Bash, what does `./run_worker.sh > worker.log 2>&1` accomplish?",
        "code_snippet": "# Bash\n./run_worker.sh > worker.log 2>&1",
        "option_a": "Redirects `stdout` (`fd 1`) to `worker.log` and sends `stderr` (`fd 2`) to that same `worker.log` file",
        "option_b": "Runs `run_worker.sh` twice in parallel",
        "option_c": "Discards `stdout` and prints only `stderr` to the terminal",
        "option_d": "Pipes `worker.log` into `stdin`",
        "correct_option": AnswerOption.A,
        "explanation": "`> worker.log` points file descriptor `1` (`stdout`) to `worker.log`, and `2>&1` duplicates file descriptor `2` (`stderr`) onto `fd 1`'s target so both streams are captured together.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "git-linux-cli",
        "question_text": "Why do release branches often use `git merge --no-ff develop` when merging into `main`?",
        "code_snippet": "git checkout main\ngit merge --no-ff develop -m \"Release v2.3.0\"",
        "option_a": "It deletes the `develop` branch automatically",
        "option_b": "It always creates an explicit two-parent merge commit preserving feature/release grouping even if `main` could fast-forward",
        "option_c": "It overwrites uncommitted local files without checking conflicts",
        "option_d": "It squashes the entire repository into a single root commit",
        "correct_option": AnswerOption.B,
        "explanation": "Without `--no-ff`, Git simply moves the `main` pointer forward (fast-forward) if `main` has no divergent commits. `--no-ff` records an explicit merge commit documenting the exact release boundary.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "git-linux-cli",
        "question_text": "Why is running `git rebase` on commits that have ALREADY been pushed to a shared team branch (`main` or `develop`) dangerous?",
        "code_snippet": "# Shared branch anti-pattern:\ngit checkout develop\ngit rebase main && git push --force",
        "option_a": "Rebase rewrites commit SHA hashes, diverging history for every teammate who already pulled the original commits",
        "option_b": "Rebase deletes `.gitignore`",
        "option_c": "Git does not support rebasing TypeScript or Python files",
        "option_d": "Rebase disables GitHub Actions permanently",
        "correct_option": AnswerOption.A,
        "explanation": "`git rebase` replays commits onto a new base, minting brand-new SHA-1/SHA-256 commit IDs. Rewriting already-shared commits forces teammates into duplicate-history conflicts.",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "git-linux-cli",
        "question_text": "When shutting down a Linux production server process gracefully before resorting to termination, why should `kill -TERM <pid>` (`SIGTERM`, 15) be sent before `kill -KILL <pid>` (`SIGKILL`, 9)?",
        "code_snippet": "kill -15 4821   # SIGTERM\n# vs\nkill -9  4821   # SIGKILL",
        "option_a": "`SIGTERM` can be caught by the process to flush buffers, roll back/close DB connections, and remove lockfiles; `SIGKILL` cannot be caught and terminates immediately in the kernel",
        "option_b": "`SIGKILL` restarts the process while `SIGTERM` pauses it",
        "option_c": "`SIGTERM` only works on background threads",
        "option_d": "`SIGKILL` asks for confirmation on `stdin`",
        "correct_option": AnswerOption.A,
        "explanation": "Processes can register a `SIGTERM` handler to finish in-flight HTTP requests and release DB/file locks cleanly, whereas `SIGKILL` (`9`) is enforced directly by the OS kernel with zero cleanup hooks.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "git-linux-cli",
        "question_text": "A developer accidentally ran `git reset --hard HEAD~2` locally and lost two committed snapshots. Which Git command lists the local `HEAD` movement log so the commit SHA can be recovered?",
        "code_snippet": "git reset --hard HEAD~2   # Oops! Need the previous HEAD SHA back",
        "option_a": "`git clean -fd`",
        "option_b": "`git reflog`",
        "option_c": "`git status -s`",
        "option_d": "`git rm --cached`",
        "correct_option": AnswerOption.B,
        "explanation": "`git reflog` records every local movement of `HEAD` (`HEAD@{1}`, `HEAD@{2}`, ...) before garbage collection expires unreachable objects, making recovery a single `git reset --hard <sha>` or `git branch recover <sha>`.",
        "difficulty": DifficultyLevel.ADVANCED,
    },

    # =========================================================================
    # 18. APPLIED CYBERSECURITY & NETWORK DEFENSE (6 questions)
    # =========================================================================
    {
        "topic_slug": "cyber-network-defense",
        "question_text": "Why must user passwords be hashed with a memory-hard KDF + unique per-user cryptographic salt (such as `Argon2id`) instead of unsalted `SHA-256`?",
        "code_snippet": "# Stored hash format:\n$argon2id$v=19$m=65536,t=3,p=4$<random_salt>$<derived_hash>",
        "option_a": "`SHA-256` is reversible via a secret decryption key",
        "option_b": "Fast hashes like `SHA-256` allow billions of GPU guesses per second and identical unsalted passwords share identical hashes (rainbow tables); `Argon2id` adds unique salts and tunable memory/CPU cost",
        "option_c": "`Argon2id` compresses passwords so they can be emailed safely",
        "option_d": "Salts are kept secret inside the browser's `localStorage`",
        "correct_option": AnswerOption.B,
        "explanation": "General-purpose hashes (`SHA-256`) are designed to be ultra-fast, enabling massive offline GPU cracking. Unique random salts defeat precomputed rainbow tables, and `Argon2id`'s memory hardness resists GPU/ASIC parallelism.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "cyber-network-defense",
        "question_text": "Which code pattern completely eliminates SQL Injection when querying a user by email?",
        "code_snippet": "# Vulnerable:\n# cursor.execute(f\"SELECT * FROM users WHERE email = '{email}'\")",
        "option_a": "Stripping the word `DROP` with `email.replace('DROP', '')`",
        "option_b": "Parameterized queries / bound parameters (`SELECT * FROM users WHERE email = $1`, passing `email` separately from SQL syntax)",
        "option_c": "Base64-encoding the SQL query string on the client",
        "option_d": "Validating that the email field is shorter than 100 characters",
        "correct_option": AnswerOption.B,
        "explanation": "Parameterized queries send the SQL AST template and untrusted data parameters separately so user input is NEVER parsed as executable SQL syntax, regardless of quotes or characters.",
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "cyber-network-defense",
        "question_text": "An authenticated student changes the URL `/api/v1/assessments/attempts/<someone_elses_uuid>` and the server returns another student's answers because it checked JWT validity but NOT attempt ownership. What vulnerability is this?",
        "code_snippet": "# Missing `WHERE attempt.student_id == current_user.user_id` check",
        "option_a": "Broken Object Level Authorization (`BOLA` / `IDOR`)",
        "option_b": "Cross-Site Scripting (`XSS`)",
        "option_c": "ARP Cache Poisoning",
        "option_d": "Buffer Overflow",
        "correct_option": AnswerOption.A,
        "explanation": "Verifying authentication ('who you are') without verifying object-level authorization ('do you own `attempt_id`?') is OWASP API1 Broken Object Level Authorization (`BOLA` / `IDOR`).",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "cyber-network-defense",
        "question_text": "Why do cookie-authenticated web apps validate `SameSite` + an anti-CSRF token + `Origin` header on state-changing `POST`/`PUT`/`DELETE` requests?",
        "code_snippet": "POST /api/transfer HTTP/1.1\nCookie: session=...\nOrigin: https://evil.example\nX-CSRF-Token: <missing>",
        "option_a": "To compress JSON request bodies",
        "option_b": "Because browsers automatically attach ambient cookies to cross-site requests unless restricted; verifying `Origin` and an unpredictable `X-CSRF-Token` proves the request originated from the legitimate first-party origin",
        "option_c": "To encrypt database backups at rest",
        "option_d": "To prevent SQL syntax errors",
        "correct_option": AnswerOption.B,
        "explanation": "Cross-Site Request Forgery (CSRF) exploits automatic browser cookie attachment from third-party pages. Same-origin verification + anti-CSRF tokens ensure forged cross-origin mutations are rejected (`403`).",
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "cyber-network-defense",
        "question_text": "What crucial guarantee does `AES-256-GCM` (Authenticated Encryption with Associated Data, `AEAD`) provide that raw `AES-256-CBC` without an HMAC lacks?",
        "code_snippet": "Ciphertext + 128-bit Authentication Tag = AES_256_GCM(Key, Nonce, Plaintext, AAD)",
        "option_a": "Both confidentiality AND cryptographic integrity/authenticity detection against ciphertext tampering (such as padding-oracle bit flips)",
        "option_b": "Safe reuse of the exact same `(Key, Nonce)` pair across unlimited messages",
        "option_c": "Keyless encryption without any shared secret",
        "option_d": "Automatic compression of plaintext before encryption",
        "correct_option": AnswerOption.A,
        "explanation": "`AES-GCM` is an AEAD mode producing an authentication tag that detects any bit modification before decryption output is released (note: a GCM `(Key, Nonce)` pair must NEVER be reused).",
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "cyber-network-defense",
        "question_text": "Which `/etc/ssh/sshd_config` combination follows production Linux SSH hardening best practices?",
        "code_snippet": "# /etc/ssh/sshd_config hardening review",
        "option_a": "`PermitRootLogin yes` and `PasswordAuthentication yes`",
        "option_b": "`PermitRootLogin no`, `PasswordAuthentication no`, and `PubkeyAuthentication yes`",
        "option_c": "`PermitEmptyPasswords yes` on port `23`",
        "option_d": "Disabling host key verification globally",
        "correct_option": AnswerOption.B,
        "explanation": "Disabling direct root login (`PermitRootLogin no`) and password brute-forcing (`PasswordAuthentication no`) in favor of `Ed25519`/`RSA` public-key authentication drastically reduces SSH attack surface.",
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
