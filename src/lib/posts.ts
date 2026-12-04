import { getCollection, type CollectionEntry } from 'astro:content';
import { stat } from 'node:fs/promises';
import { basename, extname } from 'node:path';

type PostSection = '散文' | '摘录';

export type SitePost = {
  path: string;
  title: string;
  date: Date;
  summary?: string;
  section: PostSection;
  entry: CollectionEntry<'posts'>;
};

async function sourceDate(filePath: string | undefined): Promise<Date> {
  if (!filePath) return new Date();
  const file = await stat(filePath);
  return file.birthtimeMs > 0 ? file.birthtime : file.mtime;
}

export async function getSitePosts(): Promise<SitePost[]> {
  const entries = await getCollection('posts');
  const posts = await Promise.all(entries.map(async (entry) => {
    const section: PostSection = entry.filePath?.startsWith('src/content/posts/散文/') ? '散文' : '摘录';
    const filename = entry.filePath ?? entry.id;

    return {
      path: entry.id.startsWith(`${section}/`) ? entry.id.slice(section.length + 1) : entry.id,
      title: entry.data.title ?? basename(filename, extname(filename)),
      date: entry.data.date ?? await sourceDate(entry.filePath),
      summary: entry.data.summary,
      section,
      entry
    };
  }));

  return posts.sort((a, b) => b.date.getTime() - a.date.getTime());
}

export async function getPostsBySection(section: PostSection): Promise<SitePost[]> {
  const posts = await getSitePosts();
  return posts.filter((post) => post.section === section);
}
