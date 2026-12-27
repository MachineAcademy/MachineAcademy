import type { Metadata, Viewport } from 'next';
import './globals.css';
import { Header } from '@/components/Header';
import { Footer } from '@/components/Footer';
import { SITE_DESCRIPTION, SITE_NAME, SITE_TITLE, SITE_URL } from '@/content/site';

export const metadata: Metadata = {
  metadataBase: new URL(`${SITE_URL}/`),
  title: { default: SITE_TITLE, template: `%s — ${SITE_NAME}` },
  description: SITE_DESCRIPTION,
  applicationName: SITE_NAME,
  keywords: ['computer science','artificial intelligence','technology guides','programming','cybersecurity'],
  authors: [{ name: SITE_NAME }], creator: SITE_NAME, publisher: SITE_NAME,
  alternates: { canonical: `${SITE_URL}/`, types: { 'application/rss+xml': `${SITE_URL}/rss.xml`, 'application/feed+json': `${SITE_URL}/feed.json` } },
  robots: { index: true, follow: true, googleBot: { index: true, follow: true, 'max-image-preview': 'large', 'max-snippet': -1 } },
  openGraph: { type: 'website', siteName: SITE_NAME, locale: 'en_US', url: `${SITE_URL}/`, title: SITE_TITLE, description: SITE_DESCRIPTION, images: [{ url: `${SITE_URL}/og-default.png`, width: 1200, height: 630, alt: SITE_TITLE }] },
  twitter: { card: 'summary_large_image', title: SITE_TITLE, description: SITE_DESCRIPTION, images: [`${SITE_URL}/og-default.png`] },
  verification: {
    google: 'BfVqfkMxy_QrNHyFghXNlARiEUxG-C8GMxwNRkVRSiw',
    other: process.env.NEXT_PUBLIC_BING_SITE_VERIFICATION ? { 'msvalidate.01': process.env.NEXT_PUBLIC_BING_SITE_VERIFICATION } : {},
  },
};

export const viewport: Viewport = { themeColor: '#c8f169' };

export default function RootLayout({ children }: Readonly<{ children: React.ReactNode }>) {
  return <html lang="en"><head>
    <link rel="dns-prefetch" href="https://www.googletagmanager.com"/><link rel="preconnect" href="https://fonts.googleapis.com"/>
    <link rel="preconnect" href="https://fonts.gstatic.com" crossOrigin="anonymous"/>
    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&amp;family=DM+Sans:wght@400;500;600;700;800&amp;family=Manrope:wght@400;500;600;700;800&amp;display=swap"/>
    <script async src="https://www.googletagmanager.com/gtag/js?id=G-1DFTK7K4KG"></script>
    <script dangerouslySetInnerHTML={{ __html: "window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','G-1DFTK7K4KG');" }} />
  </head><body><Header/>{children}<Footer/></body></html>;
}
