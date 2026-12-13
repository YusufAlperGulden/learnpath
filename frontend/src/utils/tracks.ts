export type SubjectTrackKey =
  | 'all'
  | 'python'
  | 'come'
  | 'networks'
  | 'matlab'
  | 'italian'
  | 'systems';

export interface SubjectTrackMeta {
  key: SubjectTrackKey;
  label: string;
  shortLabel: string;
  diagnosticCount: number;
  topicCount: number;
  examTitle: string;
  slugs: readonly string[];
}

export const SUBJECT_TRACKS: readonly SubjectTrackMeta[] = [
  {
    key: 'all',
    label: 'All Subjects',
    shortLabel: 'All Subjects',
    diagnosticCount: 48,
    topicCount: 24,
    examTitle: 'Multi-Subject Placement Test',
    slugs: [],
  },
  {
    key: 'python',
    label: 'Python Programming',
    shortLabel: 'Python',
    diagnosticCount: 12,
    topicCount: 6,
    examTitle: 'Python Placement Test',
    slugs: [
      'variables',
      'operators',
      'conditionals',
      'loops',
      'functions',
      'data-structures',
    ],
  },
  {
    key: 'come',
    label: 'Computer Engineering Core (COME)',
    shortLabel: 'COME Core',
    diagnosticCount: 12,
    topicCount: 6,
    examTitle: 'Computer Engineering Placement Test',
    slugs: [
      'come-discrete-structures',
      'come-oop-design',
      'come-algorithms-dsa',
      'come-computer-architecture',
      'come-operating-systems',
      'come-software-engineering',
    ],
  },
  {
    key: 'networks',
    label: 'Computer Networks Engineering',
    shortLabel: 'Computer Networks',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'Computer Networks Placement Test',
    slugs: ['net-osi-tcpip', 'net-ip-routing', 'net-transport-security'],
  },
  {
    key: 'matlab',
    label: 'MATLAB & Numerical Computing',
    shortLabel: 'MATLAB',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'MATLAB Placement Test',
    slugs: ['matlab-matrices', 'matlab-plotting', 'matlab-numerical'],
  },
  {
    key: 'italian',
    label: 'Introduction to Italian',
    shortLabel: 'Italian',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'Italian Placement Test',
    slugs: ['italian-greetings', 'italian-grammar', 'italian-conversation'],
  },
  {
    key: 'systems',
    label: 'SQL, Linux & Cybersecurity',
    shortLabel: 'SQL, Linux & Cyber',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'Systems & Security Placement Test',
    slugs: ['sql-relational', 'git-linux-cli', 'cyber-network-defense'],
  },
] as const;

export function parseSubjectTrack(raw: string | null | undefined): SubjectTrackKey {
  const normalized = (raw || '').trim().toLowerCase();
  const match = SUBJECT_TRACKS.find((t) => t.key === normalized);
  return match ? match.key : 'all';
}

export function getSubjectTrackMeta(track: SubjectTrackKey): SubjectTrackMeta {
  return SUBJECT_TRACKS.find((t) => t.key === track) ?? SUBJECT_TRACKS[0];
}

export function inferTrackFromTopic(slugOrName: string): Exclude<SubjectTrackKey, 'all'> {
  const lower = slugOrName.toLowerCase();
  if (
    lower.startsWith('come-') ||
    lower.includes('come 2') ||
    lower.includes('come 3') ||
    lower.includes('come software') ||
    lower.includes('discrete computational') ||
    lower.includes('object-oriented programming') ||
    lower.includes('computer organization') ||
    lower.includes('operating systems') ||
    lower.includes('software engineering')
  ) {
    return 'come';
  }
  if (lower.startsWith('net-') || lower.includes('computer networks')) {
    return 'networks';
  }
  if (lower.startsWith('matlab-') || lower.includes('matlab')) {
    return 'matlab';
  }
  if (lower.startsWith('italian-') || lower.includes('italian')) {
    return 'italian';
  }
  if (
    lower.startsWith('sql-') ||
    lower.startsWith('git-') ||
    lower.startsWith('cyber-') ||
    lower.includes('sql') ||
    lower.includes('relational database') ||
    lower.includes('linux') ||
    lower.includes('cybersecurity')
  ) {
    return 'systems';
  }
  return 'python';
}

export function inferDefaultTrackFromGoal(learningGoal?: string | null): SubjectTrackKey {
  const goal = (learningGoal || '').trim().toUpperCase();
  if (goal === 'COMPUTER_ENGINEERING_CORE') return 'come';
  if (goal === 'COMPUTER_NETWORKS') return 'networks';
  if (goal === 'MATLAB_ENGINEERING') return 'matlab';
  if (goal === 'ITALIAN_LANGUAGE') return 'italian';
  if (goal === 'SYSTEMS_AND_SQL') return 'systems';
  if (
    goal === 'PYTHON_FUNDAMENTALS' ||
    goal === 'DATA_SCIENCE' ||
    goal === 'WEB_DEVELOPMENT' ||
    goal === 'AUTOMATION' ||
    goal === 'ALGORITHMS_PREP'
  ) {
    return 'python';
  }
  return 'all';
}

export function describeGoalHeadline(learningGoal?: string | null): string {
  const goal = (learningGoal || '').trim().toUpperCase();
  if (goal === 'COMPUTER_ENGINEERING_CORE') {
    return 'Your Doğuş Computer Engineering (COME) core path starts here.';
  }
  if (goal === 'COMPUTER_NETWORKS') {
    return 'Your Computer Networks Engineering path starts here.';
  }
  if (goal === 'MATLAB_ENGINEERING') {
    return 'Your MATLAB & Numerical Computing path starts here.';
  }
  if (goal === 'ITALIAN_LANGUAGE') {
    return 'Il tuo percorso inizia qui — Your Italian journey starts here.';
  }
  if (goal === 'SYSTEMS_AND_SQL') {
    return 'Your SQL, Linux & Cybersecurity path starts here.';
  }
  return 'Your personalized engineering & language path starts here.';
}
