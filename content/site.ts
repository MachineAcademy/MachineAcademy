// Set NEXT_PUBLIC_SITE_URL to the real address before building, e.g. https://MachineAcademy.github.io/MachineAcademy
export const SITE_URL = (process.env.NEXT_PUBLIC_SITE_URL || 'https://MachineAcademy.github.io/MachineAcademy').replace(/\/+$/, '');
export const SITE_NAME = 'MachineAcademy';
export const SITE_TITLE = 'MachineAcademy — Computer Science & Technology, Explained';
export const SITE_DESCRIPTION = 'Deep, research-quality guides to computer science, artificial intelligence, software, the internet and security for readers worldwide.';

export const absoluteUrl = (path = '/') => `${SITE_URL}${path}`;
export const DEFAULT_IMAGE = absoluteUrl('/og-default.png');
export const BASE_PATH = new URL(SITE_URL).pathname.replace(/\/+$/, '');

// All images are local files in public/images/ (generated for this site).
export const imageUrl = (image: string) => absoluteUrl(image);
export const photo = (image: string, _width?: number, _quality?: number) => { void _width; void _quality; return `${BASE_PATH}${image}`; };
export const photoSet = (_image: string, _widths?: number[]) => { void _image; void _widths; return undefined; };
