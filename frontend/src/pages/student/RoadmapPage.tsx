import { useEffect, useId, useMemo, useState } from 'react';
import { Link, useSearchParams } from 'react-router-dom';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { Background, Controls, ReactFlow, type Edge, type Node } from '@xyflow/react';
import '@xyflow/react/dist/style.css';
import { BookOpen, Compass, GraduationCap, Lock } from 'lucide-react';
import { studentApi } from '../../api/student';
import { AppLayout } from '../../components/layout/AppLayout';
import { DogusCourseSelect } from '../../components/student/DogusCourseSelect';
import { Badge, Card, cn } from '../../components/ui';
import {
  SUBJECT_TRACKS,
  getCourseCodesForSlug,
  getPrimarySemesterForSlug,
  getSubjectTrackMeta,
  getTrackKeysForSlug,
  inferTrackFromTopic,
  isDogusTrack,
  parseSubjectTrack,
  trackContainsTopic,
  type LegacyTrackKey,
  type SubjectTrackKey,
} from '../../utils/tracks';

const TRACK_COLUMN_INDEX: Record<Exclude<LegacyTrackKey, 'all'>, number> = {
  python: 0,
  come: 1,
  networks: 2,
  systems: 3,
  matlab: 4,
  italian: 5,
};

export function RoadmapPage() {
  const queryClient = useQueryClient();
  const manualCheckboxId = useId();
  const manualHintId = useId();
  const [searchParams, setSearchParams] = useSearchParams();
  const activeTrack = parseSubjectTrack(searchParams.get('track'));
  const [selectedTopicId, setSelectedTopicId] = useState<string | null>(null);

  useEffect(() => {
    document.title = 'Prerequisite Learning Roadmap | LearnPath';
  }, []);

  const { data, isLoading } = useQuery({
    queryKey: ['learning-path'],
    queryFn: studentApi.getLearningPath,
  });

  const toggleManualMutation = useMutation({
    mutationFn: ({ topicId, completed }: { topicId: string; completed: boolean }) =>
      studentApi.toggleTopicManualCompletion(topicId, completed),
    onSuccess: async () => {
      await Promise.all([
        queryClient.invalidateQueries({ queryKey: ['learning-path'] }),
        queryClient.invalidateQueries({ queryKey: ['topic-progress'] }),
      ]);
    },
  });

  const allNodes = data?.nodes ?? [];
  const nameById = useMemo(
    () => new Map(allNodes.map((n) => [n.topic_id, n.name])),
    [allNodes],
  );

  const filteredNodes = useMemo(
    () => allNodes.filter((n) => trackContainsTopic(activeTrack, n.slug)),
    [allNodes, activeTrack],
  );

  const inspectedNode = useMemo(
    () =>
      filteredNodes.find((n) => n.topic_id === selectedTopicId) ??
      filteredNodes.find((n) => n.topic_id === data?.recommended_next_topic_id) ??
      filteredNodes[0] ??
      null,
    [filteredNodes, selectedTopicId, data?.recommended_next_topic_id],
  );

  const inspectedCourseCodes = useMemo(
    () => getCourseCodesForSlug(inspectedNode?.slug),
    [inspectedNode?.slug],
  );

  const inspectedDiagnosticTrackKey: SubjectTrackKey = useMemo(() => {
    if (!inspectedNode) return activeTrack === 'all' ? 'python' : activeTrack;
    if (isDogusTrack(activeTrack)) {
      const courseKeys = getTrackKeysForSlug(inspectedNode.slug).filter(
        (k) => k !== 'dogus-ce' && !k.startsWith('sem'),
      );
      return courseKeys[0] ?? activeTrack;
    }
    return inferTrackFromTopic(inspectedNode.slug || inspectedNode.name);
  }, [inspectedNode, activeTrack]);

  const inspectedTrackMeta = getSubjectTrackMeta(inspectedDiagnosticTrackKey);

  const { flowNodes, flowEdges } = useMemo(() => {
    const visibleIds = new Set(filteredNodes.map((n) => n.topic_id));
    const rowCounters: Record<string, number> = {};
    const dogusMode = isDogusTrack(activeTrack);

    const flowNodesResult: Node[] = filteredNodes.map((topic, idx) => {
      const gateTag = topic.is_locked ? 'LOCKED' : topic.mastery_status;
      const studyTag = topic.is_manually_completed ? ' · Self-Studied ✓' : '';
      const codes = getCourseCodesForSlug(topic.slug);
      const semNum = getPrimarySemesterForSlug(topic.slug);

      let position: { x: number; y: number };
      let labelPrefix = `${topic.display_order}. `;

      if (dogusMode) {
        const effectiveSem = semNum ?? 1;
        const semKey = `sem-${effectiveSem}`;
        const semRow = rowCounters[semKey] ?? 0;
        rowCounters[semKey] = semRow + 1;
        position = {
          x: (effectiveSem - 1) * 315 + 35,
          y: semRow * 145 + 35,
        };
        const codeTag = codes.length > 0 ? `${codes.join(' / ')} · ` : '';
        labelPrefix = `Sem ${effectiveSem} · ${codeTag}`;
      } else if (activeTrack === 'all') {
        const legacyKey = inferTrackFromTopic(topic.slug || topic.name);
        const trackRow = rowCounters[legacyKey] ?? 0;
        rowCounters[legacyKey] = trackRow + 1;
        position = {
          x: TRACK_COLUMN_INDEX[legacyKey] * 305 + 35,
          y: trackRow * 135 + 35,
        };
      } else {
        position = {
          x: (idx % 2) * 320 + 45,
          y: Math.floor(idx / 2) * 145 + 35,
        };
      }

      const isSelected = inspectedNode?.topic_id === topic.topic_id;

      return {
        id: topic.topic_id,
        position,
        data: {
          label: `${labelPrefix}${topic.name} [${gateTag}${studyTag}]`,
        },
        style: {
          borderRadius: '12px',
          padding: '12px',
          border: isSelected
            ? '3px solid #0f3f22'
            : topic.is_locked
              ? '2px dashed #94a3b8'
              : topic.mastery_status === 'MASTERED'
                ? '2px solid #14532d'
                : '2px solid #4d8b68',
          background: topic.is_locked
            ? '#f8fafc'
            : topic.mastery_status === 'MASTERED'
              ? '#e6f2eb'
              : topic.is_manually_completed
                ? '#f2f8f4'
                : '#ffffff',
          color: '#0f172a',
          fontWeight: 600,
          width: 270,
          cursor: 'pointer',
        },
      };
    });

    const flowEdgesResult: Edge[] = (data?.edges ?? [])
      .filter(
        (edge) => visibleIds.has(edge.prerequisite_topic_id) && visibleIds.has(edge.topic_id),
      )
      .map((edge) => ({
        id: `${edge.prerequisite_topic_id}->${edge.topic_id}`,
        source: edge.prerequisite_topic_id,
        target: edge.topic_id,
        animated: true,
      }));

    return { flowNodes: flowNodesResult, flowEdges: flowEdgesResult };
  }, [filteredNodes, data?.edges, activeTrack, inspectedNode?.topic_id]);

  const setTrackFilter = (next: SubjectTrackKey) => {
    setSelectedTopicId(null);
    setSearchParams(next === 'all' ? {} : { track: next });
  };

  return (
    <AppLayout
      pageTitle="Multi-Discipline & Doğuş CE Prerequisite Roadmap"
      pageSubtitle="Self-study completion tracks your personal study checklist, while exam mastery (>= 70%) unlocks downstream prerequisite topics across core subjects and Doğuş University Computer Engineering semesters."
    >
      <search aria-label="Filter curriculum roadmap" className="mb-4 space-y-3">
        <div className="flex flex-col gap-3 rounded-2xl border border-[#dce6df] bg-white p-4 lg:flex-row lg:items-end lg:justify-between">
          <div
            role="group"
            aria-label="Filter roadmap by core subject track"
            className="flex flex-wrap items-center gap-2"
          >
            {SUBJECT_TRACKS.map((tr) => {
              const selected = activeTrack === tr.key;
              const count =
                allNodes.filter((n) => trackContainsTopic(tr.key, n.slug)).length || tr.topicCount;
              return (
                <button
                  key={tr.key}
                  type="button"
                  aria-pressed={selected}
                  onClick={() => setTrackFilter(tr.key)}
                  className={cn(
                    'inline-flex min-h-9 items-center gap-2 rounded-full border px-3.5 py-1.5 text-xs font-semibold transition-colors',
                    selected
                      ? 'border-[#14532d] bg-[#14532d] text-white shadow-2xs'
                      : 'border-[#dce6df] bg-white text-slate-700 hover:border-[#14532d]/40 hover:bg-[#f4faf6]',
                  )}
                >
                  <span>{tr.shortLabel}</span>
                  <span
                    className={cn(
                      'rounded-full px-1.5 py-0.2 text-[10px] font-bold',
                      selected ? 'bg-white/20 text-white' : 'bg-[#e8f2ec] text-[#14532d]',
                    )}
                  >
                    {count}
                  </span>
                </button>
              );
            })}
          </div>

          <DogusCourseSelect
            value={activeTrack}
            onChange={setTrackFilter}
            className="w-full lg:w-96"
          />
        </div>

        {activeTrack === 'all' ? (
          <div className="flex flex-wrap items-center justify-between gap-2 rounded-xl border border-[#c6ded0] bg-[#edf6f0] px-4 py-2.5 text-xs text-slate-800">
            <p>
              <strong className="font-semibold text-[#14532d]">Doğuş University Curriculum:</strong>{' '}
              All Subjects displays the 5 core tracks so the graph stays readable. Choose{' '}
              <strong>Doğuş CE</strong> or any <strong>Semester / Course</strong> in the selector
              above to inspect the semester-columned course roadmap.
            </p>
            <button
              type="button"
              onClick={() => setTrackFilter('dogus-ce')}
              className="shrink-0 rounded-lg bg-[#14532d] px-3 py-1.5 font-semibold text-white hover:bg-[#0f3f22]"
            >
              Open Doğuş CE Roadmap
            </button>
          </div>
        ) : null}

        <div className="flex flex-wrap gap-2">
          <Badge tone="success">MASTERED (&gt;= 70% Exam Gate)</Badge>
          <Badge tone="warning">NEEDS_PRACTICE (&lt; 70%)</Badge>
          <Badge tone="info">Self-Studied ✓ (Manual Checklist)</Badge>
          <Badge tone="neutral">LOCKED (Unmet Prerequisite)</Badge>
          {isDogusTrack(activeTrack) ? (
            <Badge tone="info">Layout: Semester Columns (1–8)</Badge>
          ) : null}
        </div>
      </search>

      <div className="grid gap-6 lg:grid-cols-3">
        <Card className="h-[540px] overflow-hidden p-0 lg:col-span-2">
          {isLoading ? (
            <div className="flex h-full items-center justify-center text-sm text-slate-600">
              Loading curriculum graph...
            </div>
          ) : flowNodes.length === 0 ? (
            <div className="flex h-full items-center justify-center p-6 text-sm text-slate-600">
              No curriculum topics seeded yet. Run <code>python -m scripts.seed_data</code> in{' '}
              <code>backend/</code>.
            </div>
          ) : (
            <ReactFlow
              key={activeTrack}
              nodes={flowNodes}
              edges={flowEdges}
              fitView
              onNodeClick={(_, node) => setSelectedTopicId(node.id)}
            >
              <Background />
              <Controls />
            </ReactFlow>
          )}
        </Card>

        <Card className="flex flex-col justify-between space-y-4">
          {inspectedNode ? (
            <>
              <div className="space-y-3">
                <div className="flex flex-wrap items-center gap-2">
                  <Badge tone="neutral">Topic {inspectedNode.display_order}</Badge>
                  {inspectedCourseCodes.map((code) => (
                    <Badge key={code} tone="success">
                      {code}
                    </Badge>
                  ))}
                  <Badge tone="info">{inspectedTrackMeta.shortLabel}</Badge>
                  <Badge
                    tone={
                      inspectedNode.is_locked
                        ? 'neutral'
                        : inspectedNode.mastery_status === 'MASTERED'
                          ? 'success'
                          : 'warning'
                    }
                  >
                    {inspectedNode.is_locked ? 'LOCKED' : inspectedNode.mastery_status}
                  </Badge>
                  {inspectedNode.is_manually_completed ? (
                    <Badge tone="info">Self-Studied ✓</Badge>
                  ) : null}
                </div>

                <h2 className="text-lg font-bold text-slate-900">{inspectedNode.name}</h2>
                <p className="text-sm text-slate-600">{inspectedNode.description}</p>

                <dl className="space-y-1.5 border-t border-slate-100 pt-3 text-xs">
                  <div className="flex justify-between">
                    <dt className="text-slate-500">Latest Exam Score</dt>
                    <dd className="font-semibold text-slate-900">
                      {inspectedNode.latest_score_percent !== null
                        ? `${inspectedNode.latest_score_percent.toFixed(1)}%`
                        : 'Not yet taken'}
                    </dd>
                  </div>
                  <div className="flex justify-between">
                    <dt className="text-slate-500">Exam Gate Status</dt>
                    <dd className="font-semibold text-slate-900">
                      {inspectedNode.mastery_status}
                    </dd>
                  </div>
                </dl>

                <div className="rounded-xl border border-slate-200 bg-slate-50 p-3.5">
                  <div className="flex items-start gap-2.5">
                    <input
                      id={manualCheckboxId}
                      name="is_manually_completed"
                      type="checkbox"
                      checked={inspectedNode.is_manually_completed}
                      disabled={toggleManualMutation.isPending}
                      aria-describedby={manualHintId}
                      onChange={(e) =>
                        toggleManualMutation.mutate({
                          topicId: inspectedNode.topic_id,
                          completed: e.target.checked,
                        })
                      }
                      className="mt-0.5 h-5 w-5 cursor-pointer rounded border-slate-400 accent-[#14532d]"
                    />
                    <label
                      htmlFor={manualCheckboxId}
                      className="cursor-pointer text-xs font-semibold text-slate-900"
                    >
                      Mark topic self-study as completed
                    </label>
                  </div>
                  <p id={manualHintId} className="mt-1.5 text-xs text-slate-600">
                    Updates your personal study progress bar without bypassing the &gt;= 70% exam
                    mastery prerequisite lock.
                  </p>
                </div>

                {inspectedNode.is_locked ? (
                  <div className="rounded-lg border border-amber-200 bg-amber-50 p-3 text-xs text-amber-950">
                    <p className="flex items-center gap-1.5 font-semibold">
                      <Lock aria-hidden="true" className="h-3.5 w-3.5" />
                      Prerequisite Mastery Required (&gt;= 70%):
                    </p>
                    <ul className="mt-1 list-disc pl-4">
                      {inspectedNode.unmet_prerequisite_ids.map((pid) => (
                        <li key={pid}>{nameById.get(pid) ?? pid}</li>
                      ))}
                    </ul>
                  </div>
                ) : null}
              </div>

              <div className="space-y-2 pt-2">
                <Link
                  to={`/recommendations?topicId=${inspectedNode.topic_id}`}
                  className="flex min-h-10 w-full items-center justify-center gap-2 rounded-lg bg-[#14532d] px-4 py-2 text-xs font-semibold text-white hover:bg-[#0f3f22]"
                >
                  <BookOpen aria-hidden="true" className="h-4 w-4" />
                  {inspectedNode.is_locked
                    ? 'View Prerequisite Study Resources'
                    : 'Study Topic Resources'}
                </Link>
                {!inspectedNode.is_locked ? (
                  <Link
                    to={`/assessment?type=TOPIC_QUIZ&topicId=${inspectedNode.topic_id}`}
                    className="flex min-h-10 w-full items-center justify-center gap-2 rounded-lg border border-slate-300 bg-white px-4 py-2 text-xs font-semibold text-slate-800 hover:bg-slate-50"
                  >
                    <GraduationCap aria-hidden="true" className="h-4 w-4" />
                    Take Topic Mastery Quiz
                  </Link>
                ) : null}
                <Link
                  to={`/assessment?track=${inspectedDiagnosticTrackKey}`}
                  className="flex min-h-9 w-full items-center justify-center gap-2 rounded-lg border border-[#bdd6c6] bg-[#f4faf6] px-4 py-1.5 text-xs font-semibold text-[#14532d] hover:bg-[#e6f2eb]"
                >
                  <Compass aria-hidden="true" className="h-3.5 w-3.5" />
                  {inspectedTrackMeta.shortLabel} Placement Test ({inspectedTrackMeta.diagnosticCount}Q)
                </Link>
              </div>
            </>
          ) : (
            <p className="text-sm text-slate-600">Select a topic node to view details.</p>
          )}
        </Card>
      </div>
    </AppLayout>
  );
}
