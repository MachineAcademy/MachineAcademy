import Link from 'next/link';
import { pageMetadata } from '@/content/seo';
export const metadata = pageMetadata({ title: 'Contact', description: 'How to reach the MachineAcademy team.', path: '/contact/' });
export default function Page() {
  return <main className="article-page"><div className="wrap article-wrap">
    <div className="article-breadcrumb"><Link href="/">Home</Link><span>/</span><span>Contact</span></div>
    <header className="article-header"><h1>Contact</h1><p>How to reach the MachineAcademy team.</p></header>
    <div className="article-layout"><span/><div className="article-content"><p>We read feedback on our articles. The fastest way to reach us about a guide is to leave a comment under the article itself, so the discussion helps other readers too.</p><p>For free online tools mentioned in our guides, visit <a className="article-link" href="https://meridianparagon.com">MeridianParagon</a>.</p></div></div>
  </div></main>;
}
