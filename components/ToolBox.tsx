export function ToolBox({ tools }: { tools: string[] }) {
  const label = (s: string) => s.split('-').map(w => w[0].toUpperCase() + w.slice(1)).join(' ');
  return (
    <aside className="callout callout-green">
      <strong>Try these free tools on MeridianParagon</strong>
      <ul>
        {tools.map((t) => (
          <li key={t}><a className="article-link" href={`https://meridianparagon.com/${t}`} target="_blank" rel="noopener noreferrer">{label(t)}</a></li>
        ))}
      </ul>
      <p>More free online tools at <a className="article-link" href="https://meridianparagon.com" target="_blank" rel="noopener noreferrer">meridianparagon.com</a>.</p>
    </aside>
  );
}
