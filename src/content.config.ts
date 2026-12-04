import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const postSchema = z.object({
  title: z.string().optional(),
  date: z.coerce.date().optional(),
  summary: z.string().optional()
});

const posts = defineCollection({
  loader: glob({ base: './src/content/posts', pattern: ['散文/**/*.md', '摘录/**/*.md'] }),
  schema: postSchema
});

const games = defineCollection({
  loader: glob({ base: './src/content/games', pattern: '**/*.md' }),
  schema: ({ image }) =>
    z.object({
      title: z.string(),
      href: z.string().url(),
      summary: z.string(),
      cover: image(),
      date: z.coerce.date().optional()
    })
});

export const collections = { posts, games };
