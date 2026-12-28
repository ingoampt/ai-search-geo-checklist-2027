# AI Search (GEO) & Crawler Checklist — 2027 Open-Source Guide

> **Test any public website live in 8 seconds (free, zero sign-up):** **[https://ingoampt.com/ai-geo-audit/](https://ingoampt.com/ai-geo-audit/)**

A practical, engineering-first open-source checklist, Python CLI checker, and copy-paste template pack for making websites cleanly crawlable, verifiable, and quotable across **ChatGPT Search, Perplexity, Claude Search, Google AI Overviews, and Bing / Copilot** — without sacrificing security or your AI training preferences.

---

## Why This Repo Exists

Most websites lose AI search citations for simple, fixable technical reasons:
- Blocking search crawlers (`OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`, `Bingbot`) unintentionally while trying to block training crawlers (`GPTBot`).
- Missing a clean `/llms.txt` directory summarizing products, apps, pricing, and documentation.
- Missing or broken `application/ld+json` entity graphs (`Organization`, `WebSite`, `SoftwareApplication`, `FAQPage`).
- Missing `og:image` social/citation preview tags or canonical/sitemap declarations.

> **Honest note:** Passing a 100/100 technical checklist removes crawl and extraction barriers—it is **not** a magic button for #1 rankings. Real organic citations come from pairing clean technical GEO foundations with honest, high-intent documentation, real product pages, and independent external references.

---

## Quick Start: Run the Free Checker

### Option A — Instant Browser Scanner (No Install, 0–100 Score)
Run a live 10-point technical inspection + AI diagnosis right in your browser:
👉 **[https://ingoampt.com/ai-geo-audit/](https://ingoampt.com/ai-geo-audit/)**

### Option B — Local Python CLI (Zero External Dependencies, MIT)
```bash
git clone https://github.com/ingoampt/ai-search-geo-checklist-2027.git
cd ai-search-geo-checklist-2027
python3 scripts/geo_quick_check.py https://ingoampt.com
```

---

## The 10-Point Technical AI Search (GEO) Checklist

| # | Signal | What to Verify | Template Included |
|---|---|---|---|
| 1 | **HTTPS & Latency** | `HTTP 200`, clean TLS, TTFB ideally `< 1.5s`, zero redirect loops | — |
| 2 | **Search vs. Training `robots.txt`** | Allow `Googlebot`, `Bingbot`, `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`; control `GPTBot` separately | [`templates/robots-ai-search.txt`](templates/robots-ai-search.txt) |
| 3 | **`/llms.txt` Directory** | Plain-text Markdown (`200 OK`, `text/plain`) listing flagship products, docs, and key pages | [`templates/llms.txt.example`](templates/llms.txt.example) |
| 4 | **XML Sitemap** | Valid `<urlset>` or `<sitemapindex>` declared in `robots.txt` and submitted to Google Search Console & Bing Webmaster Tools | — |
| 5 | **JSON-LD Entity Graph** | Syntax-valid `Organization` + `WebSite` + `Product`/`SoftwareApplication` + `FAQPage` matching visible copy | [`templates/schema-entity-graph.jsonld`](templates/schema-entity-graph.jsonld) |
| 6 | **Canonical & Indexability** | Explicit `rel="canonical"`, zero accidental `noindex` directives | — |
| 7 | **Direct-Answer Structure** | Clear `<h1>`, descriptive `<h2>` headings, factual summaries, comparison tables | — |
| 8 | **Open Graph Citation Cards** | `og:title`, `og:description`, and `og:image` (1200×630) so AI citation cards & shares render cleanly | — |
| 9 | **Visible FAQ Parity** | Visible Q&As on key landing pages matching `FAQPage` JSON-LD verbatim (zero hidden spam FAQs) | [`templates/schema-entity-graph.jsonld`](templates/schema-entity-graph.jsonld) |
| 10 | **Fast Indexing (`IndexNow`)** | Submit new/updated URLs automatically to Bing & IndexNow so Copilot & ChatGPT Search discover fresh pages in hours | — |

---

## Real Case Study (`ingoampt.com`: `94/100 → 100/100`)

When we ran this checklist on **[https://ingoampt.com](https://ingoampt.com)**, two concrete gaps surfaced:
1. Missing homepage `<meta property="og:image">` (`-1 pt`) — fixed by declaring the official brand artwork.
2. Missing structured homepage Q&A + matching `FAQPage` JSON-LD (`-5 pts`) — fixed by adding a compact collapsible 4-question FAQ matching `FAQPage` schema verbatim.

Re-scanning immediately confirmed **`100/100`** (`10/10` technical pillars passing).

---

## Live Dec 28, 2026 Benchmark: 24 Major Tech & SaaS Websites Audited

We scanned 24 live `HTTP 200` tech, SaaS, and developer homepages on December 28, 2026. Key findings:
- **`66.7%` (`16/24`)** already serve a live `/llms.txt` directory (`stripe.com`, `shopify.com`, `linear.app`, `notion.so`, `vercel.com`, `supabase.com`, `cloudflare.com`, `webflow.com`, `wordpress.org`, `woocommerce.com`, `hubspot.com`, `mailchimp.com`, `zapier.com`, `loom.com`, `calendly.com`, `setapp.com`) — while **`33.3%` (`8/24`)** still do not (`apple.com`, `figma.com`, `canva.com`, `framer.com`, `airtable.com`, `cursor.com`, `obsidian.md`, `anthropic.com`).
- **`33.3%` (`8/24`)** ship **zero `application/ld+json` structured data** on their homepage (`stripe.com`, `shopify.com`, `linear.app`, `figma.com`, `setapp.com`, `framer.com`, `airtable.com`, `obsidian.md`).
- **`95.8%` (`23/24`)** are missing `FAQPage` JSON-LD on their homepage (only `zapier.com` shipped it).
- **`100%` (`24/24`)** keep `OAI-SearchBot` and `PerplexityBot` allowed in `robots.txt`, while `3/24` (`figma.com`, `canva.com`, `loom.com`) block `GPTBot` training separately.

**Compare your own website head-to-head against any competitor live (free, 8 seconds, zero signup):**
👉 **[https://ingoampt.com/ai-geo-audit/?scan=setapp.com&vs=apple.com](https://ingoampt.com/ai-geo-audit/?scan=setapp.com&vs=apple.com)**

---

## Included Templates
- [`scripts/geo_quick_check.py`](scripts/geo_quick_check.py) — Zero-dependency Python 3 CLI GEO checker
- [`templates/robots-ai-search.txt`](templates/robots-ai-search.txt) — Clean search-bot-friendly `robots.txt`
- [`templates/llms.txt.example`](templates/llms.txt.example) — Starter `/llms.txt` directory
- [`templates/schema-entity-graph.jsonld`](templates/schema-entity-graph.jsonld) — Validated `Organization` + `WebSite` + `FAQPage` schema

---

## Maintained by INGOAMPT
Built by **[INGOAMPT](https://ingoampt.com)** — *At INGOAMPT, we create AI models, fine-tune AI models & convert them into iOS apps, SaaS, Web & Digital Services.*

- **Live Free Web Auditor:** [https://ingoampt.com/ai-geo-audit/](https://ingoampt.com/ai-geo-audit/)
- **iOS Applications:** [https://ingoampt.com/application/](https://ingoampt.com/application/)
- **B2B AI & GEO Services:** [https://ingoampt.com/b2b-services-by-ingoampt/](https://ingoampt.com/b2b-services-by-ingoampt/)

MIT Licensed — contributions, PRs, and issue reports welcome!
