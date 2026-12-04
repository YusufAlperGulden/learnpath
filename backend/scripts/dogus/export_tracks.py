"""Generates `frontend/src/utils/dogusTracks.generated.ts` from `scripts.dogus.course_registry`.

Run from `backend/`:
    python -m scripts.dogus.export_tracks

Strictly deterministic and offline (never accesses the network).
"""

from __future__ import annotations

import json
from collections import defaultdict
from pathlib import Path

from scripts.dogus.course_registry import (
    DOGUS_COURSES,
    DOGUS_CURRICULUM_EDITION,
    DOGUS_PROGRAM,
    course_tracks,
    program_track,
    semester_tracks,
)

DIAGNOSTIC_QUESTIONS_PER_TOPIC = 2
DIAGNOSTIC_MAX_QUESTIONS = 40

REPO_ROOT = Path(__file__).resolve().parents[3]
DEFAULT_OUTPUT_PATH = REPO_ROOT / "frontend" / "src" / "utils" / "dogusTracks.generated.ts"


def _ts_json(value: object, indent: int = 2) -> str:
    return json.dumps(value, ensure_ascii=False, indent=indent)


def render_dogus_tracks_ts() -> str:
    """Builds the exact TypeScript source string for `dogusTracks.generated.ts`."""
    active_courses = course_tracks()
    active_semesters = semester_tracks()
    prog_slugs = program_track()

    course_by_key = {c.track_key: c for c in DOGUS_COURSES}

    dogus_track_keys: list[str] = ["dogus-ce", *active_semesters.keys(), *active_courses.keys()]
    key_union = " | ".join(json.dumps(k) for k in dogus_track_keys)

    program_meta = {
        "key": "dogus-ce",
        "label": "Doğuş University · Computer Engineering (All Seeded Courses)",
        "shortLabel": "Doğuş CE",
        "description": (
            "Unified diagnostic and semester-columned prerequisite roadmap across seeded "
            "Doğuş University Computer Engineering (English) courses."
        ),
        "diagnosticCount": min(
            DIAGNOSTIC_MAX_QUESTIONS,
            len(prog_slugs) * DIAGNOSTIC_QUESTIONS_PER_TOPIC,
        ),
        "topicCount": len(prog_slugs),
        "examTitle": "Doğuş CE Program Placement Test",
        "slugs": list(prog_slugs),
        "kind": "PROGRAM",
    }

    semester_metas = []
    for sem_key, slugs in active_semesters.items():
        sem_num = int(sem_key.removeprefix("sem"))
        semester_metas.append(
            {
                "key": sem_key,
                "label": f"All Semester {sem_num} Courses",
                "shortLabel": f"Semester {sem_num}",
                "description": (
                    f"Combined diagnostic and study roadmap for seeded Semester {sem_num} "
                    f"Doğuş University Computer Engineering courses."
                ),
                "diagnosticCount": min(
                    DIAGNOSTIC_MAX_QUESTIONS,
                    len(slugs) * DIAGNOSTIC_QUESTIONS_PER_TOPIC,
                ),
                "topicCount": len(slugs),
                "examTitle": f"Doğuş CE Semester {sem_num} Placement Test",
                "slugs": list(slugs),
                "semester": sem_num,
                "kind": "SEMESTER",
            }
        )

    course_metas = []
    for track_key, slugs in active_courses.items():
        course = course_by_key[track_key]
        course_metas.append(
            {
                "key": track_key,
                "code": course.code,
                "label": f"{course.code} · {course.name_en}",
                "shortLabel": course.code,
                "description": (
                    f"Semester {course.semester} · {course.ects} ECTS · "
                    f"{course.kind.capitalize()} ({course.hours_tal} T+A+L)."
                ),
                "diagnosticCount": min(
                    DIAGNOSTIC_MAX_QUESTIONS,
                    len(slugs) * DIAGNOSTIC_QUESTIONS_PER_TOPIC,
                ),
                "topicCount": len(slugs),
                "examTitle": f"{course.code} Placement Test",
                "slugs": list(slugs),
                "semester": course.semester,
                "ects": course.ects,
                "kind": course.kind,
                "electivePool": course.elective_pool,
            }
        )

    full_plan_items = [
        {
            "code": c.code,
            "trackKey": c.track_key,
            "nameEn": c.name_en,
            "nameTr": c.name_tr,
            "semester": c.semester,
            "kind": c.kind,
            "electivePool": c.elective_pool,
            "hoursTal": c.hours_tal,
            "ects": c.ects,
            "activeTopicCount": len(c.topic_slugs),
            "plannedTopicCount": len(c.planned_topic_slugs),
            "excluded": c.excluded,
            "programmingLanguage": c.programming_language,
            "sourceUrl": c.source_url,
        }
        for c in DOGUS_COURSES
    ]

    slug_to_tracks: dict[str, list[str]] = defaultdict(list)
    slug_to_codes: dict[str, list[str]] = defaultdict(list)
    slug_to_semester: dict[str, int] = {}

    for slug in prog_slugs:
        slug_to_tracks[slug].append("dogus-ce")
    for sem_key, slugs in active_semesters.items():
        for slug in slugs:
            if sem_key not in slug_to_tracks[slug]:
                slug_to_tracks[slug].append(sem_key)
    for course in DOGUS_COURSES:
        for slug in course.topic_slugs:
            if course.track_key not in slug_to_tracks[slug]:
                slug_to_tracks[slug].append(course.track_key)
            if course.code not in slug_to_codes[slug]:
                slug_to_codes[slug].append(course.code)
            if slug not in slug_to_semester:
                slug_to_semester[slug] = course.semester

    lines = [
        "// AUTO-GENERATED by `python -m scripts.dogus.export_tracks` — DO NOT EDIT MANUALLY.",
        f"// Program: {DOGUS_PROGRAM} ({DOGUS_CURRICULUM_EDITION})",
        "",
        f"export type DogusTrackKey = {key_union};",
        "",
        "export interface DogusTrackMeta {",
        "  key: DogusTrackKey;",
        "  code?: string;",
        "  label: string;",
        "  shortLabel: string;",
        "  description: string;",
        "  diagnosticCount: number;",
        "  topicCount: number;",
        "  examTitle: string;",
        "  slugs: readonly string[];",
        "  semester?: number;",
        "  ects?: number;",
        "  kind: 'PROGRAM' | 'SEMESTER' | 'COMPULSORY' | 'ELECTIVE';",
        "  electivePool?: string | null;",
        "}",
        "",
        "export interface DogusCurriculumPlanEntry {",
        "  code: string;",
        "  trackKey: string;",
        "  nameEn: string;",
        "  nameTr: string | null;",
        "  semester: number;",
        "  kind: 'COMPULSORY' | 'ELECTIVE';",
        "  electivePool: string | null;",
        "  hoursTal: string;",
        "  ects: number;",
        "  activeTopicCount: number;",
        "  plannedTopicCount: number;",
        "  excluded: boolean;",
        "  programmingLanguage: string | null;",
        "  sourceUrl: string;",
        "}",
        "",
        f"export const DOGUS_PROGRAM_TRACK: DogusTrackMeta = {_ts_json(program_meta)};",
        "",
        (
            "export const DOGUS_SEMESTER_TRACKS: readonly DogusTrackMeta[] = "
            f"{_ts_json(semester_metas)};"
        ),
        "",
        f"export const DOGUS_TRACKS: readonly DogusTrackMeta[] = {_ts_json(course_metas)};",
        "",
        (
            "export const DOGUS_CURRICULUM_PLAN: readonly DogusCurriculumPlanEntry[] = "
            f"{_ts_json(full_plan_items)};"
        ),
        "",
        (
            "export const SLUG_TO_TRACK_KEYS: Readonly<Record<string, readonly DogusTrackKey[]>> = "
            f"{_ts_json(dict(slug_to_tracks))};"
        ),
        "",
        (
            "export const SLUG_TO_COURSE_CODES: Readonly<Record<string, readonly string[]>> = "
            f"{_ts_json(dict(slug_to_codes))};"
        ),
        "",
        (
            "export const SLUG_TO_PRIMARY_SEMESTER: Readonly<Record<string, number>> = "
            f"{_ts_json(slug_to_semester)};"
        ),
        "",
    ]
    return "\n".join(lines)


def write_dogus_tracks_ts(output_path: Path = DEFAULT_OUTPUT_PATH) -> Path:
    output_path.parent.mkdir(parents=True, exist_ok=True)
    content = render_dogus_tracks_ts()
    output_path.write_bytes(content.encode("utf-8"))
    return output_path


def main() -> None:
    written = write_dogus_tracks_ts()
    print(f"Generated {written}")


if __name__ == "__main__":
    main()
