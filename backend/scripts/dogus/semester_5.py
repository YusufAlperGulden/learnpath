"""Semester 5 Doğuş University Computer Engineering curriculum seed data.

Covers the three Semester 5 technical compulsory courses in the `curYil=3146` plan:
  - COME 327 Microprocessors and Microcontrollers (Embedded C / AVR & MCU architecture, GPIO/interrupts/timers/PWM, UART/SPI/I2C/ADC)
  - COME 361 Operating Systems (processes/threads/scheduling, mutexes/semaphores/deadlock, paging/page-replacement/inodes)
  - COME 381 Database Systems (ER/EER & relational algebra, aliased `sql-relational` Unit 2, normalization/ACID/2PL/B+ trees)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 327: Microprocessors and Microcontrollers (C / Assembly, 1511..1513) ---
    {
        "slug": "come327-mcu-architecture-assembly",
        "name": "COME 327: Microcontroller Architecture, Memory Map & Embedded C/Assembly",
        "description": (
            "Harvard vs Von Neumann MCU organization, Flash/SRAM/EEPROM memory hierarchy, "
            "ATmega328P/AVR register file and stack pointer, `volatile` memory-mapped I/O, "
            "bitwise mask idioms, and peripheral address decoding."
        ),
        "display_order": 1511,
        "prereqs": ["come226-data-rep-isa"],
    },
    {
        "slug": "come327-gpio-interrupts-timers",
        "name": "COME 327: GPIO Ports, Vectored Interrupts, Hardware Timers & PWM",
        "description": (
            "Tri-state GPIO configuration (`DDRx`, `PORTx`, `PINx`), internal/external pull-ups, "
            "interrupt vector tables and ISR atomicity hazards, timer prescalers, CTC compare-match "
            "intervals, and Fast/Phase-Correct PWM duty-cycle generation."
        ),
        "display_order": 1512,
        "prereqs": ["come327-mcu-architecture-assembly"],
    },
    {
        "slug": "come327-uart-spi-i2c-adc",
        "name": "COME 327: UART, SPI, I2C Serial Buses & Analog-to-Digital Conversion",
        "description": (
            "Asynchronous UART framing and baud-rate divisors, full-duplex SPI clock modes "
            "(`CPOL`/`CPHA`), open-drain I2C addressing and `ACK`/`NACK` handshakes, and "
            "successive-approximation ADC resolution, quantization, and Nyquist sampling."
        ),
        "display_order": 1513,
        "prereqs": ["come327-gpio-interrupts-timers"],
    },
    # --- COME 361: Operating Systems (1521..1523) ---
    {
        "slug": "come361-processes-threads-scheduling",
        "name": "COME 361: Processes, Threads, System Calls & CPU Scheduling",
        "description": (
            "Dual-mode kernel protection, Process Control Blocks (PCBs), `fork`/`exec`/`wait`, "
            "user vs kernel threads, context-switch overhead, and FCFS, SJF, SRTF, Round-Robin, "
            "and Multi-Level Feedback Queue (MLFQ) scheduling."
        ),
        "display_order": 1521,
        "prereqs": [],
    },
    {
        "slug": "come361-synchronization-deadlock",
        "name": "COME 361: Concurrency, Mutexes, Semaphores & Deadlock Handling",
        "description": (
            "Race conditions and critical-section requirements, atomic hardware primitives, "
            "POSIX mutexes and condition variables, counting semaphores, classic producer-consumer "
            "and reader-writer patterns, Coffman deadlock conditions, and Banker's algorithm."
        ),
        "display_order": 1522,
        "prereqs": ["come361-processes-threads-scheduling"],
    },
    {
        "slug": "come361-virtual-memory-filesystems",
        "name": "COME 361: Demand Paging, Page Replacement & UNIX File Systems",
        "description": (
            "Internal vs external fragmentation, demand-paging Effective Access Time (EAT), "
            "OPT/FIFO/LRU/Clock page replacement and Belady's anomaly, working-set thrashing "
            "control, and UNIX inode/indirect-block file systems."
        ),
        "display_order": 1523,
        "prereqs": ["come361-synchronization-deadlock", "come226-memory-hierarchy-caches"],
    },
    # --- COME 381: Database Systems (1531 & 1533; Unit 2 aliases legacy `sql-relational`) ---
    {
        "slug": "come381-er-relational-model",
        "name": "COME 381: ER/EER Conceptual Modeling & Relational Algebra",
        "description": (
            "Three-schema database architecture, entities, weak entities, cardinalities, EER "
            "specialization, ER-to-relational mapping rules, superkeys/candidate/primary/foreign "
            "keys, and relational algebra (`sigma`, `pi`, `bowtie`, set, and division operators)."
        ),
        "display_order": 1531,
        "prereqs": [],
    },
    {
        "slug": "come381-normalization-transactions-indexing",
        "name": "COME 381: Functional Dependencies, 3NF/BCNF, ACID Transactions & B+ Trees",
        "description": (
            "Armstrong's axioms and attribute closures, lossless-join 1NF/2NF/3NF/BCNF "
            "normalization, ACID guarantees, conflict serializability, Strict 2PL and MVCC, "
            "and clustered vs unclustered B+ tree and hash indexing."
        ),
        "display_order": 1533,
        "prereqs": [
            "come381-er-relational-model",
            "sql-relational",
            "come218-trees-heaps-hashing",
        ],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 327 Unit 1: come327-mcu-architecture-assembly (5 EN + 2 TR) ---
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "title": "Ben Eater: How Microprocessors Read Machine Code & Execute Instructions",
        "description": (
            "Hardware-level walkthrough of opcodes, address/data buses, reset vectors, and "
            "cycle-by-cycle instruction execution."
        ),
        "external_url": "https://www.youtube.com/watch?v=yl8vPW5hydQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 38,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "title": "Ben Eater: Bare-Metal Assembly Subroutines, Stack Pointer & Memory-Mapped I/O",
        "description": (
            "Demonstrates assembly subroutines, hardware stack initialization, and driving "
            "memory-mapped peripheral registers."
        ),
        "external_url": "https://www.youtube.com/watch?v=LnzuMJLZRdU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "title": "Wokwi Docs: ATmega328P / Arduino Uno Architecture, Pinout & Memory Summary",
        "description": (
            "Concise reference for ATmega328P Flash/SRAM/EEPROM capacities, port mapping "
            "(`PORTB`/`PORTC`/`PORTD`), and peripheral pins."
        ),
        "external_url": "https://docs.wokwi.com/parts/wokwi-arduino-uno",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "title": "avr-libc Official Reference: `<avr/io.h>` Special Function Registers & Bit Masks",
        "description": (
            "Documents memory-mapped AVR I/O register macros, `_BV(bit)` shifting, and "
            "`volatile` hardware register semantics in Embedded C."
        ),
        "external_url": "https://www.nongnu.org/avr-libc/user-manual/group__avr__io.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "title": "Wokwi Online AVR / ATmega328P & ARM Microcontroller Simulator",
        "description": (
            "Write and simulate bare-metal Embedded C and AVR assembly connected to virtual "
            "LEDs, switches, displays, and sensors directly in the browser."
        ),
        "external_url": "https://wokwi.com/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "title": "AVR Mikrodenetleyiciler Ders 1: Yazmaç (Register) Mimarisi ve Bit İşlemleri",
        "description": (
            "AVR mikrodenetleyici yazmaçlarını ve C dilinde bit maskeleme (`|=`, `&= ~`) "
            "tekniklerini anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=9zM4LpRAuU0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 18,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "title": "Gömülü Sistemler: ATmega328P Donanım Mimarisi, Pin ve Port Yapısı",
        "description": (
            "ATmega328P bellek birimleri, saat kaynakları ve port yazmaçlarının görevlerini "
            "inceleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=SaVbGVy7Irs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- COME 327 Unit 2: come327-gpio-interrupts-timers (5 EN + 2 TR) ---
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "title": "Bare-Metal AVR GPIO: Configuring `DDR`, `PORT`, and `PIN` Registers",
        "description": (
            "Replaces high-level Arduino wrappers with direct register manipulation for fast "
            "GPIO output toggling and pull-up input sensing."
        ),
        "external_url": "https://www.youtube.com/watch?v=BIeUqk9KSy0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "title": "DigiKey Embedded Systems: Hardware Timers, Prescalers & Periodic Timer Interrupts",
        "description": (
            "Derives timer counter periods from system clock and prescaler ratios and builds "
            "deterministic non-blocking ISRs."
        ),
        "external_url": "https://www.youtube.com/watch?v=VfbW6nfG4kw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 19,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "title": "SparkFun Engineering Tutorial: Pull-Up Resistors & Eliminating Floating GPIO Inputs",
        "description": (
            "Explains high-impedance CMOS input states, active-low switch wiring, and sizing "
            "pull-up/pull-down resistors."
        ),
        "external_url": "https://learn.sparkfun.com/tutorials/pull-up-resistors/all",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "title": "avr-libc Official Reference: `<avr/interrupt.h>` Vector Tables, `ISR()` & Atomicity",
        "description": (
            "Covers `sei()`/`cli()`, interrupt vector names, `ISR_NOBLOCK`, and protecting "
            "multi-byte shared variables against torn reads."
        ),
        "external_url": "https://www.nongnu.org/avr-libc/user-manual/group__avr__interrupts.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "title": "SparkFun Hands-On Guide: Pulse-Width Modulation (PWM) Duty Cycle & Timer Labs",
        "description": (
            "Interactive diagrams and microcontroller exercises computing PWM frequency, "
            "compare thresholds, and effective analog power."
        ),
        "external_url": "https://learn.sparkfun.com/tutorials/pulse-width-modulation/all",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "title": "Gömülü Sistemler: Zamanlayıcılar (Timers), Prescaler ve Timer Kesmesi (Interrupt)",
        "description": (
            "Saat bölme (prescaler), taşma/karşılaştırma kesmeleri ve periyodik görev "
            "zamanlamasını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=cGH7XrOKgnM",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "title": "Gömülü Sistem Tasarımı Uygulama 5: Donanımsal Timer ile PWM Sinyal Üretimi",
        "description": (
            "Görev çevrimi (duty cycle) ve frekans hesaplarıyla donanımsal PWM üretimini "
            "uygulamalı gösteren Türkçe laboratuvar videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=sWZWCYReOBY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- COME 327 Unit 3: come327-uart-spi-i2c-adc (5 EN + 2 TR) ---
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "title": "Rohde & Schwarz Engineering Series: Understanding Asynchronous UART Framing",
        "description": (
            "Illustrates start/stop bits, parity checking, baud-rate clock tolerance, and "
            "oscilloscope decoding of `8N1` UART frames."
        ),
        "external_url": "https://www.youtube.com/watch?v=sTHckUyxwp8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "title": "Rohde & Schwarz Engineering Series: Understanding I2C Addressing, Open-Drain & ACK",
        "description": (
            "Covers `SDA`/`SCL` pull-up buses, START/STOP conditions, 7-bit slave addressing, "
            "`R/W` direction bits, and `ACK`/`NACK` handshaking."
        ),
        "external_url": "https://www.youtube.com/watch?v=CAvawEcxoPU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "title": "SparkFun Engineering Tutorial: Serial Peripheral Interface (SPI) & Clock Modes",
        "description": (
            "Details full-duplex shift-register exchange over `SCLK`/`MOSI`/`MISO`/`CS_n` and "
            "`CPOL`/`CPHA` Modes 0–3."
        ),
        "external_url": "https://learn.sparkfun.com/tutorials/serial-peripheral-interface-spi/all",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "title": "SparkFun Engineering Tutorial: Analog-to-Digital Conversion (ADC) & Quantization",
        "description": (
            "Derives `N`-bit ADC step size (`LSB = V_ref / 2^N`), successive-approximation "
            "timing, voltage dividers, and aliasing."
        ),
        "external_url": "https://learn.sparkfun.com/tutorials/analog-to-digital-conversion/all",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "title": "Wokwi Virtual 8-Channel Logic Analyzer Guide & Serial Protocol Capture Lab",
        "description": (
            "Attach a virtual logic analyzer to simulated MCU pins and inspect live UART, SPI, "
            "and I2C waveforms in PulseView/Sigrok."
        ),
        "external_url": "https://docs.wokwi.com/guides/logic-analyzer",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "title": "Seri Haberleşme Protokolleri: UART, SPI ve I2C Çalışma Mantığı",
        "description": (
            "Asenkron UART ile senkron SPI ve I2C veriyollarının kablo sayısı, hız ve "
            "adresleme farklarını karşılaştıran Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=wgMXOY8kwrw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "title": "Gömülü Sistemler: ATmega328P UART, SPI, I2C Arayüzleri ve 10-Bit ADC",
        "description": (
            "ATmega328P üzerinde seri haberleşme donanım birimleri ve analog-dijital "
            "dönüştürücü yazmaçlarını inceleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=QF2ivbn2uC8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 28,
    },
    # --- COME 361 Unit 1: come361-processes-threads-scheduling (5 EN + 2 TR) ---
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "title": "Neso Academy Operating Systems: Processes, PCBs, States & Threads",
        "description": (
            "Contrasts heavy-weight address-space processes with shared-memory threads and "
            "walks through Ready/Running/Blocked transitions."
        ),
        "external_url": "https://www.youtube.com/watch?v=OrM7nZcxXZU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "title": "Neso Academy Operating Systems: Preemptive vs. Non-Preemptive CPU Scheduling",
        "description": (
            "Defines turnaround time, waiting time, response time, throughput, and dispatcher "
            "context-switch overhead."
        ),
        "external_url": "https://www.youtube.com/watch?v=EWkQl0n0w5M",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 13,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "title": "OSTEP Chapter 4: The Abstraction: The Process & Kernel Context Switching",
        "description": (
            "Arpaci-Dusseau open textbook chapter detailing process memory segments, register "
            "save/restore, and process state lifecycles."
        ),
        "external_url": "https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-intro.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "title": "OSTEP Chapter 8: Scheduling: The Multi-Level Feedback Queue (MLFQ)",
        "description": (
            "Derives the five MLFQ scheduling rules, priority-boost starvation prevention, "
            "and gaming-resistant CPU accounting."
        ),
        "external_url": "https://pages.cs.wisc.edu/~remzi/OSTEP/cpu-sched-mlfq.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "title": "OSTEP Official Homework Simulators (`process-run.py`, `scheduler.py`, `mlfq.py`)",
        "description": (
            "Run deterministic process-state, SJF/RR turnaround, and MLFQ scheduling traces "
            "and verify your hand calculations."
        ),
        "external_url": "https://github.com/remzi-arpacidusseau/ostep-homework",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "title": "BilgisayarKavramları İşletim Sistemleri 1: Çekirdek, Sistem Çağrıları ve Süreçler",
        "description": (
            "İşletim sistemi katmanları, kullanıcı/çekirdek kipi ve süreç kavramını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=r2q_XRKrqHQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "title": "BilgisayarKavramları İşletim Sistemleri: CPU Zamanlama (FCFS, SJF, RR) Algoritmaları",
        "description": (
            "FCFS, SJF, SRTF ve Round-Robin algoritmalarında bekleme ve tamamlanma süresi "
            "hesaplarını örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=u8joo_JunQE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- COME 361 Unit 2: come361-synchronization-deadlock (5 EN + 2 TR) ---
    {
        "topic_slug": "come361-synchronization-deadlock",
        "title": "Prof. Jacob Sorber: Thread Race Conditions & `pthread_mutex_t` Locks in C",
        "description": (
            "Demonstrates lost updates on shared counters in C and fixes them cleanly using "
            "POSIX mutex locks."
        ),
        "external_url": "https://www.youtube.com/watch?v=9axu8CUvOKY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "title": "Prof. Jacob Sorber: Counting Semaphores (`sem_wait`, `sem_post`) in C",
        "description": (
            "Builds bounded-buffer signaling and resource throttling in C using POSIX "
            "counting semaphores."
        ),
        "external_url": "https://www.youtube.com/watch?v=ukM_zzrIeXs",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "title": "OSTEP Chapter 31: Semaphores, Producer/Consumer & Dining Philosophers",
        "description": (
            "Derives binary and counting semaphores, deadlock-free producer/consumer ordering, "
            "reader-writer locks, and Dining Philosophers symmetry breaking."
        ),
        "external_url": "https://pages.cs.wisc.edu/~remzi/OSTEP/threads-sema.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "title": "OSTEP Chapter 32: Common Concurrency Bugs & Deadlock Prevention/Avoidance",
        "description": (
            "Taxonomizes atomicity/order-violation bugs alongside Coffman's four deadlock "
            "conditions, lock-ordering hierarchies, and avoidance."
        ),
        "external_url": "https://pages.cs.wisc.edu/~remzi/OSTEP/threads-bugs.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "title": "MIT 6.828 Operating System Engineering: Spinlocks, Mutexes & Concurrency Assignments",
        "description": (
            "Systems programming exercises on atomic `xchg` locks, lost wakeups, condition "
            "variables, and barrier synchronization."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-828-operating-system-engineering-fall-2012/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "title": "BilgisayarKavramları İşletim Sistemleri 6: Senkronizasyon, Kritik Bölge ve Semaforlar",
        "description": (
            "Yarış durumu (race condition), karşılıklı dışlama (mutual exclusion) ve semafor "
            "yapılarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=R_EgvEOhV9U",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "title": "BilgisayarKavramları İşletim Sistemleri 13: Deadlock ve Banker's Algoritması",
        "description": (
            "Ölümcül kilitlenmenin 4 koşulunu ve Banker algoritmasıyla güvenli durum (safe "
            "sequence) testini adım adım çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=CVhhKt03Y1c",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    # --- COME 361 Unit 3: come361-virtual-memory-filesystems (5 EN + 2 TR) ---
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "title": "MIT Lecture: Virtual Memory, Demand Paging & Page Fault Handling",
        "description": (
            "Traces TLB/page-table lookups, page-fault OS traps, disk swap backing, and "
            "per-process memory isolation."
        ),
        "external_url": "https://www.youtube.com/watch?v=W7Scg6LfZhY",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "title": "OSTEP Chapter 18: Paging: Introduction, PTE Flags & Address Translation",
        "description": (
            "Explains virtual-to-physical frame mapping, valid/present/dirty/reference PTE "
            "bits, and memory-trace overhead."
        ),
        "external_url": "https://pages.cs.wisc.edu/~remzi/OSTEP/vm-paging.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "title": "OSTEP Chapter 22: Beyond Physical Memory: Policies (OPT, FIFO, LRU, Clock & Thrashing)",
        "description": (
            "Compares Belady's optimal policy, FIFO anomaly, LRU locality, Clock second-chance "
            "approximation, and working-set thrashing control."
        ),
        "external_url": "https://pages.cs.wisc.edu/~remzi/OSTEP/vm-beyondphys-policy.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "title": "OSTEP Chapter 41: Locality and The Fast File System (Inodes, Indirect Blocks & Groups)",
        "description": (
            "Analyzes UNIX inode direct/indirect pointer geometry, directory traversal, and "
            "cylinder-group allocation."
        ),
        "external_url": "https://pages.cs.wisc.edu/~remzi/OSTEP/file-ffs.pdf",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "title": "MIT 6.828 Operating System Engineering Labs: Kernel Page Tables, Copy-on-Write & FS",
        "description": (
            "Hands-on OS kernel labs implementing two-level x86/RISC-V page tables, user-space "
            "copy-on-write `fork()`, and inode file systems."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-828-operating-system-engineering-fall-2012/pages/labs/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 50,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "title": "BilgisayarKavramları İşletim Sistemleri 14: Hafıza Yönetimi, Sayfalama ve Parçalama",
        "description": (
            "İç/dış parçalanma (fragmentation), sayfalama (paging) ve sayfa değiştirme "
            "politikalarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=-DTXcfBW4NQ",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 23,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "title": "BilgisayarKavramları İşletim Sistemleri 2: Sanal Bellek ve Dosya Sistemi Yapısı",
        "description": (
            "Sanal bellek soyutlaması, ikincil depolama yönetimi ve dosya sistemi katmanlarını "
            "özetleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=7av_TOh3TCc",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- COME 381 Unit 1: come381-er-relational-model (5 EN + 2 TR) ---
    {
        "topic_slug": "come381-er-relational-model",
        "title": "CMU 15-445 Prof. Andy Pavlo Lecture 01: Relational Model & Relational Algebra",
        "description": (
            "Introduces Codd's relational data independence, keys, integrity constraints, and "
            "selection, projection, union, difference, and join algebra operators."
        ),
        "external_url": "https://www.youtube.com/watch?v=7NPIENPr-zk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 60,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "title": "PostgreSQL Official Docs §5.5: Primary Keys, Foreign Keys & Integrity Constraints",
        "description": (
            "Authoritative reference on `NOT NULL`, `UNIQUE`, composite `PRIMARY KEY`, and "
            "referential `FOREIGN KEY` `ON DELETE CASCADE`/`RESTRICT` semantics."
        ),
        "external_url": "https://www.postgresql.org/docs/current/ddl-constraints.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "title": "MIT 6.830 Database Systems Lecture Notes: ER/EER Modeling & Relational Schema Mapping",
        "description": (
            "Covers strong/weak entity sets, participation and cardinality constraints, EER "
            "subclasses, and mechanical ER-to-table translation."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "title": "RelaX Interactive Relational Algebra Calculator (University of Innsbruck)",
        "description": (
            "Execute live relational algebra expressions (`sigma`, `pi`, `rho`, `bowtie`, `÷`) "
            "and inspect step-by-step operator evaluation trees in the browser."
        ),
        "external_url": "https://dbis-uibk.github.io/relax/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "title": "MIT 6.830 Database Systems Exams & Solutions: Schema Design & Relational Algebra",
        "description": (
            "Past MIT database exam problems testing EER cardinality subtleties, candidate "
            "keys, and relational division/join equivalences."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/pages/exams/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "title": "BilgisayarKavramları Veri Tabanı 6.1: Varlık-İlişki Diyagramı (ERD) Tasarımı",
        "description": (
            "Varlık kümeleri, zayıf varlıklar, `1:1`/`1:N`/`M:N` kardinaliteler ve tabloya "
            "dönüştürme kurallarını anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=DTCru23XCZ0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "title": "BilgisayarKavramları Veri Tabanı 2: İlişkisel Cebir (Relational Algebra)",
        "description": (
            "Seçme (`sigma`), izdüşüm (`pi`), kartezyen çarpım, doğal birleşim ve bölme "
            "operatörlerini örnekleyen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=VjOkDO17hso",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 26,
    },
    # --- COME 381 Unit 3: come381-normalization-transactions-indexing (5 EN + 2 TR) ---
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "title": "Database Normalization Visually Explained: 1NF, 2NF, 3NF & BCNF",
        "description": (
            "Walks through update/insert/delete anomalies, partial and transitive functional "
            "dependencies, and lossless-join decomposition."
        ),
        "external_url": "https://www.youtube.com/watch?v=GFQaEYEc8_8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 28,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "title": "Use The Index, Luke!: Anatomy of a SQL B+ Tree Index",
        "description": (
            "Explains internal routing nodes, doubly linked sorted leaf pages, logarithmic "
            "tree height, and why B+ trees excel at range predicates."
        ),
        "external_url": "https://use-the-index-luke.com/sql/anatomy/the-tree",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "title": "PostgreSQL Official Docs §13.2: ACID Transaction Isolation Levels & Anomalies",
        "description": (
            "Defines dirty reads, nonrepeatable reads, phantom reads, and serialization "
            "anomalies across SQL standard isolation levels and MVCC."
        ),
        "external_url": "https://www.postgresql.org/docs/current/transaction-iso.html",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "title": "CMU 15-445 Intro to Database Systems: B+ Trees, Two-Phase Locking & ARIES Schedule",
        "description": (
            "Complete CMU syllabus, lecture notes, and project specifications on B+ tree "
            "latch crabbing, 2PL concurrency control, and WAL crash recovery."
        ),
        "external_url": "https://15445.courses.cs.cmu.edu/fall2024/schedule.html",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "title": "MIT 6.830 Database Systems Assignments: Normalization, Locking & Recovery",
        "description": (
            "Hands-on problem sets and SimpleDB lab specs covering BCNF decomposition, "
            "conflict serializability graphs, and Strict 2PL."
        ),
        "external_url": "https://ocw.mit.edu/courses/6-830-database-systems-fall-2010/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "title": "BilgisayarKavramları Veri Tabanı 7: Fonksiyonel Bağımlılıklar ve Normal Şekiller",
        "description": (
            "1NF, 2NF ve 3NF kurallarını, kısmi ve geçişli bağımlılık örnekleriyle "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=BE35akLc4zw",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "title": "Veritabanı Tasarımı: BCNF ve 3NF Kayıpsız Birleşim (Lossless-Join) Ayrıştırması",
        "description": (
            "Nitelik kapanışı (`X^+`), aday anahtar bulma ve BCNF/3NF ayrıştırma "
            "algoritmalarını çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=hm9LMacHXcE",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 22,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 327 Unit 1: come327-mcu-architecture-assembly (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "question_text": (
            "How does the Harvard bus architecture used inside microcontrollers such as the "
            "AVR ATmega328P differ from a strict single-bus Von Neumann architecture?"
        ),
        "code_snippet": None,
        "option_a": (
            "Separate physical buses and address spaces for program Flash and data SRAM allow "
            "instruction fetch and data read/write to overlap without bus contention"
        ),
        "option_b": "Harvard microcontrollers store machine instructions exclusively in volatile SRAM",
        "option_c": "Von Neumann processors cannot execute conditional branch instructions",
        "option_d": "Harvard microcontrollers lack a Program Counter register",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Separating the instruction Flash bus from the data SRAM bus lets an AVR core fetch "
            "the next 16-bit instruction while executing the current data operation."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "question_text": (
            "On an ATmega328P (`32 KiB` Flash, `2 KiB` SRAM, `1 KiB` EEPROM), where are (1) "
            "compiled firmware instructions, (2) runtime call stacks/local variables, and (3) "
            "user calibration bytes that must survive power loss respectively stored?"
        ),
        "code_snippet": None,
        "option_a": "(1) SRAM, (2) Flash, (3) EEPROM",
        "option_b": "(1) Flash, (2) volatile SRAM, (3) non-volatile byte-erasable EEPROM",
        "option_c": "(1) EEPROM, (2) SRAM, (3) Flash",
        "option_d": "(1) Flash, (2) EEPROM, (3) SRAM",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Flash stores execute-in-place firmware non-volatilely, SRAM backs fast volatile "
            "stack/heap variables, and EEPROM retains small mutable settings across power cycles."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "question_text": (
            "What hexadecimal byte value resides in `reg` after the Embedded C bit-manipulation "
            "statements below execute?"
        ),
        "code_snippet": (
            "uint8_t reg = 0x5A;         // 0101_1010\n"
            "reg |= (1U << 2);\n"
            "reg &= (uint8_t)~(1U << 4);\n"
            "reg ^= (1U << 0);"
        ),
        "option_a": "0x5F",
        "option_b": "0x4E",
        "option_c": "0x4F",
        "option_d": "0x5B",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`0x5A` (`0101_1010`) with bit 2 set becomes `0101_1110` (`0x5E`); clearing bit 4 gives "
            "`0100_1110` (`0x4E`); toggling bit 0 yields `0100_1111` (`0x4F`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "question_text": (
            "Why must pointers to memory-mapped peripheral status registers (such as "
            "`#define STATUS_REG (*(volatile uint8_t *)0x00C0)`) be qualified with `volatile` in C?"
        ),
        "code_snippet": "while ((STATUS_REG & (1U << 5)) == 0U) { /* wait */ }",
        "option_a": "To place the pointer inside non-volatile EEPROM memory",
        "option_b": "To automatically disable global interrupts around every register access",
        "option_c": "To force 32-bit floating-point promotion on 8-bit ports",
        "option_d": (
            "Because peripheral hardware or an ISR can modify `STATUS_REG` asynchronously, so "
            "`volatile` forbids the compiler from caching one read in a register and turning "
            "the `while` loop into an infinite loop"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Under `-O2`, a non-`volatile` polling loop reads the address once before the loop; "
            "`volatile` forces an actual load/store instruction on every C access."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "question_text": (
            "When an 8-bit AVR microcontroller executes a `CALL` / `RCALL` subroutine instruction, "
            "how are the return address and 16-bit Stack Pointer (`SP`) updated?"
        ),
        "code_snippet": None,
        "option_a": (
            "Hardware pushes the multi-byte return Program Counter onto SRAM at `SP` and "
            "decrements `SP`; `RET` increments `SP` and pops the return address back into `PC`"
        ),
        "option_b": "AVR stores the return address in `R0` without touching SRAM or `SP`",
        "option_c": "Hardware writes the return address to Flash page `0x0000`",
        "option_d": "`CALL` increments `SP` upward into peripheral I/O space",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The AVR hardware stack grows downward from the top of internal SRAM (`RAMEND`); "
            "unbalanced `PUSH`/`POP` inside a subroutine corrupts the return `PC` popped by `RET`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come327-mcu-architecture-assembly",
        "question_text": (
            "On a microprocessor with a 16-bit address bus `A15..A0`, an address decoder asserts "
            "active-low peripheral chip-select `CS_n = 0` iff `A15..A12 == 1101_2` and `A11 == 0`. "
            "Which hexadecimal address block maps to this peripheral?"
        ),
        "code_snippet": "CS_n = 0  <=>  (A15..A12 == 4'b1101) && (A11 == 1'b0)",
        "option_a": "0xD800 to 0xDFFF (2 KiB)",
        "option_b": "0xD000 to 0xDFFF (4 KiB)",
        "option_c": "0xB000 to 0xB7FF (2 KiB)",
        "option_d": "0xD000 to 0xD7FF (2 KiB)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`A15..A12 = 1101_2 = 0xD`, and fixing `A11 = 0` leaves `A10..A0` spanning `000_0000_0000_2` "
            "(`0x000`) through `111_1111_1111_2` (`0x7FF`), giving `0xD000..0xD7FF` (`2^11 = 2 KiB`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 327 Unit 2: come327-gpio-interrupts-timers (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "question_text": (
            "On an AVR ATmega328P, how do you configure pin `PB3` as a digital input with its "
            "internal pull-up resistor enabled, and which register reads the live pin voltage state?"
        ),
        "code_snippet": None,
        "option_a": "Set bit 3 in `DDRB`, clear bit 3 in `PORTB`, and read bit 3 of `PORTB`",
        "option_b": "Clear bit 3 in `DDRB`, set bit 3 in `PORTB`, and read bit 3 of `PINB`",
        "option_c": "Set bit 3 in `PINB` and read bit 3 of `DDRB`",
        "option_d": "Set bit 3 in both `DDRB` and `PORTB`, and read bit 3 of `PINB`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Clearing `DDRB3` selects input mode; writing `1` to `PORTB3` while in input mode "
            "activates the internal pull-up; `PINB` samples the actual physical pin pad."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "question_text": (
            "A tactile push-button connects MCU input pin `PD2` to `GND`, and a `10 kOhm` pull-up "
            "resistor connects `PD2` to `VCC = 5 V`. What logic states appear at `PD2` when the "
            "button is open (released) versus closed (pressed)?"
        ),
        "code_snippet": "VCC (5V) ---[10 kOhm]---+---> MCU Pin PD2\n                        |\n                     [Button]\n                        |\n                       GND",
        "option_a": "LOW (0) when released and HIGH (1) when pressed",
        "option_b": "Floating undefined state when released and HIGH (1) when pressed",
        "option_c": "HIGH (1) when released and LOW (0) when pressed",
        "option_d": "Short-circuit across `VCC` and `GND` when pressed",
        "correct_option": AnswerOption.C,
        "explanation": (
            "When open, zero DC input current means `PD2` sits at `VCC` (`HIGH`); when pressed, "
            "`PD2` ties directly to `GND` (`LOW`) while the `10 kOhm` resistor limits current to `0.5 mA`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "question_text": (
            "An ATmega328P clocked at `f_clk = 16 MHz` runs 16-bit Timer1 in CTC (Clear Timer on "
            "Compare Match) mode with prescaler `N = 64`, where `f_isr = f_clk / (N * (1 + OCR1A))`. "
            "Which `OCR1A` value produces an exact `1000 Hz` (`1.0 ms`) interrupt rate?"
        ),
        "code_snippet": "f_clk = 16,000,000 Hz,  N = 64,  target f_isr = 1000 Hz",
        "option_a": "OCR1A = 250",
        "option_b": "OCR1A = 999",
        "option_c": "OCR1A = 15999",
        "option_d": "OCR1A = 249",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`16,000,000 / 64 = 250,000` ticks/s; dividing by `1000 Hz` requires `250` timer counts "
            "(`0` through `249` inclusive), so `OCR1A = 250 - 1 = 249`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "question_text": (
            "Why is calling a busy-wait `delay_ms(50)` or slow blocking serial print inside an "
            "Interrupt Service Routine (`ISR`) an embedded systems anti-pattern?"
        ),
        "code_snippet": None,
        "option_a": (
            "Hardware typically masks interrupts upon ISR entry, so a blocking ISR inflates "
            "interrupt latency, drops incoming UART/timer events, and breaks real-time determinism"
        ),
        "option_b": "Because C compilers forbid reading `volatile` variables inside an `ISR`",
        "option_c": "Because an `ISR` executes at `1/16` of the main CPU clock frequency",
        "option_d": "Because `RET` instead of `RETI` is emitted whenever an `ISR` exceeds 10 lines",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Best practice is to capture hardware data, set a `volatile` flag or push to a "
            "ring buffer inside the ISR in microseconds, and defer heavy work to the main loop."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "question_text": (
            "A 16-bit MCU PWM timer receives `f_clk = 16 MHz` with prescaler `PSC = 15` (dividing "
            "by `PSC + 1 = 16`), auto-reload period `ARR = 999` (counting `0 .. 999`), and compare "
            "value `CCR1 = 250` (output HIGH while `CNT < CCR1`). What are the PWM frequency and duty cycle?"
        ),
        "code_snippet": "f_tick = f_clk / (PSC + 1),  Period = ARR + 1 = 1000 ticks,  HIGH = 250 ticks",
        "option_a": "16.0 kHz and 25.0% duty cycle",
        "option_b": "1.0 kHz and 25.0% duty cycle",
        "option_c": "1.0 kHz and 25.1% duty cycle",
        "option_d": "1.067 kHz and 75.0% duty cycle",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`f_tick = 16 MHz / 16 = 1.0 MHz`; `1000` ticks per cycle gives `f_pwm = 1.0 MHz / 1000 = 1.0 kHz`, "
            "and `CNT = 0..249` (`250` ticks) yields `250 / 1000 = 25.0%` duty cycle."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come327-gpio-interrupts-timers",
        "question_text": (
            "On an 8-bit AVR MCU, a timer ISR increments `volatile uint16_t ms_ticks;`. Why can "
            "`uint16_t now = ms_ticks;` in `main()` occasionally read a corrupted value (such as "
            "`0x0000` or `0x01FF` during `0x00FF -> 0x0100`), and how is it fixed?"
        ),
        "code_snippet": "volatile uint16_t ms_ticks; // incremented inside ISR(TIMER0_COMPA_vect)",
        "option_a": "Because `volatile` variables are cached in Flash; remove `volatile`",
        "option_b": "Because 8-bit timers cannot count past `127`; switch to `int8_t`",
        "option_c": (
            "An 8-bit CPU loads a 16-bit integer in two separate 8-bit instructions; if the ISR "
            "fires between the low-byte and high-byte loads, a torn read occurs unless `ms_ticks` "
            "is copied inside an atomic critical section (`ATOMIC_BLOCK` / `cli`..`SREG` restore)"
        ),
        "option_d": "Because `ISR` functions do not preserve general-purpose registers `R0`-`R31`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`volatile` guarantees memory reads are emitted, NOT multi-byte atomicity on an 8-bit "
            "datapath; temporarily disabling interrupts while copying the 2 bytes prevents torn reads."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 327 Unit 3: come327-uart-spi-i2c-adc (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "question_text": (
            "A UART link transmits continuously at `115,200` baud using `8N1` framing (`1` start bit, "
            "`8` data bits, no parity, `1` stop bit). What is the maximum raw payload data rate in bytes/second?"
        ),
        "code_snippet": "Baud = 115,200 bits/s,  Frame = 1 start + 8 data + 1 stop = 10 bits/byte",
        "option_a": "14,400 bytes/s",
        "option_b": "12,800 bytes/s",
        "option_c": "11,520 bytes/s",
        "option_d": "9,600 bytes/s",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Each 8-bit payload byte occupies `1 + 8 + 1 = 10` bit times on the wire, yielding "
            "`115,200 / 10 = 11,520` payload bytes/second."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "question_text": (
            "An ATmega328P `10-bit` ADC uses reference voltage `V_ref = 5.00 V` with transfer "
            "law `ADC = floor((V_in / V_ref) * 1024)`. What digital code is produced for `V_in = 1.25 V`?"
        ),
        "code_snippet": "N = 10 bits (1024 steps),  V_ref = 5.00 V,  V_in = 1.25 V",
        "option_a": "128",
        "option_b": "250",
        "option_c": "512",
        "option_d": "256",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`(1.25 V / 5.00 V) * 1024 = 0.25 * 1024 = 256`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "question_text": (
            "How do SPI and I2C compare in duplex capability, physical bus drivers, and target selection?"
        ),
        "code_snippet": None,
        "option_a": (
            "SPI is full-duplex push-pull (`SCLK`, `MOSI`, `MISO`, plus per-target `CS_n`), "
            "whereas I2C is half-duplex open-drain on two pull-up lines (`SDA`, `SCL`) using "
            "in-band 7-bit/10-bit slave addresses"
        ),
        "option_b": "I2C is full-duplex differential signaling while SPI is asynchronous two-wire",
        "option_c": "SPI requires pull-up resistors on `SCLK` and embeds 7-bit addresses in every byte",
        "option_d": "Both protocols lack a shared clock wire and rely on baud-rate matching",
        "correct_option": AnswerOption.A,
        "explanation": (
            "SPI achieves higher clock speeds via push-pull drivers and hardware `CS_n` lines, "
            "while I2C connects many sensors over just two open-drain wires using address frames."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "question_text": (
            "On an I2C bus, how does an addressed peripheral signal a positive `ACK` on the "
            "9th `SCL` clock pulse immediately following an 8-bit address/data byte?"
        ),
        "code_snippet": None,
        "option_a": "By driving `SCL` to `+12 V`",
        "option_b": (
            "The transmitter releases `SDA` while the receiver actively pulls open-drain `SDA` "
            "LOW across the 9th `SCL` high pulse"
        ),
        "option_c": "By leaving `SDA` floating HIGH across the 9th `SCL` pulse",
        "option_d": "By toggling `CS_n` twice",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Leaving `SDA` HIGH during the 9th clock pulse indicates `NACK` (no device present "
            "or receiver full); pulling `SDA` LOW acknowledges byte reception (`ACK`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "question_text": (
            "Under standard SPI Mode 0 (`CPOL = 0, CPHA = 0`), what is the idle state of `SCLK` "
            "and on which clock edge are `MOSI`/`MISO` bits sampled?"
        ),
        "code_snippet": "SPI Mode 0: CPOL = 0, CPHA = 0",
        "option_a": "`SCLK` idles LOW (`CPOL = 0`) and data is sampled on the leading rising edge (`CPHA = 0`)",
        "option_b": "`SCLK` idles HIGH and data is sampled on the leading falling edge",
        "option_c": "`SCLK` idles LOW and data is sampled on the trailing falling edge",
        "option_d": "`SCLK` idles HIGH and data is sampled on the trailing rising edge",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`CPOL = 0` sets idle clock LOW, and `CPHA = 0` samples data on the first (leading, "
            "LOW-to-HIGH) clock transition while shifting new bits on the trailing falling edge."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come327-uart-spi-i2c-adc",
        "question_text": (
            "An ATmega328P at `f_clk = 16.0 MHz` uses normal `16x` UART oversampling where "
            "`BAUD = f_clk / (16 * (UBRR0 + 1))`. Which integer `UBRR0` best approximates "
            "`9600` baud, and what actual baud rate does it generate?"
        ),
        "code_snippet": "f_clk = 16,000,000 Hz,  target BAUD = 9600",
        "option_a": "UBRR0 = 104, producing 9523.8 baud (-0.79% error)",
        "option_b": "UBRR0 = 207, producing 9615.4 baud (+0.16% error)",
        "option_c": "UBRR0 = 51, producing 9600.0 baud (0.00% error)",
        "option_d": "UBRR0 = 103, producing 9615.4 baud (+0.16% error)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`16,000,000 / (16 * 9600) - 1 = 104.167 - 1 = 103.167 -> UBRR0 = 103`; actual baud "
            "is `1,000,000 / 104 = 9615.38` (`+0.16%` mismatch, well within UART's `~2%` framing budget)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 361 Unit 1: come361-processes-threads-scheduling (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "question_text": (
            "Within a multithreaded process, which execution state is shared across sibling "
            "threads versus kept private per thread?"
        ),
        "code_snippet": None,
        "option_a": (
            "Code, global variables, heap memory, and open file descriptors are shared, while "
            "each thread maintains its own private stack, program counter, and CPU registers"
        ),
        "option_b": "Stacks and registers are shared, while heap allocations are isolated per thread",
        "option_c": "Threads never share virtual address translations (page tables)",
        "option_d": "Open file descriptors are private to the main thread only",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Sharing the address space and file table makes thread creation and IPC lightweight, "
            "while per-thread stacks and register contexts support independent call chains."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "question_text": (
            "When a POSIX process executes `pid_t pid = fork();` and child creation succeeds, "
            "what return values do the parent and child receive in `pid`?"
        ),
        "code_snippet": "pid_t pid = fork();",
        "option_a": "`0` in the parent and the parent's PID in the child",
        "option_b": "The child's positive PID in the parent and `0` in the child",
        "option_c": "`1` in both parent and child",
        "option_d": "The child's positive PID in both parent and child",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`fork()` returns the new child's PID (`> 0`) to the parent so it can track/`waitpid()` "
            "for the child, and `0` to the child (which can call `getppid()` if needed)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "question_text": (
            "Compute the average turnaround time (`Completion - Arrival`) of the three jobs "
            "below under preemptive Shortest Remaining Time First (`SRTF`) CPU scheduling."
        ),
        "code_snippet": (
            "Job   Arrival (ms)   CPU Burst (ms)\n"
            "P1         0               7\n"
            "P2         2               4\n"
            "P3         4               1"
        ),
        "option_a": "8.0 ms",
        "option_b": "7.0 ms",
        "option_c": "6.0 ms",
        "option_d": "4.0 ms",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`P1` runs `0..2` (`rem=5`), `P2` preempts `2..4` (`rem=2`), `P3` preempts `4..5` (`C=5, TAT=1`), "
            "`P2` finishes `5..7` (`C=7, TAT=5`), and `P1` finishes `7..12` (`C=12, TAT=12`): `(12 + 5 + 1) / 3 = 6.0 ms`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "question_text": (
            "In Round-Robin (`RR`) scheduling with quantum `q` and context-switch cost `c`, "
            "what trade-off governs the choice of `q`?"
        ),
        "code_snippet": None,
        "option_a": "Smaller `q` always reduces both response time and total turnaround time to zero",
        "option_b": "Larger `q` guarantees optimal average turnaround time equivalent to SRTF",
        "option_c": "`RR` suffers starvation whenever `q` is finite",
        "option_d": (
            "Very large `q` degenerates into FCFS with sluggish interactive response, whereas "
            "very small `q` wastes a large fraction `c / (q + c)` of CPU cycles switching contexts"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Practical OS schedulers size `q` (e.g., `10–20 ms`) to keep interactive response "
            "snappy while amortizing `c` (`~1–10 us`) to `< 1%` overhead."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "question_text": (
            "In OSTEP's Multi-Level Feedback Queue (`MLFQ`), why are cumulative allotment "
            "accounting at each priority queue and periodic global priority boosts both essential?"
        ),
        "code_snippet": None,
        "option_a": (
            "Cumulative CPU accounting stops a job from gaming top priority via strategic tiny I/Os "
            "just before slice end, while periodic boosts prevent long-running jobs from starving"
        ),
        "option_b": "Because MLFQ requires processes to declare exact future CPU burst lengths upfront",
        "option_c": "To ensure I/O-bound interactive threads always stay in the lowest-priority queue",
        "option_d": "To disable preemption on multicore processors",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Without cumulative accounting, yielding at `99%` of `q` keeps a hog at top priority; "
            "without periodic priority boosts (`S`), interactive bursts can starve batch jobs forever."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come361-processes-threads-scheduling",
        "question_text": (
            "Assuming every `fork()` succeeds and no process terminates early, how many total "
            "processes exist after executing the loop below?"
        ),
        "code_snippet": (
            "for (int i = 0; i < 3; i++) {\n"
            "    fork();\n"
            "}"
        ),
        "option_a": "3 total processes",
        "option_b": "4 total processes",
        "option_c": "6 total processes",
        "option_d": "8 total processes (1 initial parent plus 7 created descendants)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Each iteration doubles the number of active processes executing the remaining "
            "iterations: `1 -> 2 -> 4 -> 8` (`2^3 = 8`)."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 361 Unit 2: come361-synchronization-deadlock (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "come361-synchronization-deadlock",
        "question_text": (
            "Which three properties must any valid solution to the Critical-Section Problem satisfy?"
        ),
        "code_snippet": None,
        "option_a": "Mutual exclusion, busy waiting, and priority inversion",
        "option_b": "Mutual exclusion, progress, and bounded waiting",
        "option_c": "Atomicity, circular wait, and no preemption",
        "option_d": " paging, segmentation, and swapping",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Only one thread may execute in the critical section at once (mutual exclusion), "
            "entry selection cannot stall indefinitely when free (progress), and waiting threads "
            "cannot be bypassed unboundedly (bounded waiting)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "question_text": (
            "What are Coffman's four necessary conditions that must hold simultaneously for a "
            "resource deadlock to occur?"
        ),
        "code_snippet": None,
        "option_a": "Race condition, starvation, priority inversion, and livelock",
        "option_b": "Mutual exclusion, preemption, safe sequence, and bounded waiting",
        "option_c": "Mutual exclusion, hold and wait, no preemption, and circular wait",
        "option_d": "Spinning, context switching, page faulting, and thrashing",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Deadlock prevention works by structurally negating at least one of these four "
            "Coffman conditions (most commonly `circular wait` or `hold and wait`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "question_text": (
            "In a bounded-buffer Producer-Consumer implementation (`empty = N`, `full = 0`, "
            "`mutex = 1`), what defect arises when the producer acquires `mutex` BEFORE `empty`?"
        ),
        "code_snippet": (
            "sem_wait(&mutex);\n"
            "sem_wait(&empty);\n"
            "put(item);\n"
            "sem_post(&mutex);\n"
            "sem_post(&full);"
        ),
        "option_a": "Two producers can write into the same buffer slot simultaneously",
        "option_b": "The code works identically but runs slightly slower",
        "option_c": "`full` overflows past `N`",
        "option_d": (
            "When the buffer is full (`empty == 0`), the producer sleeps in `sem_wait(&empty)` "
            "while holding `mutex`, deadlocking consumers that need `mutex` to drain an item"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Counting semaphores (`empty`/`full`) must always be waited on OUTSIDE the binary "
            "`mutex` lock so a sleeping thread never holds the mutual-exclusion lock."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "question_text": (
            "With POSIX condition variables (`pthread_cond_wait(&cv, &mtx)`), why must threads "
            "re-check the state predicate in a `while (!ready)` loop instead of `if (!ready)`?"
        ),
        "code_snippet": (
            "pthread_mutex_lock(&mtx);\n"
            "while (count == 0) {\n"
            "    pthread_cond_wait(&cv, &mtx);\n"
            "}"
        ),
        "option_a": (
            "Under Mesa semantics, another thread may run and consume the item before the woken "
            "thread re-acquires `mtx`, and OS implementations permit spurious wakeups"
        ),
        "option_b": "Because `pthread_cond_wait` never releases `mtx` while sleeping",
        "option_c": "Because C syntax forbids `if` statements inside critical sections",
        "option_d": "Because `pthread_cond_signal` terminates the calling thread",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Waking from `pthread_cond_wait` is only a hint that the state *might* be ready; "
            "`while` re-verifies the invariant after `mtx` is re-acquired."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "question_text": (
            "A system has `10` total instances of resource `R`. Current `(Alloc, Max)` for three "
            "processes are `P0: (3, 9)`, `P1: (2, 4)`, `P2: (2, 7)`, leaving `Available = 3`. "
            "Using Banker's safety algorithm, is the state safe?"
        ),
        "code_snippet": (
            "Total = 10, Available = 3\n"
            "P0: Alloc = 3, Max = 9  (Need = 6)\n"
            "P1: Alloc = 2, Max = 4  (Need = 2)\n"
            "P2: Alloc = 2, Max = 7  (Need = 5)"
        ),
        "option_a": "Unsafe; no process can finish with `Available = 3`",
        "option_b": "Safe, with unique safe completion sequence `<P1, P2, P0>`",
        "option_c": "Safe, with safe completion sequence `<P0, P1, P2>`",
        "option_d": "Unsafe, because `Max(P0) + Max(P1) + Max(P2) = 20 > 10`",
        "correct_option": AnswerOption.B,
        "explanation": (
            "`Work = 3` satisfies only `Need(P1) = 2` -> `P1` finishes (`Work = 3 + 2 = 5`), "
            "which satisfies `Need(P2) = 5` -> `P2` finishes (`Work = 5 + 2 = 7`), which "
            "satisfies `Need(P0) = 6` -> `<P1, P2, P0>`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come361-synchronization-deadlock",
        "question_text": (
            "In `transfer(Account *a, Account *b, int amt)` where two threads concurrently call "
            "`transfer(X, Y, 10)` and `transfer(Y, X, 20)`, which technique eliminates circular-wait deadlock?"
        ),
        "code_snippet": None,
        "option_a": "Replace mutexes with non-atomic global booleans",
        "option_b": "Call `sleep(1)` between locking `a->mtx` and `b->mtx`",
        "option_c": (
            "Acquire the two mutexes in a strict global total order (e.g., lock the lower "
            "`account_id` first, then the higher `account_id`, handling `a == b` safely)"
        ),
        "option_d": "Unlock `a->mtx` before updating `a->balance`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Global lock ordering guarantees no cycle can form in the resource-allocation graph, "
            "breaking Coffman's circular-wait condition."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 361 Unit 3: come361-virtual-memory-filesystems (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "question_text": (
            "How does fixed-size virtual-memory paging affect external and internal memory fragmentation?"
        ),
        "code_snippet": None,
        "option_a": "Paging eliminates internal fragmentation but suffers severe external fragmentation",
        "option_b": "Paging requires every process's physical frames to be contiguous in RAM",
        "option_c": (
            "Paging eliminates external fragmentation (any free frame backs any virtual page), "
            "leaving only bounded internal fragmentation in the partially filled last page of a region"
        ),
        "option_d": "Paging doubles both internal and external fragmentation compared with variable partitions",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Fixed-size page frames match fixed-size virtual pages `1:1`, so free frames never "
            "become unusable due to non-contiguity."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "question_text": (
            "Main-memory access time is `100 ns` and servicing a demand-paging page fault averages "
            "`8 ms` (`8,000,000 ns`). At page-fault rate `p = 10^(-5)`, what is the Effective "
            "Access Time `EAT = (1 - p) * 100 ns + p * 8,000,000 ns`?"
        ),
        "code_snippet": "t_mem = 100 ns,  t_fault = 8,000,000 ns,  p = 0.00001",
        "option_a": "100.08 ns",
        "option_b": "108 ns",
        "option_c": "900 ns",
        "option_d": "Approx. 180 ns (`100 + 80 ns`)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`10^(-5) * 8,000,000 ns = 80 ns`, so `EAT = 99.999 + 80 ≈ 180 ns`—showing how "
            "dramatically even tiny page-fault rates dominate memory performance."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "question_text": (
            "Simulate Least Recently Used (`LRU`) page replacement on `3` initially empty frames "
            "for the reference string `1, 2, 3, 4, 1, 2, 5, 1, 2, 3`. How many page faults occur "
            "and which pages remain resident at the end?"
        ),
        "code_snippet": "Frames = 3 (empty),  Reference string: 1, 2, 3, 4, 1, 2, 5, 1, 2, 3",
        "option_a": "8 page faults; final resident pages `{1, 2, 3}`",
        "option_b": "6 page faults; final resident pages `{1, 2, 5}`",
        "option_c": "9 page faults; final resident pages `{2, 3, 5}`",
        "option_d": "10 page faults; final resident pages `{3, 4, 5}`",
        "correct_option": AnswerOption.A,
        "explanation": (
            "The first 7 references (`1,2,3,4,1,2,5`) all miss (`7` faults, leaving `{1,2,5}`); "
            "`1` and `2` then hit (making `5` the LRU page), and final `3` evicts `5` (`8`th fault -> `{1,2,3}`)."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "question_text": (
            "Why is `LRU` immune to Belady's Anomaly (fault rate increasing when more physical "
            "frames are added), whereas `FIFO` replacement can exhibit it?"
        ),
        "code_snippet": None,
        "option_a": "Because `LRU` evicts the page with the highest virtual page number",
        "option_b": (
            "Because `LRU` is a stack algorithm satisfying the inclusion property: at every step "
            "the `k` most recently used pages are a subset of the `k + 1` most recently used pages"
        ),
        "option_c": "Because `FIFO` requires hardware reference bits on every PTE",
        "option_d": "Because `LRU` never evicts modified (dirty) pages",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Any replacement policy with the stack inclusion property (`LRU`, `OPT`, `LFU`) "
            "guarantees monotonically non-increasing misses as frame count grows."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "question_text": (
            "What causes virtual-memory thrashing, and how does Denning's Working-Set controller "
            "resolve it?"
        ),
        "code_snippet": None,
        "option_a": (
            "When the sum of active processes' working-set sizes exceeds total physical frames, "
            "processes steal frames from each other and spend nearly all time paging; suspending "
            "processes until `sum(WSS_i) <= total_frames` restores throughput"
        ),
        "option_b": "Increasing the degree of multiprogramming cures thrashing by keeping the CPU busy",
        "option_c": "Thrashing occurs only when swap space is stored on NVMe SSDs",
        "option_d": "Reducing page size to 1 byte eliminates thrashing without page-table overhead",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Adding more processes during thrashing worsens frame contention; medium-term swap "
            "admission must keep aggregate locality demand within physical RAM."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come361-virtual-memory-filesystems",
        "question_text": (
            "A UNIX-style inode stores `12` direct block pointers, `1` single-indirect pointer, "
            "and `1` double-indirect pointer (no triple-indirect), using `4 KiB` (`4096 B`) disk "
            "blocks and `4-byte` block pointers. What is the maximum file size supported?"
        ),
        "code_snippet": "Block = 4 KiB, Ptr = 4 B (1024 ptrs/block); 12 direct + 1 single + 1 double",
        "option_a": "4 MiB + 48 KiB",
        "option_b": "1 GiB + 4 MiB + 48 KiB",
        "option_c": "16 GiB + 16 MiB + 48 KiB",
        "option_d": "4 GiB + 4 MiB + 48 KiB",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Each indirect block holds `4096 / 4 = 1024` pointers: direct = `12 * 4 KiB = 48 KiB`, "
            "single-indirect = `1024 * 4 KiB = 4 MiB`, double-indirect = `1024^2 * 4 KiB = 4 GiB`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 381 Unit 1: come381-er-relational-model (6Q: A, C, D, D, A, C) ---
    {
        "topic_slug": "come381-er-relational-model",
        "question_text": (
            "In the relational model, how are a superkey, a candidate key, and a primary key related?"
        ),
        "code_snippet": None,
        "option_a": (
            "A candidate key is a minimal superkey (no proper subset uniquely identifies tuples), "
            "and the primary key is the candidate key designated to enforce entity integrity (`NOT NULL`)"
        ),
        "option_b": "Every superkey is minimal, whereas candidate keys allow duplicate rows",
        "option_c": "A relation may have at most one candidate key",
        "option_d": "Primary keys permit `NULL` attribute values so long as at least one column is non-null",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Adding extraneous attributes to a candidate key yields a non-minimal superkey; "
            "entity integrity requires every attribute of the chosen primary key to be `NOT NULL`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "question_text": (
            "What invariant does a `FOREIGN KEY (dept_id) REFERENCES Departments(dept_id)` "
            "referential-integrity constraint enforce on table `Courses`?"
        ),
        "code_snippet": None,
        "option_a": "`dept_id` must be unique across all rows of `Courses`",
        "option_b": "`Departments` cannot contain any row that is not yet referenced by `Courses`",
        "option_c": (
            "Every non-`NULL` `dept_id` value appearing in `Courses` must match an existing "
            "`dept_id` primary-key tuple in `Departments`"
        ),
        "option_d": "Deleting a row from `Courses` automatically deletes its parent `Departments` row",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Referential integrity prevents dangling foreign-key references from child (`Courses`) "
            "rows to non-existent parent (`Departments`) rows."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "question_text": (
            "In ER-to-relational schema mapping, how should a many-to-many (`M:N`) binary "
            "relationship `Enrolls` with descriptive attribute `grade` between `Student(sid)` "
            "and `Course(cid)` be translated without redundancy?"
        ),
        "code_snippet": "[Student (sid)] ---M--- <Enrolls (grade)> ---N--- [Course (cid)]",
        "option_a": "Add a comma-separated `course_ids` string column inside `Student`",
        "option_b": "Place `sid` and `grade` as nullable columns directly inside `Course`",
        "option_c": "Place `cid` and `grade` as primary-key columns inside `Student`",
        "option_d": (
            "Create a separate junction relation `Enrolls(sid, cid, grade)` with composite "
            "primary key `(sid, cid)` and foreign keys referencing `Student` and `Course`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Merging an `M:N` relationship into either entity table either violates `1NF` "
            "(repeating groups) or duplicates entity attributes across enrollments."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "question_text": (
            "In an ER diagram, `Classroom(room_no, capacity)` is modeled as a weak entity "
            "identified by owner entity `Building(bldg_code)`. How is `Classroom`'s relational "
            "primary key formed?"
        ),
        "code_snippet": "[Building (bldg_code)] ===1=== <<Has>> ===N=== [[Classroom (room_no, capacity)]]",
        "option_a": "`room_no` alone, with `bldg_code` stored only in `Building`",
        "option_b": "`capacity` combined with `room_no`",
        "option_c": "Weak entities cannot be mapped to relational tables",
        "option_d": (
            "Composite primary key `(bldg_code, room_no)`, where `bldg_code` is also a "
            "`FOREIGN KEY REFERENCES Building(bldg_code) ON DELETE CASCADE`"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Because `room_no` (e.g., `'101'`) is only a partial discriminator within a building, "
            "global uniqueness requires combining the owner's primary key with the discriminator."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "question_text": (
            "Given `Students(sid, name, dept)` and `Takes(sid, cid, year)`, which relational "
            "algebra rewrite of `pi_{name}(sigma_{dept='COME' AND year=2026}(Students bowtie Takes))` "
            "preserves exact equivalence while pushing selections down to reduce join input sizes?"
        ),
        "code_snippet": "Query: pi_{name}( sigma_{dept='COME' ^ year=2026}( Students |x| Takes ) )",
        "option_a": "pi_{name}( (sigma_{dept='COME'}(Students)) |x| (sigma_{year=2026}(Takes)) )",
        "option_b": "(pi_{name}(Students)) |x| (pi_{year}(Takes))",
        "option_c": "sigma_{dept='COME'}( pi_{name}(Students) ) |x| Takes",
        "option_d": "Students - sigma_{year=2026}(Takes)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Selection distributes across natural join when predicates reference attributes of "
            "single inputs (`dept` in `Students`, `year` in `Takes`), whereas projecting `name` "
            "before joining (`B`/`C`) drops the join key `sid`!"
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come381-er-relational-model",
        "question_text": (
            "Given relations `Completed(sid, course_code)` and `CoreCourses(course_code)`, what "
            "does relational division `Completed ÷ CoreCourses` return, and which primitive "
            "expression implements `R(A, B) ÷ S(B)`?"
        ),
        "code_snippet": "Completed(sid, course_code)  ÷  CoreCourses(course_code)",
        "option_a": "Every `sid` who completed at least one course in `CoreCourses`, via `pi_A(R |x| S)`",
        "option_b": "Every `sid` who completed zero courses in `CoreCourses`, via `pi_A(R) - pi_A(R |x| S)`",
        "option_c": (
            "Every `sid` who completed ALL courses in `CoreCourses`, via "
            "`pi_A(R) - pi_A((pi_A(R) x S) - R)`"
        ),
        "option_d": "The Cartesian product of `Completed` and `CoreCourses`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`(pi_A(R) x S) - R` generates all `(sid, required_course)` pairs that are MISSING "
            "from `Completed`; subtracting those disqualified `sid`s from `pi_A(R)` leaves universal matches."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 381 Unit 3: come381-normalization-transactions-indexing (6Q: A, C, D, D, A, D) ---
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "question_text": (
            "Which `ACID` property guarantees that once a database transaction commits, its "
            "effects persist across subsequent power failures or OS crashes (typically enforced "
            "via Write-Ahead Logging `WAL`)?"
        ),
        "code_snippet": None,
        "option_a": "Durability",
        "option_b": "Atomicity",
        "option_c": "Isolation",
        "option_d": "Consistency",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Durability flushes redo log records to non-volatile storage before acknowledging "
            "`COMMIT`; Atomicity handles all-or-nothing rollback on abort."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "question_text": (
            "Why is a `B+ Tree` index strongly preferred over a static/extensible hash index "
            "for evaluating `WHERE score BETWEEN 70 AND 95 ORDER BY score`?"
        ),
        "code_snippet": "SELECT student_id, score FROM attempts WHERE score BETWEEN 70 AND 95 ORDER BY score;",
        "option_a": "Hash indexes cannot index numeric columns",
        "option_b": "B+ Trees require `O(1)` worst-case comparisons regardless of table size `N`",
        "option_c": (
            "B+ Tree leaf pages keep keys sorted and linked sequentially, supporting `O(log_F N + K)` "
            "range scans without sorting, whereas hash functions destroy key ordering"
        ),
        "option_d": "B+ Trees store data exclusively in CPU L1 cache",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Hash indexes support equality (`=`) probes well, but range (`BETWEEN`, `<`, `>`) and "
            "prefix/ordered scans require sorted leaf sibling chains as provided by a B+ Tree."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "question_text": (
            "Consider relation `R(A, B, C, D)` with functional dependencies "
            "`F = { A -> B, B -> C, C -> A }`. What is the complete set of candidate keys of `R`?"
        ),
        "code_snippet": "R(A, B, C, D),   F = { A -> B,  B -> C,  C -> A }",
        "option_a": "{ A }",
        "option_b": "{ ABC }",
        "option_c": "{ ABCD }",
        "option_d": "{ AD, BD, CD }",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Attribute `D` never appears on any RHS so `D` must be in every candidate key; "
            "combining `D` with any one of `A`, `B`, or `C` closes to `{A, B, C, D}` minimally."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "question_text": (
            "Relation `R(Student, Course, Instructor)` satisfies `F = { {Student, Course} -> Instructor, "
            "Instructor -> Course }`. What is the highest normal form satisfied by `R`?"
        ),
        "code_snippet": "F = { {Student, Course} -> Instructor,  Instructor -> Course }",
        "option_a": "BCNF",
        "option_b": "1NF only (violates 2NF)",
        "option_c": "2NF only (violates 3NF)",
        "option_d": "3NF, but NOT BCNF",
        "correct_option": AnswerOption.D,
        "explanation": (
            "Candidate keys are `{Student, Course}` and `{Student, Instructor}`, so `Course` is "
            "a prime attribute; `Instructor -> Course` satisfies `3NF` (prime RHS) but violates "
            "`BCNF` because `Instructor` alone is not a superkey."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "question_text": (
            "Analyze the interleaved two-transaction schedule `S: r1(X), w2(X), r2(Y), w1(Y)`. "
            "Is `S` conflict-serializable?"
        ),
        "code_snippet": "Schedule S:  r1(X)  ->  w2(X)  ->  r2(Y)  ->  w1(Y)",
        "option_a": (
            "No; conflict `r1(X) -> w2(X)` adds precedence edge `T1 -> T2` while `r2(Y) -> w1(Y)` "
            "adds `T2 -> T1`, creating cycle `T1 <-> T2`"
        ),
        "option_b": "Yes; it is conflict-equivalent to serial order `T1` followed by `T2`",
        "option_c": "Yes; it is conflict-equivalent to serial order `T2` followed by `T1`",
        "option_d": "Yes, because neither transaction writes the same variable twice",
        "correct_option": AnswerOption.A,
        "explanation": (
            "A schedule is conflict-serializable iff its conflict precedence graph is acyclic; "
            "here `T1 -> T2` on `X` and `T2 -> T1` on `Y` form a 2-cycle."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come381-normalization-transactions-indexing",
        "question_text": (
            "Why do database engines enforce Strict Two-Phase Locking (`Strict 2PL`, holding all "
            "exclusive write locks until `COMMIT`/`ABORT`) instead of basic 2PL?"
        ),
        "code_snippet": None,
        "option_a": "Because Strict 2PL guarantees deadlocks can never occur",
        "option_b": "Because basic 2PL does not guarantee conflict serializability",
        "option_c": "Because Strict 2PL allows uncommitted dirty reads for higher throughput",
        "option_d": (
            "Releasing write locks early in basic 2PL lets other transactions read uncommitted "
            "data, risking cascading rollbacks on abort; holding exclusive locks until commit/abort "
            "guarantees strict, cascadeless schedules"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Strict 2PL ensures no transaction ever reads or overwrites an uncommitted item "
            "written by another active transaction, making recovery clean and cascadeless."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
