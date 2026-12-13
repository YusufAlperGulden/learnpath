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
  if (topicLower.includes('italian')) {
    return {
      label: 'Italiano · Dialogue & Grammar',
      prismLanguage: 'markdown',
      humanLang: 'it',
    };
  }
  if (topicLower.includes('matlab')) {
    return { label: 'MATLAB', prismLanguage: 'clike' };
  }
  if (topicLower.includes('computer networks')) {
    return { label: 'Network Trace / Config', prismLanguage: 'bash' };
  }
  if (topicLower.includes('relational databases') || topicLower.includes('sql')) {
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
      lang={spec.humanLang}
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
