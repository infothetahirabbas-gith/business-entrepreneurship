# Business & Entrepreneurship: Governing Spec (condensed)

Full PRD v1.0 and Master AI Development Prompt received from Tahir on 26 Dec 2026. This file is the condensed governing spec kept in the repo. PRD is WHAT, Master Prompt is HOW.

- Premium global business publication, English first, Spanish future-ready architecture only (no fake translated site). Audience focus USA, UK, Canada, Australia.
- Hero: "Build Smarter. Think Bigger. Grow Better." CTAs: Explore Business Guides, Latest Articles.
- Palette: bg #101722, secondary #182333, card #202D3D, gold #C6A15B, steel #7892AA, text #F5F7FA, secondary text #AAB4C0, border #344253, light bg #F5F7FA, light card #FFFFFF. Playfair Display headings, Inter body. Dark and light themes.
- 20 category hubs at /business/<slug>/, stable articles at /articles/<slug>/, generated static pages, clean crawlable URLs.
- Homepage 14 sections including glossary preview before newsletter. Mega menu with all 20 categories. Mobile slide-out menu.
- Article template: breadcrumbs, TOC, progress, share, copy link, bookmarks, related, prev/next, honest Editorial Team byline, feedback, back to top.
- Initial library: 30 articles. No fabricated statistics, quotes, company results, credentials, addresses or social URLs. Case studies are labelled model analysis. Finance, legal and tax content jurisdiction-qualified.
- SEO: sitemap, robots, canonicals on the real live URL, unique metadata, breadcrumbs, schema Organization/WebSite/BreadcrumbList/Article, 404 page.
- Legal and editorial pages, AdSense-ready labelled placeholders only, no approval promise.
- Interactive: advanced search, glossary, planning resources and templates, Startup Journey, Business Model and Case Study explorers, bookmarks, six calculators with tests.
- Server CMS, PostgreSQL, auth, roles, scheduling, uploads, newsletter sending, analytics: NOT IMPLEMENTED pending real credentials and IDs. Local Editorial Studio only, clearly labelled. Future schema in prisma/schema.prisma.
- Accessibility WCAG 2.2 AA target, reduced motion, lazy images, verified Unsplash images with alt and credit.
- Em dash count must be 0 everywhere. No emojis as UI icons.
