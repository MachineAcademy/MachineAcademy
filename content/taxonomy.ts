import type { Category } from './posts';

export const topics: { name: Category; slug: string; description: string }[] = [
  { name: 'Artificial Intelligence', slug: 'artificial-intelligence', description: 'Machine learning, large language models and the science behind intelligent systems.' },
  { name: 'Computer Science', slug: 'computer-science', description: 'Algorithms, data structures, operating systems, compilers and databases — the core of computing.' },
  { name: 'Internet & Security', slug: 'internet-and-security', description: 'How networks work and how to stay safe on them.' },
  { name: 'Software & Apps', slug: 'software-and-apps', description: 'Developer tools, cloud platforms and practical software guides.' },
  { name: 'Tech How-To', slug: 'tech-how-to', description: 'Step-by-step technology guides that actually work.' },
];

export const authors = [
  { name: 'MachineAcademy Team', slug: 'machineacademy-team', initials: 'MA' },
];

export const topicPath = (name: string) => `/topics/${topics.find((topic) => topic.name === name)!.slug}/`;
export const authorPath = (name: string) => `/authors/${authors.find((author) => author.name === name)!.slug}/`;
