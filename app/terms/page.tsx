import Link from 'next/link';
import { pageMetadata } from '@/content/seo';
export const metadata = pageMetadata({ title: 'Terms of Use', description: 'Terms for using MachineAcademy.', path: '/terms/' });
export default function Page() {
  return <main className="article-page"><div className="wrap article-wrap">
    <div className="article-breadcrumb"><Link href="/">Home</Link><span>/</span><span>Terms of Use</span></div>
    <header className="article-header"><h1>Terms of Use</h1><p>Terms for using MachineAcademy.</p></header>
    <div className="article-layout"><span/><div className="article-content"><p>By reading MachineAcademy you agree to use the content for personal, educational purposes. You may share links to our articles. Republishing full articles without permission is not allowed.</p><p>The site is provided as-is, without warranties. We may update content and these terms at any time.</p></div></div>
  </div></main>;
}
