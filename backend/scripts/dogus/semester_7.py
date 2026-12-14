"""Semester 7 Doğuş University Computer Engineering curriculum seed data.

Covers the new Semester 7 technical compulsory course in the `curYil=3146` plan:
  - COME 435 Control Systems Engineering (transfer functions/block diagrams, 2nd-order transient & Routh-Hurwitz, Root Locus & PID)
  (Note: COME 411 Computer Networks in Semester 7 reuses legacy `net-osi-tcpip`, `net-ip-routing`, `net-transport-security`.)
"""

from app.core.enums import AnswerOption, ContentType, DifficultyLevel, SupportedLanguage
from scripts.seed_types import QuestionSeed, ResourceSeed, TopicSeed

TOPICS: list[TopicSeed] = [
    # --- COME 435: Control Systems Engineering (1711..1713) ---
    {
        "slug": "come435-transfer-functions-block-diagrams",
        "name": "COME 435: s-Domain Plant Modeling, Transfer Functions & Block Diagrams",
        "description": (
            "Open-loop vs closed-loop feedback architectures, Laplace transfer functions from "
            "ODEs and state-space `(A, B, C, D)`, block-diagram reduction, disturbance "
            "sensitivity, and Final Value Theorem preconditions."
        ),
        "display_order": 1711,
        "prereqs": ["math214-laplace-systems"],
    },
    {
        "slug": "come435-time-response-routh-stability",
        "name": "COME 435: Transient Specifications, Steady-State Error & Routh-Hurwitz Stability",
        "description": (
            "First- and second-order underdamped step responses (`omega_n`, `zeta`, `%OS`, "
            "settling time `T_s`), System Type (`K_p`, `K_v`, `K_a`) steady-state tracking "
            "errors, s-plane pole stability, and Routh-Hurwitz arrays."
        ),
        "display_order": 1712,
        "prereqs": ["come435-transfer-functions-block-diagrams"],
    },
    {
        "slug": "come435-root-locus-pid-control",
        "name": "COME 435: Root-Locus Analysis & PID Feedback Controller Design",
        "description": (
            "Angle and magnitude conditions, Evans root-locus sketching rules (asymptotes, "
            "centroid, breakaway points, imaginary-axis crossings), pole-placement PD/PID "
            "synthesis, integrator anti-windup, and derivative noise filtering."
        ),
        "display_order": 1713,
        "prereqs": ["come435-time-response-routh-stability"],
    },
]

