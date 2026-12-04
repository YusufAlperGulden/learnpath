import { useId } from 'react';
import { GraduationCap } from 'lucide-react';
import { cn } from '../ui';
import {
  DOGUS_CURRICULUM_PLAN,
  DOGUS_PROGRAM_TRACK,
  DOGUS_SEMESTER_TRACKS,
} from '../../utils/dogusTracks.generated';
import {
  isDogusTrack,
  saveDogusTrackPreference,
  type SubjectTrackKey,
} from '../../utils/tracks';

export interface DogusCourseSelectProps {
  value: SubjectTrackKey;
  onChange: (nextTrack: SubjectTrackKey) => void;
  className?: string;
}

const SEMESTERS = [1, 2, 3, 4, 5, 6, 7, 8] as const;

const ELECTIVE_GROUPS: readonly {
  label: string;
  matches: (code: string) => boolean;
}[] = [
  {
    label: 'Electives · Departmental (COME / MTH)',
    matches: (code) => code.startsWith('COME ') || code.startsWith('MTH '),
  },
  {
    label: 'Electives · Faculty Engineering (CE / CONT / EEE / IE / ME)',
    matches: (code) =>
      code.startsWith('CE ') ||
      code.startsWith('CONT ') ||
      code.startsWith('EEE ') ||
      code.startsWith('IE ') ||
      code.startsWith('ME '),
  },
  {
    label: 'Electives · Basic Sciences (BIO / CHEM / MATH / PHYS)',
    matches: (code) =>
      code.startsWith('BIO ') ||
      code.startsWith('CHEM ') ||
      code.startsWith('MATH ') ||
      code.startsWith('PHYS '),
  },
  {
    label: 'Electives · University & Languages (BA / ECON / Lang / Social)',
    matches: (code) =>
      !(
        code.startsWith('COME ') ||
        code.startsWith('MTH ') ||
        code.startsWith('CE ') ||
        code.startsWith('CONT ') ||
        code.startsWith('EEE ') ||
        code.startsWith('IE ') ||
        code.startsWith('ME ') ||
        code.startsWith('BIO ') ||
        code.startsWith('CHEM ') ||
        code.startsWith('MATH ') ||
        code.startsWith('PHYS ')
      ),
  },
];

export function DogusCourseSelect({ value, onChange, className }: DogusCourseSelectProps) {
  const selectId = useId();
  const activeDogusValue = isDogusTrack(value) ? value : '';
  const semesterTrackByNum = new Map(
    DOGUS_SEMESTER_TRACKS.map((s) => [s.semester ?? 0, s]),
  );

  const electiveCourses = DOGUS_CURRICULUM_PLAN.filter((c) => c.kind === 'ELECTIVE');

  const handleSelectChange = (raw: string) => {
    if (!raw) {
      onChange('all');
      return;
    }
    const chosen = raw as SubjectTrackKey;
    saveDogusTrackPreference(chosen);
    onChange(chosen);
  };

  return (
    <div className={cn('flex flex-col gap-1', className)}>
      <label
        htmlFor={selectId}
        className="inline-flex items-center gap-1.5 text-xs font-bold text-[#14532d]"
      >
        <GraduationCap aria-hidden="true" className="h-3.5 w-3.5 shrink-0" />
        <span>Doğuş University Course / Semester</span>
      </label>
      <select
        id={selectId}
        name="dogus_track"
        value={activeDogusValue}
        onChange={(e) => handleSelectChange(e.target.value)}
        className={cn(
          'min-h-10 w-full max-w-full rounded-xl border px-3 py-2 text-xs font-semibold transition-colors sm:text-sm',
          'focus-visible:outline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-[#14532d]',
          activeDogusValue
            ? 'border-[#14532d] bg-[#edf6f0] text-[#14532d]'
            : 'border-[#bdd6c6] bg-[#f8fbf9] text-slate-800 hover:border-[#14532d]/60',
        )}
      >
        <option value="">Choose a Doğuş CE course or semester...</option>
        <optgroup label="Program">
          <option value={DOGUS_PROGRAM_TRACK.key}>
            {DOGUS_PROGRAM_TRACK.label} ({DOGUS_PROGRAM_TRACK.diagnosticCount}Q)
          </option>
        </optgroup>

        {SEMESTERS.map((sem) => {
          const semTrack = semesterTrackByNum.get(sem);
          const compulsoryInSem = DOGUS_CURRICULUM_PLAN.filter(
            (c) => c.semester === sem && c.kind === 'COMPULSORY',
          );
          return (
            <optgroup key={sem} label={`Semester ${sem}`}>
              {semTrack ? (
                <option value={semTrack.key}>
                  All Semester {sem} courses ({semTrack.diagnosticCount}Q · {semTrack.topicCount}{' '}
                  units)
                </option>
              ) : (
                <option value={`sem${sem}`} disabled>
                  All Semester {sem} courses (upcoming batch)
                </option>
              )}
              {compulsoryInSem.map((course) => {
                const isActive = course.activeTopicCount > 0 && !course.excluded;
                const suffix = course.excluded
                  ? ' — Internship / Project'
                  : !isActive
                    ? ' — Upcoming batch'
                    : '';
                return (
                  <option
                    key={course.trackKey}
                    value={course.trackKey}
                    disabled={!isActive}
                  >
                    {course.code} · {course.nameEn} ({course.ects} ECTS){suffix}
                  </option>
                );
              })}
            </optgroup>
          );
        })}

        {ELECTIVE_GROUPS.map((group) => {
          const groupCourses = electiveCourses.filter((c) => group.matches(c.code));
          if (groupCourses.length === 0) return null;
          return (
            <optgroup key={group.label} label={group.label}>
              {groupCourses.map((course) => {
                const isActive = course.activeTopicCount > 0 && !course.excluded;
                const suffix = course.excluded
                  ? ' — Seminar / Volunteering'
                  : !isActive
                    ? ' — Upcoming batch'
                    : '';
                return (
                  <option
                    key={course.trackKey}
                    value={course.trackKey}
                    disabled={!isActive}
                  >
                    {course.code} · {course.nameEn} ({course.ects} ECTS · Sem {course.semester})
                    {suffix}
                  </option>
                );
              })}
            </optgroup>
          );
        })}
      </select>
    </div>
  );
}
