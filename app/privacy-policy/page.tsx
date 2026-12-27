import Link from 'next/link';
import { pageMetadata } from '@/content/seo';
export const metadata = pageMetadata({ title: 'Privacy Policy', description: 'How MachineAcademy handles your data.', path: '/privacy-policy/' });
export default function Page() {
  return <main className="article-page"><div className="wrap article-wrap">
    <div className="article-breadcrumb"><Link href="/">Home</Link><span>/</span><span>Privacy Policy</span></div>
    <header className="article-header"><h1>Privacy Policy</h1><p>How MachineAcademy handles your data.</p></header>
    <div className="article-layout"><span/><div className="article-content"><p>MachineAcademy is a static website. We do not ask you to create an account to read our articles.</p><h2 className="article-h2">Cookies and local storage</h2><p>Your theme preference and bookmarks are stored in your own browser. We do not use them to identify you.</p><h2 className="article-h2">Analytics and advertising</h2><p>We may use privacy-respecting analytics and advertising services such as Google Analytics and Google AdSense, which may set cookies to measure traffic and show relevant ads. You can control cookies in your browser settings and opt out of personalized advertising through Google Ads Settings.</p><h2 className="article-h2">Third-party links</h2><p>Our articles link to external sites, including MeridianParagon tools. Their privacy practices are their own.</p><h2 className="article-h2">Children</h2><p>This site is not directed at children under 13.</p></div></div>
  </div></main>;
}
