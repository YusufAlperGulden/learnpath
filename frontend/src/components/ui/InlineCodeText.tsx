import { Fragment, type ReactNode } from 'react';

export interface InlineCodeTextProps {
  text: string;
}

function renderInlineEmphasis(segment: string): ReactNode {
  if (!segment.includes('*')) {
    return segment;
  }

  // First split double-asterisk **bold** spans, then single-asterisk *italic* spans
  const boldParts = segment.split(/(\*\*[^*\n]+?\*\*)/g);
  return boldParts.map((bChunk, bIdx) => {
    if (bChunk.length >= 5 && bChunk.startsWith('**') && bChunk.endsWith('**')) {
      return (
        <strong key={bIdx} className="font-bold">
          {bChunk.slice(2, -2)}
        </strong>
      );
    }
    if (!bChunk.includes('*')) {
      return <Fragment key={bIdx}>{bChunk}</Fragment>;
    }
    const italicParts = bChunk.split(/(\*[^*\n]+?\*)/g);
    return (
      <Fragment key={bIdx}>
        {italicParts.map((iChunk, iIdx) => {
          if (
            iChunk.length >= 3 &&
            iChunk.startsWith('*') &&
            iChunk.endsWith('*') &&
            !/^\*\s|\s\*$/.test(iChunk)
          ) {
            return (
              <em key={iIdx} className="italic">
                {iChunk.slice(1, -1)}
              </em>
            );
          }
          return <Fragment key={iIdx}>{iChunk}</Fragment>;
        })}
      </Fragment>
    );
  });
}

/**
 * Safely renders inline backtick-delimited tokens (`like_this`) as styled <code> elements
 * and Markdown **bold** / *italic* spans without dangerouslySetInnerHTML (NFR-02).
 */
export function InlineCodeText({ text }: InlineCodeTextProps) {
  if (!text || (!text.includes('`') && !text.includes('*'))) {
    return <>{text}</>;
  }

  const segments = text.split(/(`[^`]+`)/g);
  return (
    <>
      {segments.map((part, idx) => {
        if (part.length >= 2 && part.startsWith('`') && part.endsWith('`')) {
          return (
            <code
              key={idx}
              className="rounded bg-[#edf5f0] px-1.5 py-0.5 font-mono text-[0.9em] font-semibold text-[#14532d]"
            >
              {part.slice(1, -1)}
            </code>
          );
        }
        return <Fragment key={idx}>{renderInlineEmphasis(part)}</Fragment>;
      })}
    </>
  );
}
