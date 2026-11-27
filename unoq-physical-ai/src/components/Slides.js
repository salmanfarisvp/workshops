import React, {useRef} from 'react';
import useBaseUrl from '@docusaurus/useBaseUrl';

// Embeds the workshop slide deck (static/slides/one-day/index.html) with a full-screen button.
export default function Slides() {
  const src = useBaseUrl('/slides/one-day/index.html');
  const frame = useRef(null);

  const fullScreen = () => {
    const el = frame.current;
    if (el && el.requestFullscreen) {
      el.requestFullscreen().catch(() => window.open(src, '_blank'));
    } else {
      window.open(src, '_blank');
    }
  };

  return (
    <div style={{margin: '1.5rem 0'}}>
      <iframe
        ref={frame}
        src={src}
        title="Workshop slides"
        style={{width: '100%', aspectRatio: '16 / 9', border: 0, borderRadius: '12px', display: 'block'}}
        allowFullScreen
      />
      <div style={{display: 'flex', gap: '0.75rem', alignItems: 'center', marginTop: '0.75rem', flexWrap: 'wrap'}}>
        <button type="button" className="button button--primary" onClick={fullScreen}>
          ⛶ Full screen
        </button>
        <a className="button button--secondary" href={src} target="_blank" rel="noopener">
          Open in new tab
        </a>
        <span style={{fontSize: '0.9rem', opacity: 0.75}}>Arrow keys to move · Esc to exit</span>
      </div>
    </div>
  );
}
