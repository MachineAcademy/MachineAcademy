import Link from 'next/link';
import { pageMetadata } from '@/content/seo';
export const metadata = pageMetadata({ title: 'Disclaimer', description: 'Important information about MachineAcademy content.', path: '/disclaimer/' });
export default function Page() {
  return <main className="article-page"><div className="wrap article-wrap">
    <div className="article-breadcrumb"><Link href="/">Home</Link><span>/</span><span>Disclaimer</span></div>
    <header className="article-header"><h1>Disclaimer</h1><p>Important information about MachineAcademy content.</p></header>
    <div className="article-layout"><span/><div className="article-content"><p>MachineAcademy publishes educational technology guides. Content is provided for general information only and is not professional, legal, financial or security advice for your specific situation.</p><p>Technology changes quickly; verify critical steps against official documentation before acting. External links, including tools on MeridianParagon, are provided for convenience and we are not responsible for third-party content.</p></div></div>
  </div></main>;
}
