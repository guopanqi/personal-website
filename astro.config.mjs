import { defineConfig } from 'astro/config';
import remarkBreaks from 'remark-breaks';

const repo = process.env.GITHUB_REPOSITORY?.split('/')[1] ?? '';
const owner = process.env.GITHUB_REPOSITORY_OWNER ?? '';
const isUserSite = repo.endsWith('.github.io');
const base = process.env.GITHUB_ACTIONS && repo && !isUserSite ? `/${repo}` : '/';
const site =
  process.env.SITE_URL ||
  (owner ? `https://${owner}.github.io` : 'https://example.com');

export default defineConfig({
  site,
  base,
  devToolbar: { enabled: false },
  markdown: {
    remarkPlugins: [remarkBreaks]
  },
  image: {
    service: {
      entrypoint: 'astro/assets/services/noop'
    }
  }
});
