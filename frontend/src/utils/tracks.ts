import {
  DOGUS_PROGRAM_TRACK,
  DOGUS_SEMESTER_TRACKS,
  DOGUS_TRACKS,
  SLUG_TO_COURSE_CODES,
  SLUG_TO_PRIMARY_SEMESTER,
  SLUG_TO_TRACK_KEYS,
  type DogusTrackKey,
} from './dogusTracks.generated';

export type LegacyTrackKey =
  | 'all'
  | 'python'
  | 'come'
  | 'networks'
  | 'matlab'
  | 'italian'
  | 'systems';

export type SubjectTrackKey = LegacyTrackKey | DogusTrackKey;

export interface SubjectTrackMeta {
  key: SubjectTrackKey;
  code?: string;
  label: string;
  shortLabel: string;
  description?: string;
  diagnosticCount: number;
  topicCount: number;
  examTitle: string;
  slugs: readonly string[];
  semester?: number;
  ects?: number;
  kind?: 'LEGACY' | 'PROGRAM' | 'SEMESTER' | 'COMPULSORY' | 'ELECTIVE';
  electivePool?: string | null;
}

export const DIAGNOSTIC_MAX_QUESTIONS = 40;
export const DOGUS_SEMESTER_STORAGE_KEY = 'learnpath.dogus.semester';

const PYTHON_SLUGS = [
  'variables',
  'operators',
  'conditionals',
  'loops',
  'functions',
  'data-structures',
] as const;
const NETWORKS_SLUGS = [
  'net-osi-tcpip',
  'net-ip-routing',
  'net-transport-security',
] as const;
const MATLAB_SLUGS = [
  'matlab-matrices',
  'matlab-plotting',
  'matlab-numerical',
] as const;
const ITALIAN_SLUGS = [
  'italian-greetings',
  'italian-grammar',
  'italian-conversation',
] as const;
const SYSTEMS_SLUGS = [
  'sql-relational',
  'git-linux-cli',
  'cyber-network-defense',
] as const;

export const LEGACY_TOPIC_SLUGS: ReadonlySet<string> = new Set([
  ...PYTHON_SLUGS,
  ...NETWORKS_SLUGS,
  ...MATLAB_SLUGS,
  ...ITALIAN_SLUGS,
  ...SYSTEMS_SLUGS,
]);

const TOTAL_UNIQUE_CATALOG_TOPICS = (() => {
  const all = new Set<string>(LEGACY_TOPIC_SLUGS);
  for (const slug of DOGUS_PROGRAM_TRACK.slugs) {
    all.add(slug);
  }
  return all.size;
})();

export const SUBJECT_TRACKS: readonly SubjectTrackMeta[] = [
  {
    key: 'all',
    label: 'All Subjects',
    shortLabel: 'All Subjects',
    diagnosticCount: Math.min(DIAGNOSTIC_MAX_QUESTIONS, TOTAL_UNIQUE_CATALOG_TOPICS * 2),
    topicCount: TOTAL_UNIQUE_CATALOG_TOPICS,
    examTitle: 'Multi-Subject Placement Test',
    slugs: [],
    kind: 'LEGACY',
  },
  {
    key: 'python',
    label: 'Python Programming',
    shortLabel: 'Python',
    diagnosticCount: 12,
    topicCount: 6,
    examTitle: 'Python Placement Test',
    slugs: PYTHON_SLUGS,
    kind: 'LEGACY',
  },
  {
    key: 'come',
    label: 'Computer Engineering Core (COME)',
    shortLabel: 'COME Core',
    diagnosticCount: 12,
    topicCount: 6,
    examTitle: 'Computer Engineering Placement Test',
    slugs: [
      'come211-logic-proofs',
      'come207-cpp-classes-raii',
      'come218-linear-structures',
      'come226-data-rep-isa',
      'come361-processes-threads-scheduling',
      'come342-sdlc-agile-requirements',
    ],
  },
  {
    key: 'networks',
    label: 'Computer Networks Engineering',
    shortLabel: 'Computer Networks',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'Computer Networks Placement Test',
    slugs: NETWORKS_SLUGS,
    kind: 'LEGACY',
  },
  {
    key: 'matlab',
    label: 'MATLAB & Numerical Computing',
    shortLabel: 'MATLAB',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'MATLAB Placement Test',
    slugs: MATLAB_SLUGS,
    kind: 'LEGACY',
  },
  {
    key: 'italian',
    label: 'Introduction to Italian',
    shortLabel: 'Italian',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'Italian Placement Test',
    slugs: ITALIAN_SLUGS,
    kind: 'LEGACY',
  },
  {
    key: 'systems',
    label: 'SQL, Linux & Cybersecurity',
    shortLabel: 'SQL, Linux & Cyber',
    diagnosticCount: 6,
    topicCount: 3,
    examTitle: 'Systems & Security Placement Test',
    slugs: SYSTEMS_SLUGS,
    kind: 'LEGACY',
  },
] as const;

