import Link from 'next/link';
import { BASE_PATH } from '@/content/site';

export function Footer() {
  return <footer className="footer"><div className="wrap"><div className="footer-grid">
    <div><Link className="brand" href="/"><span className="brand-mark">M</span> MachineAcademy.</Link><p>Deep, research-quality guides to computer science, AI, software and security — for readers everywhere.</p><div className="socials"><a href="https://meridianparagon.com" target="_blank" rel="noopener noreferrer">MeridianParagon Free Tools ↗</a></div></div>
    <div><h4>Explore</h4><Link href="/#stories">Latest articles</Link><Link href="/#topics">Topics</Link><Link href="/about/">About</Link><Link href="/contact/">Contact</Link></div>
    <div><h4>Topics</h4><Link href="/topics/artificial-intelligence/">Artificial Intelligence</Link><Link href="/topics/computer-science/">Computer Science</Link><Link href="/topics/internet-and-security/">Internet &amp; Security</Link><Link href="/topics/software-and-apps/">Software &amp; Apps</Link><Link href="/topics/tech-how-to/">Tech How-To</Link></div>
    <div><h4>The details</h4><Link href="/privacy-policy/">Privacy policy</Link><Link href="/disclaimer/">Disclaimer</Link><Link href="/terms/">Terms of use</Link><a href={`${BASE_PATH}/rss.xml`}>RSS feed</a></div>
  </div><div className="footer-bottom"><span>© {new Date().getFullYear()} MachineAcademy.</span><span>Computer science, explained properly.</span></div></div></footer>;
}
