import { Highlight, themes } from 'prism-react-renderer';
import { cn } from './cn';

export interface CodeSnippetBlockProps {
  code: string;
  language?: string;
  topicName?: string;
  className?: string;
}

interface ResolvedSnippetSpec {
  label: string;
  prismLanguage: string;
  humanLang?: string;
}

function resolveSnippetSpec(
  code: string,
  explicitLanguage?: string,
  topicName?: string,
): ResolvedSnippetSpec {
  if (explicitLanguage && explicitLanguage.toLowerCase() !== 'python') {
    return { label: explicitLanguage, prismLanguage: explicitLanguage.toLowerCase() };
  }

  const topicLower = (topicName || '').toLowerCase();
  if (topicLower.includes('come 107') || topicLower.includes('come 108') || topicLower.includes('java')) {
    return { label: 'Java', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 207') || topicLower.includes('c++')) {
    return { label: 'C++', prismLanguage: 'cpp' };
  }
  if (topicLower.includes('come 226') || topicLower.includes('organization and architecture')) {
    return { label: 'RISC-V / MIPS Assembly', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 327') || topicLower.includes('microprocessors')) {
    return { label: 'C · Embedded Systems', prismLanguage: 'c' };
  }
  if (topicLower.includes('come 361') || topicLower.includes('operating systems')) {
    return { label: 'C · OS & Concurrency', prismLanguage: 'c' };
  }
  if (topicLower.includes('come 342') || topicLower.includes('software engineering')) {
    return { label: 'OOP Design & CI/CD', prismLanguage: 'cpp' };
  }
  if (topicLower.includes('come 311') || topicLower.includes('linux system administration')) {
    return { label: 'Linux · Shell & Systemd', prismLanguage: 'bash' };
  }
  if (topicLower.includes('come 355') || topicLower.includes('analysis of algorithms')) {
    return { label: 'Algorithm Analysis · Pseudocode & Python', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 373') || topicLower.includes('web programming')) {
    return { label: 'Web · HTTP / JS / Security', prismLanguage: 'javascript' };
  }
  if (topicLower.includes('come 404') || topicLower.includes('automata theory')) {
    return { label: 'Automata & Formal Grammar', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('come 444') || topicLower.includes('artificial intelligence')) {
    return { label: 'AI · Search, Logic & Probabilistic Models', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 448') || topicLower.includes('data mining')) {
    return { label: 'Data Mining · Python & Analytics', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 403') || topicLower.includes('data warehousing')) {
    return { label: 'Data Warehouse · Star Schema & OLAP SQL', prismLanguage: 'sql' };
  }
  if (topicLower.includes('come 305') || topicLower.includes('multimedia systems')) {
    return { label: 'Multimedia · Signal, Codec & Streaming', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 313') || topicLower.includes('distributed databases')) {
    return { label: 'Distributed SQL & 2PC Protocol', prismLanguage: 'sql' };
  }
  if (topicLower.includes('come 319') || topicLower.includes('decision making analysis')) {
    return { label: 'Decision Tree, Utility & AHP Matrix', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('come 335') || topicLower.includes('mobile application')) {
    return { label: 'Mobile Dev · Kotlin / Lifecycle & UI', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 339') || topicLower.includes('advanced java')) {
    return { label: 'Advanced Java · Concurrency, Streams & Spring', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 347') || topicLower.includes('requirements management')) {
    return { label: 'SRS, Use-Case & Traceability Spec', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('come 394') || topicLower.includes('cryptology')) {
    return { label: 'Cryptography · Ciphers, Number Theory & PKI', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 428') || topicLower.includes('robot technology')) {
    return { label: 'Robotics · Kinematics, Jacobian & Control', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 439') || topicLower.includes('computer graphics')) {
    return { label: 'Computer Graphics · Matrices, Shading & GLSL', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 441') || topicLower.includes('object oriented system')) {
    return { label: 'OOAD · GRASP, GoF Patterns & Architecture', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 447') || topicLower.includes('knowledge based')) {
    return { label: 'Knowledge Systems · Ontology & Inference Rules', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('come 493') || topicLower.includes('fuzzy-system')) {
    return { label: 'Fuzzy Logic & Neural Network Computation', prismLanguage: 'python' };
  }
  if (topicLower.includes('mth 402') || topicLower.includes('data management and artificial')) {
    return { label: 'Data Curation & AI Pipeline · Python', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 302') || topicLower.includes('information and data analysis')) {
    return { label: 'Data Analysis · Regression & Time Series', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 304') || topicLower.includes('numerical methods')) {
    return { label: 'Numerical Analysis · Python & Error Bounds', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 316') || topicLower.includes('gui development with .net')) {
    return { label: 'C# · .NET CLR, WPF & MVVM', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 320') || topicLower.includes('opengl')) {
    return { label: 'OpenGL 3.3+ · Buffers, Camera & GLSL', prismLanguage: 'cpp' };
  }
  if (topicLower.includes('come 334') || topicLower.includes('rapid application')) {
    return { label: 'C# · .NET RAD, LINQ & EF Core', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 336') || topicLower.includes('interface design')) {
    return { label: 'HCI · Usability, Design Systems & WCAG', prismLanguage: 'markup' };
  }
  if (topicLower.includes('come 345') || topicLower.includes('information systems analysis')) {
    return { label: 'Systems Analysis · DFD, CRUD & Cutover', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('come 346') || topicLower.includes('business information systems')) {
    return { label: 'Enterprise IS · ERP, SCM/CRM & Governance', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('come 412') || topicLower.includes('data communications')) {
    return { label: 'Data Communications · Capacity, CRC & MAC', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 414') || topicLower.includes('electronic business')) {
    return { label: 'E-Commerce · Auctions, Payments & Analytics', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('come 436') || topicLower.includes('digital image processing')) {
    return { label: 'Image Processing · Filtering, FFT & Edges', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 450') || topicLower.includes('distributed systems')) {
    return { label: 'Distributed Systems · Clocks, Raft & Quorums', prismLanguage: 'python' };
  }
  if (topicLower.includes('come 472') || topicLower.includes('internet and web')) {
    return { label: 'Web Tech · HTML5, JS & PHP PDO', prismLanguage: 'javascript' };
  }
  if (topicLower.includes('ce 439') || topicLower.includes('water supply')) {
    return { label: 'Environmental Hydraulics & Water Quality', prismLanguage: 'python' };
  }
  if (topicLower.includes('cont 212') || topicLower.includes('measurements and sensors')) {
    return { label: 'Instrumentation · Bridges, ADC & Sensors', prismLanguage: 'python' };
  }
  if (topicLower.includes('cont 315') || topicLower.includes('motion control')) {
    return { label: 'Motion Control · Drives, PWM & Servo Loops', prismLanguage: 'python' };
  }
  if (topicLower.includes('cont 317') || topicLower.includes('modelling and simulation')) {
    return { label: 'MATLAB / Simulink · LTI & ODE Simulation', prismLanguage: 'python' };
  }
  if (topicLower.includes('cont 322') || topicLower.includes('process control')) {
    return { label: 'State-Space Control · Kalman, Observer & LQR', prismLanguage: 'python' };
  }
  if (topicLower.includes('cont 323') || topicLower.includes('adaptive control')) {
    return { label: 'Adaptive Control · RLS, STR & Lyapunov MRAC', prismLanguage: 'python' };
  }
  if (topicLower.includes('cont 411') || topicLower.includes('introduction to robotics')) {
    return { label: 'Manipulator Robotics · Jacobian & Dynamics', prismLanguage: 'python' };
  }
  if (topicLower.includes('cont 422') || topicLower.includes('building automation')) {
    return { label: 'Building Automation · PLC, BACnet/Modbus & SCADA', prismLanguage: 'clike' };
  }
  if (topicLower.includes('eee 313')) {
    return { label: 'Signals & Systems · Convolution, CTFT & Laplace', prismLanguage: 'python' };
  }
  if (topicLower.includes('eee 418') || topicLower.includes('microprocessors and iot')) {
    return { label: 'Embedded C · PWM/ADC, BLE/LoRa & MQTT IoT', prismLanguage: 'c' };
  }
  if (topicLower.includes('me 103') || topicLower.includes('engineering graphics')) {
    return { label: 'CAD & Engineering Drawing · ISO Fits & GD&T', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('me 212') || topicLower.includes('materials science')) {
    return { label: 'Materials Science · Crystal Lattices & Phase Rule', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 241') || topicLower.includes('statics')) {
    return { label: 'Statics · 3D Equilibrium, Trusses & Friction', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 264') || topicLower.includes('thermodynamics')) {
    return { label: 'Thermodynamics · 1st/2nd Law, Enthalpy & Entropy', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 302') || topicLower.includes('experimental engineering ii')) {
    return { label: 'Experimental Lab II · Modal, Heat Exchanger & Wind Tunnel', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 301') || topicLower.includes('experimental engineering i')) {
    return { label: 'Experimental Lab I · Calibration, Student-t & DAQ', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 322') || topicLower.includes('machine elements')) {
    return { label: 'Machine Design · Fatigue, Fasteners & Bearings', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 332') || topicLower.includes('manufacturing technology')) {
    return { label: 'Manufacturing · Casting, Forming, Taylor Tool Life & CNC', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 345') || topicLower.includes('strength of materials')) {
    return { label: 'Mechanics of Materials · Torsion, Bending, Mohr & Buckling', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 351') || topicLower.includes('fluid mechanics')) {
    return { label: 'Fluid Mechanics · Manometry, Bernoulli, CV & Reynolds', prismLanguage: 'python' };
  }
  if (topicLower.includes('me 435') || topicLower.includes('mechatronics')) {
    return { label: 'Mechatronics · Interfacing, Tustin Discrete PID & RTOS', prismLanguage: 'c' };
  }
  if (topicLower.includes('me 455') || topicLower.includes('energy efficiency')) {
    return { label: 'Energy Efficiency · U-Value, ISO 50001 & Audits', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 252') || topicLower.includes('work study')) {
    return { label: 'Work Study & Ergonomics · Time Study & NIOSH RWL', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 302') || topicLower.includes('operations research ii')) {
    return { label: 'Operations Research II · Branch & Bound, CPM/PERT & DP', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 301') || topicLower.includes('operations research i')) {
    return { label: 'Operations Research I · Simplex, Duality & Transportation', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 303') || topicLower.includes('game theory')) {
    return { label: 'Game Theory · Nash, Subgame Perfect & Auctions', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 304') || topicLower.includes('applications in data analysis')) {
    return { label: 'Data Analysis & ML · PCA, Regularization & ROC-AUC', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 333') || topicLower.includes('production planning')) {
    return { label: 'Production Planning · Aggregate, MPS, MRP & Lot Sizing', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 335') || topicLower.includes('total quality management')) {
    return { label: 'Total Quality Mgmt · CoQ, SPC Charts, Cpk & Taguchi', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 351') || topicLower.includes('productivity analysis')) {
    return { label: 'Productivity Analysis · APC, OEE & DEA Frontier', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 356') || topicLower.includes('business and society')) {
    return { label: 'Business & Society · Stakeholders, CSR, ESG & Governance', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('ie 364') || topicLower.includes('metaheuristic')) {
    return { label: 'Metaheuristics · SA, Tabu, GA/PSO/ACO & NSGA-II', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 365') || topicLower.includes('decision making techniques')) {
    return { label: 'Quantitative Decisions · EVPI, Newsvendor & Goal Prog.', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 366') || topicLower.includes('green logistics')) {
    return { label: 'Green Logistics · ISO 14040 LCA, Green VRP & Reverse', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 367') || topicLower.includes('forecasting methods')) {
    return { label: 'Time-Series Forecasting · ACF/PACF, SARIMA & Croston', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 368') || topicLower.includes('warehouse and logistics')) {
    return { label: 'Warehouse Engineering · SLP, COI Slotting & AS/RS', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 401') || topicLower.includes('mathematical modeling')) {
    return { label: 'Optimization Modeling · Cutting-Stock, Covering & VRP', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 402') || topicLower.includes('multicriteria')) {
    return { label: 'Multicriteria Decisions · Pareto, AHP, TOPSIS & PROMETHEE', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 403') || topicLower.includes('network theory')) {
    return { label: 'Network Flows · Dijkstra/Bellman-Ford, Max-Flow & Simplex', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 405') || topicLower.includes('stochastic models')) {
    return { label: 'Stochastic Processes · Markov Chains, Poisson & Queues', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 406') || topicLower.includes('systems simulation')) {
    return { label: 'Discrete-Event Simulation · Variates, KS/Chi-Sq & CRN', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 425') || topicLower.includes('computer integrated manufacturing')) {
    return { label: 'CIM & Industry 4.0 · CAPP, King ROC, FMS/AGV & Kanban', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 433') || topicLower.includes('enterprise resource planning')) {
    return { label: 'SAP S/4HANA & ERP · FI/CO, MM 3-Way Match & PP/MRP', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('ie 434') || topicLower.includes('entrepreneurship and innovation')) {
    return { label: 'Tech Entrepreneurship · S-Curves, Lean BMC & Cap Tables', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 436') || topicLower.includes('supply chain management')) {
    return { label: 'Supply Chain Mgmt · Bullwhip, Multi-Echelon & Contracts', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 438') || topicLower.includes('product and process development')) {
    return { label: 'Product Development · Kano, Pugh, DSM/DFMA & Bass Model', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 452') || topicLower.includes('industrial psychology')) {
    return { label: 'I/O Psychology · Psychometrics, Selection Utility & JCM', prismLanguage: 'python' };
  }
  if (topicLower.includes('ie 454') || topicLower.includes('strategic and technological')) {
    return { label: 'Strategic & Tech Planning · EFE/IFE, QSPM & Roadmapping', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('ie 476') || topicLower.includes('environmental studies')) {
    return { label: 'Environmental Engineering · BOD Sag, Gaussian Plume & dB', prismLanguage: 'python' };
  }
  if (topicLower.includes('bio 102') || topicLower.includes('introduction to biology')) {
    return { label: 'Cellular & Molecular Biology · Osmosis, ATP & Central Dogma', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('chem 101')) {
    return { label: 'General Chemistry · Stoichiometry, Hess, Rate Law & Keq', prismLanguage: 'python' };
  }
  if (topicLower.includes('chem 300') || topicLower.includes('nanoscience')) {
    return { label: 'Nanoscience · Quantum Confinement, Carbon & STM/AFM/XRD', prismLanguage: 'python' };
  }
  if (topicLower.includes('math 174') || topicLower.includes('geometry for engineers')) {
    return { label: 'Analytic Geometry · Conic Rotation, Skew Lines & Quadrics', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('math 250') || topicLower.includes('complex calculus')) {
    return { label: 'Complex Analysis · Cauchy-Riemann, Contours & Residues', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('math 258') || topicLower.includes('partial differential equations')) {
    return { label: 'Partial Differential Equations · Wave, Heat, Laplace & Green', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('math 354') || topicLower.includes('operational calculus')) {
    return { label: 'Operational Calculus · Fourier, Bromwich Laplace & Z-Transform', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('crp 101') || topicLower.includes('career planning')) {
    return { label: 'Career Planning · SWOT & STAR', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('dou 101') || topicLower.includes('critical thinking')) {
    return { label: 'Academic Rules & Logical Reasoning', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('eng 201')) {
    return { label: 'Academic English · Reading & Argumentation', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('eng 400') || topicLower.includes('business english')) {
    return { label: 'Business English · Workplace Excerpt', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('türk 103') || topicLower.includes('turk 103')) {
    return { label: 'Türkçe · Yazım, Dil ve Anlatım', prismLanguage: 'markdown', humanLang: 'tr' };
  }
  if (topicLower.includes('ef 403') || topicLower.includes('occupational safety')) {
    return { label: 'Engineering Ethics & OHS Matrix', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('tar 203') || topicLower.includes('atatürk')) {
    return { label: 'Tarih · Kronoloji ve Temel İlkeler', prismLanguage: 'markdown', humanLang: 'tr' };
  }
  if (
    topicLower.includes('eee 232') ||
    topicLower.includes('signals and systems') ||
    topicLower.includes('come 435') ||
    topicLower.includes('control systems')
  ) {
    return { label: 'Signals & Control Model', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('eee 102') || topicLower.includes('eee 231') || topicLower.includes('logic circuits') || topicLower.includes('digital design')) {
    return { label: 'Digital Logic & RTL', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 214') || topicLower.includes('programming language concepts')) {
    return { label: 'BNF & Language Semantics', prismLanguage: 'clike' };
  }
  if (topicLower.includes('come 218') || topicLower.includes('data structures')) {
    return { label: 'Data Structures & Algorithms', prismLanguage: 'cpp' };
  }
  if (topicLower.includes('come 211') || topicLower.includes('discrete')) {
    return { label: 'Discrete Math & Logic', prismLanguage: 'markdown' };
  }
  if (
    topicLower.includes('eee 201') ||
    topicLower.includes('eee 222') ||
    topicLower.includes('electrical circuits') ||
    topicLower.includes('electronic circuits')
  ) {
    return { label: 'Circuit & Device Analysis', prismLanguage: 'markdown' };
  }
  if (
    topicLower.includes('math ') ||
    topicLower.includes('phys ') ||
    topicLower.includes('stat 208') ||
    topicLower.includes('probability and statistics')
  ) {
    return { label: 'Formula & Mathematical Model', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('italian') || topicLower.includes('ita 101') || topicLower.includes('ita 102')) {
    return {
      label: 'Italiano · Dialogue & Grammar',
      prismLanguage: 'markdown',
      humanLang: 'it',
    };
  }
  if (topicLower.includes('matlab')) {
    return { label: 'MATLAB', prismLanguage: 'clike' };
  }
  if (topicLower.includes('computer networks') || topicLower.includes('come 411')) {
    return { label: 'Network Trace / Config', prismLanguage: 'bash' };
  }
  if (topicLower.includes('relational databases') || topicLower.includes('database systems') || topicLower.includes('come 381') || topicLower.includes('sql')) {
    return { label: 'SQL', prismLanguage: 'sql' };
  }
  if (topicLower.includes('linux') || topicLower.includes('git')) {
    return { label: 'Shell / Git CLI', prismLanguage: 'bash' };
  }
  if (topicLower.includes('cybersecurity')) {
    return { label: 'Security Config & Trace', prismLanguage: 'bash' };
  }
  if (topicLower.includes('computer organization') || topicLower.includes('architecture')) {
    return { label: 'Architecture / Pipeline', prismLanguage: 'clike' };
  }
  if (topicLower.includes('operating systems')) {
    return { label: 'OS Concurrency & Paging', prismLanguage: 'clike' };
  }
  if (topicLower.includes('discrete')) {
    return { label: 'Discrete Logic & Proofs', prismLanguage: 'markdown' };
  }
  if (topicLower.includes('software engineering')) {
    return { label: 'Software Engineering Spec', prismLanguage: 'bash' };
  }

  const trimmed = code.trim();
  if (/\b(public\s+static|System\.out\.print|ArrayList<|class\s+\w+\s*\{)/.test(trimmed)) {
    return { label: 'Java', prismLanguage: 'clike' };
  }
  if (/^#include\s*</m.test(trimmed) || /\b(std::|cout\s*<<|virtual\s+|template\s*<)/.test(trimmed)) {
    return { label: 'C++', prismLanguage: 'cpp' };
  }
  if (/^(%|function\s+\[)/.test(trimmed) || /\b(meshgrid|ode45|fzero|linspace)\b/.test(trimmed)) {
    return { label: 'MATLAB', prismLanguage: 'clike' };
  }
  if (/^--\s/m.test(trimmed) || /\b(SELECT|INNER JOIN|LEFT JOIN|GROUP BY|CREATE INDEX)\b/.test(trimmed)) {
    return { label: 'SQL', prismLanguage: 'sql' };
  }
  if (/\b(Buongiorno|Arrivederci|Vorrei|piacere|chiamo|biglietto|essere|avere)\b/i.test(trimmed)) {
    return {
      label: 'Italiano · Dialogue & Grammar',
      prismLanguage: 'markdown',
      humanLang: 'it',
    };
  }
  if (/\b(Ingress Port|0\.0\.0\.0\/0|SYN-ACK|VLAN|OSPF|ARP)\b/.test(trimmed)) {
    return { label: 'Network Trace / Config', prismLanguage: 'bash' };
  }
  if (/^\$\s/m.test(trimmed) || /\b(chmod|git\s+|grep\s+|sshd_config)\b/.test(trimmed)) {
    return { label: 'Shell / Git CLI', prismLanguage: 'bash' };
  }

  return { label: 'Python', prismLanguage: 'python' };
}

/**
 * Light-themed syntax-highlighted multi-discipline snippet block matching Figma UI (NFR-02).
 */
export function CodeSnippetBlock({
  code,
  language,
  topicName,
  className,
}: CodeSnippetBlockProps) {
  const spec = resolveSnippetSpec(code, language, topicName);
  return (
    <div
      className={cn(
        'overflow-hidden rounded-xl border border-[#dce6df] bg-[#f4f7f5]',
        className,
      )}
    >
      <div className="flex items-center justify-between border-b border-[#e2ebe5] bg-[#eef3f0] px-4 py-1.5 text-[11px] font-semibold tracking-wide text-slate-500">
        <span>{spec.label}</span>
      </div>
      <Highlight theme={themes.github} code={code.trimEnd()} language={spec.prismLanguage}>
        {({ className: prismClass, style, tokens, getLineProps, getTokenProps }) => (
          <pre
            lang={spec.humanLang}
            className={cn(
              prismClass,
              'overflow-x-auto p-4 font-mono text-xs leading-relaxed text-slate-800',
            )}
            style={{ ...style, backgroundColor: 'transparent' }}
          >
            <code>
              {tokens.map((line, i) => (
                <div key={i} {...getLineProps({ line })}>
                  <span
                    aria-hidden="true"
                    className="mr-4 inline-block w-5 select-none text-right text-slate-400"
                  >
                    {i + 1}
                  </span>
                  {line.map((token, key) => (
                    <span key={key} {...getTokenProps({ token })} />
                  ))}
                </div>
              ))}
            </code>
          </pre>
        )}
      </Highlight>
    </div>
  );
}