export const ALL_TRACKS: readonly SubjectTrackMeta[] = [
  ...SUBJECT_TRACKS,
  DOGUS_PROGRAM_TRACK,
  ...DOGUS_SEMESTER_TRACKS,
  ...DOGUS_TRACKS,
];

const TRACK_BY_KEY = new Map<string, SubjectTrackMeta>(
  ALL_TRACKS.map((t) => [t.key, t]),
);

const DOGUS_TRACK_SET = new Set<string>([
  DOGUS_PROGRAM_TRACK.key,
  ...DOGUS_SEMESTER_TRACKS.map((t) => t.key),
  ...DOGUS_TRACKS.map((t) => t.key),
]);

export function isDogusTrack(track: string | null | undefined): track is DogusTrackKey {
  return Boolean(track && DOGUS_TRACK_SET.has(track));
}

export function parseSubjectTrack(raw: string | null | undefined): SubjectTrackKey {
  const normalized = (raw || '').trim().toLowerCase();
  const match = TRACK_BY_KEY.get(normalized);
  return match ? match.key : 'all';
}

export function getSubjectTrackMeta(track: SubjectTrackKey): SubjectTrackMeta {
  return TRACK_BY_KEY.get(track) ?? SUBJECT_TRACKS[0];
}

export function trackContainsTopic(trackKey: SubjectTrackKey, slug: string): boolean {
  if (trackKey === 'all') {
    return LEGACY_TOPIC_SLUGS.has(slug);
  }
  const meta = TRACK_BY_KEY.get(trackKey);
  if (!meta) return false;
  return meta.slugs.includes(slug);
}

export function getCourseCodesForSlug(slug: string | null | undefined): readonly string[] {
  if (!slug) return [];
  return SLUG_TO_COURSE_CODES[slug] ?? [];
}

export function getTrackKeysForSlug(slug: string | null | undefined): readonly DogusTrackKey[] {
  if (!slug) return [];
  return SLUG_TO_TRACK_KEYS[slug] ?? [];
}

export function getPrimarySemesterForSlug(slug: string | null | undefined): number | null {
  if (!slug) return null;
  return SLUG_TO_PRIMARY_SEMESTER[slug] ?? null;
}

export function getSavedDogusSemester(): DogusTrackKey | null {
  try {
    const raw = window.localStorage.getItem(DOGUS_SEMESTER_STORAGE_KEY);
    if (raw && DOGUS_SEMESTER_TRACKS.some((s) => s.key === raw)) {
      return raw as DogusTrackKey;
    }
  } catch {
    // Ignore storage access errors (private browsing / restricted iframe)
  }
  return null;
}

export function saveDogusTrackPreference(track: SubjectTrackKey): void {
  try {
    const meta = TRACK_BY_KEY.get(track);
    if (!meta) return;
    if (meta.kind === 'SEMESTER') {
      window.localStorage.setItem(DOGUS_SEMESTER_STORAGE_KEY, meta.key);
    } else if (meta.semester) {
      const semKey = `sem${meta.semester}`;
      if (DOGUS_SEMESTER_TRACKS.some((s) => s.key === semKey)) {
        window.localStorage.setItem(DOGUS_SEMESTER_STORAGE_KEY, semKey);
      }
    }
  } catch {
    // Ignore storage access errors
  }
}

export function inferTrackFromTopic(slugOrName: string): Exclude<LegacyTrackKey, 'all'> {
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
  if (lower.startsWith('italian-') || lower.startsWith('ita10') || lower.includes('italian')) {
    return 'italian';
  }
  if (
    lower.startsWith('sql-') ||
    lower.startsWith('git-') ||
    lower.startsWith('cyber-') ||
    lower.startsWith('come381-') ||
    lower.startsWith('come361-') ||
    lower.includes('relational databases') ||
    lower.includes('linux') ||
    lower.includes('cybersecurity')
  ) {
    return 'systems';
  }
  return 'python';
}

export function inferDefaultTrackFromGoal(learningGoal?: string | null): SubjectTrackKey {
  const goal = (learningGoal || '').trim().toUpperCase();
  if (goal === 'DOGUS_COMPUTER_ENGINEERING') {
    return getSavedDogusSemester() ?? 'dogus-ce';
  }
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
  if (goal === 'DOGUS_COMPUTER_ENGINEERING') {
    return 'Your Doğuş University Computer Engineering path starts here.';
  }
  if (goal === 'COMPUTER_ENGINEERING_CORE') {
    return 'Your Doğuş Computer Engineering core path starts here.';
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
