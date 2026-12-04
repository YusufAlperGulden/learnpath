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