RESOURCES: list[ResourceSeed] = [
    # --- COME 435 Unit 1: come435-transfer-functions-block-diagrams (5 EN + 2 TR) ---
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "title": "Brian Douglas Control Systems Lectures: Open-Loop vs. Closed-Loop Feedback",
        "description": (
            "Explains why negative feedback desensitizes systems to plant uncertainty and "
            "rejects external disturbances."
        ),
        "external_url": "https://www.youtube.com/watch?v=O-OqgFE9SD4",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 14,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "title": "Brian Douglas Control Systems Lectures: Laplace Transfer Functions, Poles & Zeros",
        "description": (
            "Derives `G(s) = Y(s) / U(s)` under zero initial conditions and interprets s-plane "
            "pole and zero locations."
        ),
        "external_url": "https://www.youtube.com/watch?v=RJleGwXorUk",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 16,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "title": "Control Systems Open Textbook: Block Diagram Algebra & Feedback Reduction",
        "description": (
            "Covers cascade, parallel, summing-junction relocation, and closed-loop `G / (1 + GH)` "
            "simplification rules."
        ),
        "external_url": "https://en.wikibooks.org/wiki/Control_Systems/Block_Diagrams",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "title": "Åström & Murray *Feedback Systems*: Dynamical Modeling & State-Space / Transfer Functions",
        "description": (
            "Caltech/Princeton open-access control engineering textbook bridging state-space "
            "models `(A, B, C, D)` and frequency-domain transfer functions."
        ),
        "external_url": "https://fbsbook.org/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "title": "MIT 2.004 Dynamics and Control II Problem Sets: Modeling & Block Reduction",
        "description": (
            "MIT engineering assignments modeling DC motors, RLC networks, and multi-loop "
            "feedback block diagrams."
        ),
        "external_url": "https://ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "title": "Prof. Coşku Kasnakoğlu ELE 301 Kontrol Sistemleri 1: Açık ve Kapalı Çevrim Sistemler",
        "description": (
            "Geri beslemeli kontrol sistemlerinin temel bileşenlerini ve modelleme yaklaşımını "
            "anlatan Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=axM8c2SDskU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 30,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "title": "Kontrol Sistemleri: Transfer Fonksiyonları ve Blok Diyagram İndirgeme",
        "description": (
            "Laplace uzayında transfer fonksiyonu eldesi ve seri/paralel/geri-beslemeli "
            "blok indirgeme kurallarını çözen Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=oUYci30kZ-Y",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 24,
    },
    # --- COME 435 Unit 2: come435-time-response-routh-stability (5 EN + 2 TR) ---
    {
        "topic_slug": "come435-time-response-routh-stability",
        "title": "Brian Douglas Control Systems: Routh-Hurwitz Criterion Introduction",
        "description": (
            "Shows how to test closed-loop polynomial stability and count right-half-plane "
            "poles without factoring high-order polynomials."
        ),
        "external_url": "https://www.youtube.com/watch?v=WBCZBOB3LCA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "title": "Brian Douglas Control Systems: Routh-Hurwitz Special Cases & Marginal Oscillation",
        "description": (
            "Handles first-column epsilon substitution and auxiliary-polynomial differentiation "
            "for imaginary-axis root pairs."
        ),
        "external_url": "https://www.youtube.com/watch?v=oMmUPvn6lP8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 15,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "title": "Control Systems Open Textbook: Routh-Hurwitz Array & Stability Gain Bounds",
        "description": (
            "Step-by-step determinant rules for building Routh tables and solving parametric "
            "`K` stability inequalities."
        ),
        "external_url": "https://en.wikibooks.org/wiki/Control_Systems/Routh-Hurwitz_Criterion",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "title": "MIT 2.004 Dynamics and Control II Lecture Notes: Second-Order Transient & Steady-State Error",
        "description": (
            "Relates pole geometry (`sigma = zeta * omega_n`, `omega_d`) to peak time, percent "
            "overshoot, settling time, and System Type error constants."
        ),
        "external_url": "https://ocw.mit.edu/courses/2-004-dynamics-and-control-ii-spring-2008/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "title": "MIT 16.30 Feedback Control Systems Assignments: Transient Specs & Stability",
        "description": (
            "Aerospace and control problem sets on second-order step specs, Routh stability "
            "ranges, and steady-state tracking."
        ),
        "external_url": "https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 40,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "title": "Prof. Coşku Kasnakoğlu ELE 301 Kontrol Sistemleri 2: Sistem Tepkisi ve Kararlılık",
        "description": (
            "Zaman tanım bölgesi geçici/kalıcı hal tepkisi ve kararlılık kavramlarını "
            "anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=cOuis3B71d0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 32,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "title": "Kontrol Sistemleri: Routh-Hurwitz Kararlılık Tablosu Örnek Soru Çözümleri",
        "description": (
            "Karakteristik denklemden Routh tablosu kurulumu, işaret değişimleri ve kararlı `K` "
            "aralığı bulma işlemlerini çözen Türkçe video."
        ),
        "external_url": "https://www.youtube.com/watch?v=aypfIkKWWa8",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 20,
    },
    # --- COME 435 Unit 3: come435-root-locus-pid-control (5 EN + 2 TR) ---
    {
        "topic_slug": "come435-root-locus-pid-control",
        "title": "Brian Douglas Control Systems: What Is PID Control? (Part 1)",
        "description": (
            "Intuitive walkthrough of Proportional, Integral, and Derivative control actions "
            "on tracking error, overshoot, and disturbance rejection."
        ),
        "external_url": "https://www.youtube.com/watch?v=wkfEZmsQqiA",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 12,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "title": "Brian Douglas Control Systems: Sketching the Root Locus Step by Step",
        "description": (
            "Derives real-axis locus segments, asymptote angles, centroid `sigma_a`, and "
            "breakaway/break-in equations."
        ),
        "external_url": "https://www.youtube.com/watch?v=eTVddYCeiKI",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 17,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "title": "Control Systems Open Textbook: Angle/Magnitude Conditions & Root-Locus Rules",
        "description": (
            "Summarizes Evans's closed-loop trajectory rules as loop gain `K` varies from `0` "
            "to `infinity`."
        ),
        "external_url": "https://en.wikibooks.org/wiki/Control_Systems/Root_Locus",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 25,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "title": "MIT 16.30 Feedback Control Lecture Notes: Root Locus, Lead-Lag & PID Compensation",
        "description": (
            "Advanced design notes placing closed-loop poles via PD/PID zeros, lead/lag "
            "compensators, and anti-windup."
        ),
        "external_url": "https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/pages/lecture-notes/",
        "content_type": ContentType.ARTICLE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "title": "MIT 2.14 Analysis and Design of Feedback Control Systems: Root-Locus & PID Problem Sets",
        "description": (
            "Design exercises on sketching root loci, computing breakaway gains, and tuning "
            "PID compensators to meet overshoot/settling specs."
        ),
        "external_url": "https://ocw.mit.edu/courses/2-14-analysis-and-design-of-feedback-control-systems-spring-2014/pages/assignments/",
        "content_type": ContentType.EXERCISE,
        "difficulty": DifficultyLevel.ADVANCED,
        "language": SupportedLanguage.EN,
        "estimated_minutes": 45,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "title": "Prof. Coşku Kasnakoğlu ELE 301 Kontrol Sistemleri 20: Kök Yer Eğrisi (Root Locus)",
        "description": (
            "Asimptot açıları, ağırlık merkezi, ayrılma noktaları ve sanal eksen kesişimleriyle "
            "kök yer eğrisi çizimini anlatan Türkçe ders videosu."
        ),
        "external_url": "https://www.youtube.com/watch?v=IYpYzOtd-y0",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.BEGINNER,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "title": "Prof. Coşku Kasnakoğlu ELE 301 Kontrol Sistemleri 11: PD ve PID Kontrol Tasarımı",
        "description": (
            "Oransal-İntegral-Türevsel (PID) denetleyicilerin geçici rejim ve kalıcı hal "
            "hatasına etkilerini işleyen Türkçe üniversite dersi."
        ),
        "external_url": "https://www.youtube.com/watch?v=CW-sMhEl9JU",
        "content_type": ContentType.VIDEO,
        "difficulty": DifficultyLevel.INTERMEDIATE,
        "language": SupportedLanguage.TR,
        "estimated_minutes": 35,
    },
]

QUESTIONS: list[QuestionSeed] = [
    # --- COME 435 Unit 1: come435-transfer-functions-block-diagrams (6Q: A, B, C, D, A, D) ---
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "question_text": (
            "In a standard negative-feedback loop with forward transfer function `G(s)` and "
            "feedback sensor transfer function `H(s)`, what is the closed-loop transfer function "
            "`T(s) = Y(s) / R(s)`?"
        ),
        "code_snippet": "R(s) ---> (+) ---[ G(s) ]---+---> Y(s)\n          (-)               |\n           +-----[ H(s) ]<--+",
        "option_a": "T(s) = G(s) / (1 + G(s)H(s))",
        "option_b": "T(s) = G(s)H(s) / (1 + G(s))",
        "option_c": "T(s) = G(s) / (1 - G(s)H(s))",
        "option_d": "T(s) = 1 / (1 + G(s)H(s))",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`Y(s) = G(s) * (R(s) - H(s)Y(s))` rearranges to `(1 + G(s)H(s))Y(s) = G(s)R(s)`, "
            "giving `T(s) = G(s) / (1 + G(s)H(s))`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "question_text": (
            "Assuming zero initial conditions, what is the plant transfer function `G(s) = Y(s) / U(s)`, "
            "zero, and poles of `y''(t) + 5 y'(t) + 6 y(t) = 3 u'(t) + 12 u(t)`?"
        ),
        "code_snippet": "y'' + 5 y' + 6 y = 3 u' + 12 u   (zero ICs)",
        "option_a": "G(s) = (s^2 + 5s + 6) / (3s + 12); zero at -2, pole at -4",
        "option_b": "G(s) = (3s + 12) / (s^2 + 5s + 6); zero at s = -4, poles at s = -2 and s = -3",
        "option_c": "G(s) = (3s + 12) / (s^2 + 5s + 6); zero at s = +4, poles at s = +2 and s = +3",
        "option_d": "G(s) = 12 / (s^2 + 5s + 6); no zeros",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Laplace transform yields `(s^2 + 5s + 6)Y(s) = (3s + 12)U(s)`, factoring as "
            "`3(s + 4) / ((s + 2)(s + 3))`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "question_text": (
            "Plant `G(s) = K / (s * (s + 4))` operates in unity negative feedback (`H(s) = 1`) "
            "with gain `K = 4`. What is `T(s)` and where are the closed-loop poles?"
        ),
        "code_snippet": "G(s) = 4 / (s * (s + 4)),   H(s) = 1",
        "option_a": "T(s) = 4 / (s^2 + 4s); poles at s = 0 and s = -4",
        "option_b": "T(s) = 4 / (s^2 + 4); poles at s = +/- j2",
        "option_c": "T(s) = 4 / (s + 2)^2; critically damped double pole at s = -2",
        "option_d": "T(s) = 4 / (s - 2)^2; unstable double pole at s = +2",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`T(s) = G / (1 + G) = 4 / (s(s + 4) + 4) = 4 / (s^2 + 4s + 4) = 4 / (s + 2)^2`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "question_text": (
            "Under what necessary condition is the Final Value Theorem `lim_{t -> infinity} y(t) = "
            "lim_{s -> 0} s * Y(s)` valid?"
        ),
        "code_snippet": "y_ss = lim_{s -> 0} s * Y(s)",
        "option_a": "Whenever `Y(s)` is a proper rational function, even if poles have `Re(s) > 0`",
        "option_b": "Whenever `Y(s)` has complex conjugate poles `+/- j*omega_0` on the imaginary axis",
        "option_c": "Only when all zeros of `Y(s)` lie in the left half-plane",
        "option_d": (
            "All poles of `s * Y(s)` must lie strictly in the open left half-plane (`Re(s) < 0`), "
            "guaranteeing `y(t)` actually converges to a finite steady-state limit"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "If `s * Y(s)` has RHP poles (`y(t)` diverges) or `j*omega`-axis poles (`y(t)` oscillates "
            "forever), `lim_{s -> 0} s * Y(s)` produces a meaningless number."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "question_text": (
            "In a unity-feedback loop with controller `G_c(s)`, plant `G_p(s)`, and additive "
            "plant-input load disturbance `D(s)` (`Y = G_p * (G_c(R - Y) + D)`), what is the "
            "disturbance-to-output transfer function `Y(s) / D(s)` when `R(s) = 0`?"
        ),
        "code_snippet": "Y(s) = G_p(s) * [ G_c(s) * (R(s) - Y(s)) + D(s) ]",
        "option_a": (
            "`Y(s) / D(s) = G_p(s) / (1 + G_c(s)G_p(s))`, so large loop gain `|G_c G_p| >> 1` "
            "strongly attenuates low-frequency load disturbances"
        ),
        "option_b": "`Y(s) / D(s) = G_c(s)G_p(s) / (1 + G_c(s)G_p(s))`",
        "option_c": "`Y(s) / D(s) = 1 + G_c(s)G_p(s)`",
        "option_d": "`Y(s) / D(s) = G_p(s)` (feedback has no effect on disturbances)",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Setting `R = 0` gives `(1 + G_c G_p)Y = G_p D`, showing how high controller gain "
            "suppresses disturbances by factor `1 / |1 + G_c G_p|`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come435-transfer-functions-block-diagrams",
        "question_text": (
            "Compute the transfer function `G(s) = C * (sI - A)^(-1) * B + D` for the linear "
            "state-space model below."
        ),
        "code_snippet": (
            "A = [  0   1 ]\n"
            "    [ -6  -5 ],   B = [ 0 ; 2 ],   C = [ 1  0 ],   D = 0"
        ),
        "option_a": "G(s) = 2s / (s^2 + 5s + 6)",
        "option_b": "G(s) = 2 / (s^2 - 5s - 6)",
        "option_c": "G(s) = (2s + 10) / (s^2 + 5s + 6)",
        "option_d": "G(s) = 2 / (s^2 + 5s + 6)",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`det(sI - A) = s(s + 5) + 6 = s^2 + 5s + 6`; `adj(sI - A) * B = [[s+5, 1], [-6, s]] * [0; 2] "
            "= [2; 2s]`; multiplying by `C = [1, 0]` selects `2 / (s^2 + 5s + 6)`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 435 Unit 2: come435-time-response-routh-stability (6Q: B, C, D, A, B, C) ---
    {
        "topic_slug": "come435-time-response-routh-stability",
        "question_text": (
            "Where must all poles of a continuous-time LTI closed-loop transfer function `T(s)` "
            "lie in the complex `s`-plane for asymptotic / BIBO stability?"
        ),
        "code_snippet": None,
        "option_a": "Strictly inside the unit circle `|s| < 1`",
        "option_b": "Strictly in the open left half-plane (`Re(s_i) < 0`)",
        "option_c": "Along the imaginary axis `Re(s_i) = 0`",
        "option_d": "In the open right half-plane (`Re(s_i) > 0`)",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Natural modes have envelope `e^(Re(s_i) * t)`, which decays to zero as `t -> infinity` "
            "if and only if `Re(s_i) < 0`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "question_text": (
            "Match `T(s) = 25 / (s^2 + 6s + 25)` against the standard second-order form "
            "`omega_n^2 / (s^2 + 2 * zeta * omega_n * s + omega_n^2)`. What are `omega_n` and `zeta`?"
        ),
        "code_snippet": "T(s) = 25 / (s^2 + 6s + 25)",
        "option_a": "omega_n = 25 rad/s and zeta = 0.12",
        "option_b": "omega_n = 5 rad/s and zeta = 1.20 (overdamped)",
        "option_c": "omega_n = 5 rad/s and zeta = 0.60 (underdamped)",
        "option_d": "omega_n = 6 rad/s and zeta = 0.50 (underdamped)",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`omega_n = sqrt(25) = 5 rad/s`, and `2 * zeta * 5 = 6` gives `zeta = 0.60` (`0 < zeta < 1`)."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "question_text": (
            "For `T(s) = 25 / (s^2 + 6s + 25)` (`omega_n = 5 rad/s`, `zeta = 0.6`), compute the "
            "damped oscillation frequency `omega_d = omega_n * sqrt(1 - zeta^2)` and approximate "
            "`2%` settling time `T_s ≈ 4 / (zeta * omega_n)`."
        ),
        "code_snippet": "omega_n = 5 rad/s,   zeta = 0.6,   sigma = zeta * omega_n = 3 s^(-1)",
        "option_a": "omega_d = 3.0 rad/s and T_s ≈ 2.00 s",
        "option_b": "omega_d = 5.0 rad/s and T_s ≈ 0.80 s",
        "option_c": "omega_d = 4.0 rad/s and T_s ≈ 0.67 s",
        "option_d": "omega_d = 4.0 rad/s and T_s ≈ 4/3 ≈ 1.33 s",
        "correct_option": AnswerOption.D,
        "explanation": (
            "`omega_d = 5 * sqrt(1 - 0.36) = 5 * 0.8 = 4.0 rad/s` (poles at `-3 +/- j4`), and "
            "`T_s(2%) ≈ 4 / 3 ≈ 1.33 s`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "question_text": (
            "Open-loop plant `G(s) = 20 / (s * (s + 4))` operates in a stable unity-feedback "
            "loop. What is its System Type, steady-state error to a unit step `u(t)`, and "
            "steady-state error to a unit ramp `t * u(t)`?"
        ),
        "code_snippet": "G(s) = 20 / (s * (s + 4)),   H(s) = 1",
        "option_a": "Type 1; unit-step error e_ss = 0 and unit-ramp error e_ss = 1 / K_v = 0.20",
        "option_b": "Type 0; unit-step error e_ss = 1 / 6 and unit-ramp error infinity",
        "option_c": "Type 2; unit-step error e_ss = 0 and unit-ramp error e_ss = 0",
        "option_d": "Type 1; unit-step error e_ss = 0.20 and unit-ramp error e_ss = 5.0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "One pole at `s = 0` makes `G(s)` Type 1 (`e_ss(step) = 0`), with velocity constant "
            "`K_v = lim_{s -> 0} s * G(s) = 20 / 4 = 5` and `e_ss(ramp) = 1 / K_v = 0.20`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "question_text": (
            "Apply the Routh-Hurwitz criterion to `s^3 + 6 s^2 + 11 s + K = 0`. For what range "
            "of real gain `K` is the closed-loop system asymptotically stable?"
        ),
        "code_snippet": "P(s) = s^3 + 6 s^2 + 11 s + K = 0",
        "option_a": "K > 0 for all finite K",
        "option_b": "0 < K < 66",
        "option_c": "0 < K < 11",
        "option_d": "-6 < K < 60",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Routh first column is `[1, 6, (66 - K)/6, K]`; all entries are strictly positive iff "
            "`K > 0` and `66 - K > 0`, i.e., `0 < K < 66`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come435-time-response-routh-stability",
        "question_text": (
            "How many roots of `P(s) = s^3 + 2 s^2 - 5 s + 10 = 0` lie in the unstable open "
            "right half-plane (`Re(s) > 0`)?"
        ),
        "code_snippet": "P(s) = s^3 + 2 s^2 - 5 s + 10 = 0",
        "option_a": "0 (system is stable)",
        "option_b": "1 root in the open RHP",
        "option_c": "2 roots in the open RHP (first column: `+1, +2, -10, +10` -> 2 sign changes)",
        "option_d": "3 roots in the open RHP",
        "correct_option": AnswerOption.C,
        "explanation": (
            "`s^3` row `[1, -5]`, `s^2` row `[2, 10]`, `s^1` entry `(2(-5) - 10)/2 = -10`, "
            "`s^0` entry `+10`; first-column sign flips `+2 -> -10` and `-10 -> +10` count 2 RHP poles."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    # --- COME 435 Unit 3: come435-root-locus-pid-control (6Q: C, D, A, B, A, D) ---
    {
        "topic_slug": "come435-root-locus-pid-control",
        "question_text": (
            "As proportional loop gain `K` sweeps from `0` to `+infinity` in `1 + K * G(s)H(s) = 0` "
            "(`n` open-loop poles, `m <= n` finite open-loop zeros), where do the `n` root-locus "
            "branches start and end?"
        ),
        "code_snippet": None,
        "option_a": "They start at the finite zeros (`K = 0`) and end at the open-loop poles (`K -> inf`)",
        "option_b": "All `n` branches start at the origin `s = 0`",
        "option_c": (
            "All `n` branches start at the open-loop poles at `K = 0`; `m` branches end at the "
            "finite open-loop zeros while `n - m` branches tend to infinity along asymptotes"
        ),
        "option_d": "They remain stationary on the real axis for all `K`",
        "correct_option": AnswerOption.C,
        "explanation": (
            "Writing `D(s) + K * N(s) = 0` shows roots equal `D(s) = 0` (open-loop poles) at `K = 0` "
            "and approach `N(s) = 0` (zeros, plus `n - m` zeros at infinity) as `K -> infinity`."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "question_text": (
            "In a parallel PID controller `C(s) = K_p + K_i / s + K_d * s`, what are the primary "
            "roles of the Integral (`I`) and Derivative (`D`) actions?"
        ),
        "code_snippet": "u(t) = K_p e(t) + K_i integral e(tau) dtau + K_d (de / dt)",
        "option_a": "Integral reduces system type by 1, while Derivative guarantees zero steady-state step error",
        "option_b": "Integral damps oscillations via phase lead, while Derivative integrates steady error",
        "option_c": "Both terms act identically as pure constant gain multipliers",
        "option_d": (
            "Integral introduces a pole at `s = 0` (raising System Type by 1 to eliminate steady-state "
            "step error), while Derivative adds phase lead proportional to `de/dt` to boost damping and cut overshoot"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "`K_i / s` accumulates persistent error until `e_ss = 0`, while `K_d * s` brakes rapid "
            "approach toward the setpoint."
        ),
        "difficulty": DifficultyLevel.BEGINNER,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "question_text": (
            "Find the real-axis asymptote centroid `sigma_a` and asymptote angles (for `K > 0`) "
            "of `G(s)H(s) = K / (s * (s + 3) * (s + 6))`."
        ),
        "code_snippet": "Open-loop poles: 0, -3, -6   (n = 3, m = 0)",
        "option_a": "3 asymptotes centered at sigma_a = -3.0 with angles +60 deg, 180 deg, and -60 deg (300 deg)",
        "option_b": "3 asymptotes centered at sigma_a = -4.5 with angles 0 deg, 120 deg, and 240 deg",
        "option_c": "2 asymptotes centered at sigma_a = -3.0 with angles +90 deg and -90 deg",
        "option_d": "3 asymptotes centered at sigma_a = -9.0 with angles +45 deg, 180 deg, and -45 deg",
        "correct_option": AnswerOption.A,
        "explanation": (
            "`n - m = 3`; `sigma_a = (0 - 3 - 6) / 3 = -3.0`, and `(180 * (2q + 1)) / 3` for "
            "`q = 0, 1, 2` gives `60 deg, 180 deg, 300 deg`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "question_text": (
            "For `G(s)H(s) = K / (s * (s + 4))` (`K >= 0`), which real-axis interval belongs to "
            "the root locus and where is the real-axis breakaway point?"
        ),
        "code_snippet": "1 + K / (s * (s + 4)) = 0   =>   K(s) = -(s^2 + 4s)",
        "option_a": "Interval (-infinity, -4] with breakaway at s = -4",
        "option_b": "Interval [-4, 0] with breakaway at s = -2 (occurring at K = 4)",
        "option_c": "Interval [0, +infinity) with breakaway at s = +2",
        "option_d": "No real-axis breakaway exists",
        "correct_option": AnswerOption.B,
        "explanation": (
            "Points in `(-4, 0)` lie to the left of an odd number (`1`) of real poles; setting "
            "`dK/ds = -(2s + 4) = 0` yields `s = -2` with `K(-2) = 4`."
        ),
        "difficulty": DifficultyLevel.INTERMEDIATE,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "question_text": (
            "A frictionless double-integrator plant `G_p(s) = 1 / s^2` is controlled in unity "
            "feedback by PD controller `G_c(s) = K_p + K_d * s`. Choose `(K_p, K_d)` to place "
            "closed-loop poles at `omega_n = 4 rad/s` and `zeta = 0.75`."
        ),
        "code_snippet": "1 + (K_p + K_d * s) / s^2 = 0   <=>   s^2 + K_d * s + K_p = 0",
        "option_a": "K_p = 16 and K_d = 6",
        "option_b": "K_p = 4 and K_d = 3",
        "option_c": "K_p = 6 and K_d = 16",
        "option_d": "K_p = 16 and K_d = 0",
        "correct_option": AnswerOption.A,
        "explanation": (
            "Target polynomial is `s^2 + 2(0.75)(4)s + 4^2 = s^2 + 6s + 16`; equating coefficients "
            "with `s^2 + K_d * s + K_p` gives `K_p = 16` and `K_d = 6`."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
    {
        "topic_slug": "come435-root-locus-pid-control",
        "question_text": (
            "Why do practical embedded PID controllers augment textbook PID with (1) integrator "
            "anti-windup and (2) a low-pass filter pole on the derivative term `K_d * s / (1 + tau_f * s)`?"
        ),
        "code_snippet": None,
        "option_a": "To force the closed-loop system into sustained limit-cycle oscillation",
        "option_b": "To make the controller non-causal so future errors can be predicted",
        "option_c": "To disable proportional control whenever `e(t) != 0`",
        "option_d": (
            "Actuator saturation causes unclamped integral state to wind up and produce severe "
            "overshoot, while pure differentiation `K_d * s` amplifies high-frequency measurement noise"
        ),
        "correct_option": AnswerOption.D,
        "explanation": (
            "Clamping/back-calculating the integrator during actuator saturation prevents windup, "
            "and rolling off `K_d * s` at high frequencies bounds sensor-noise amplification."
        ),
        "difficulty": DifficultyLevel.ADVANCED,
    },
]
