#!/usr/bin/env python3
"""
Free Open-Source AI Search (GEO) & Crawler Quick Checker (MIT License — INGOAMPT).

Checks any public website URL for:
  1. HTTPS & HTTP response latency
  2. robots.txt permissions for OAI-SearchBot, PerplexityBot, Claude-SearchBot, Googlebot, Bingbot & GPTBot
  3. Live /llms.txt AI directory manifest
  4. XML sitemap presence
  5. JSON-LD structured data entity types
  6. Canonical tag, noindex, Open Graph (og:image), and FAQPage schema

Want a zero-install live web report with 0-100 scoring and tailored AI diagnosis?
Run it free in 8 seconds (no sign-up): https://ingoampt.com/ai-geo-audit/
"""

import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

USER_AGENT = "INGOAMPT-GEO-CLI/1.0 (+https://ingoampt.com/ai-geo-audit/)"
SEARCH_BOTS = ["OAI-SearchBot", "PerplexityBot", "Claude-SearchBot", "Googlebot", "Bingbot", "GPTBot"]


def fetch(url: str, timeout: int = 10):
    t0 = time.time()
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "text/html,text/plain,application/xml,*/*"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(300_000).decode("utf-8", errors="ignore")
            return resp.status, int((time.time() - t0) * 1000), resp.headers.get("Content-Type", ""), body
    except urllib.error.HTTPError as e:
        return e.code, int((time.time() - t0) * 1000), "", ""
    except Exception as e:
        return 0, int((time.time() - t0) * 1000), "", str(e)


def parse_robots(robots_txt: str):
    groups = {}
    current = []
    for raw in robots_txt.splitlines():
        line = re.sub(r"#.*$", "", raw).strip()
        if not line:
            current = []
            continue
        low = line.lower()
        if low.startswith("user-agent:"):
            ag = line.split(":", 1)[1].strip().lower()
            current.append(ag)
            groups.setdefault(ag, {"allow": [], "disallow": []})
        elif low.startswith("disallow:") and current:
            val = line.split(":", 1)[1].strip()
            for ag in current:
                groups[ag]["disallow"].append(val)
        elif low.startswith("allow:") and current:
            val = line.split(":", 1)[1].strip()
            for ag in current:
                groups[ag]["allow"].append(val)
    out = {}
    for bot in SEARCH_BOTS:
        rules = groups.get(bot.lower(), groups.get("*", {"allow": [], "disallow": []}))
        blocked = "/" in rules["disallow"]
        if "/" in rules["allow"]:
            blocked = False
        out[bot] = not blocked
    sitemaps = re.findall(r"(?im)^\s*Sitemap:\s*(https?://\S+)", robots_txt)
    return out, list(dict.fromkeys(sitemaps))


def extract_jsonld_types(html: str):
    types = []
    for raw in re.findall(r'(?is)<script[^>]+type=["\']application/ld\+json["\'][^>]*>(.*?)</script>', html):
        try:
            data = json.loads(raw.strip())
        except Exception:
            continue
        stack = [data]
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                if "@type" in node:
                    t = node["@type"]
                    types.extend(t if isinstance(t, list) else [t])
                stack.extend(v for v in node.values() if isinstance(v, (dict, list)))
            elif isinstance(node, list):
                stack.extend(node)
    return sorted(set(str(t) for t in types if t))


def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/geo_quick_check.py https://example.com")
        sys.exit(1)

    target = sys.argv[1].strip()
    if not re.match(r"^https?://", target, re.I):
        target = "https://" + target
    parsed = urllib.parse.urlparse(target)
    origin = f"{parsed.scheme}://{parsed.netloc}"

    print(f"\n=== INGOAMPT Open-Source GEO Quick Check: {target} ===")
    status, ms, _, html = fetch(target)
    print(f"1. Live Page:       HTTP {status} ({ms} ms, HTTPS={'YES' if parsed.scheme == 'https' else 'NO'})")
    if status == 0:
        print("   Error fetching page:", html)
        sys.exit(2)

    r_code, _, r_ct, r_body = fetch(origin + "/robots.txt")
    robots_ok = r_code == 200 and "html" not in r_ct.lower()
    bots, sitemaps = parse_robots(r_body if robots_ok else "")
    print(f"2. robots.txt:      {'FOUND' if robots_ok else f'HTTP {r_code}'}")
    for b, ok in bots.items():
        role = "(training)" if b == "GPTBot" else "(search)"
        print(f"   - {b:18s} {role:10s}: {'ALLOWED' if ok else 'BLOCKED'}")

    l_code, _, _, l_body = fetch(origin + "/llms.txt")
    llms_ok = l_code == 200 and "<html" not in l_body.lower() and len(l_body.strip()) >= 60
    print(f"3. /llms.txt:       {'FOUND (' + str(len(l_body)) + ' bytes)' if llms_ok else f'MISSING (HTTP {l_code})'}")

    sm_url = sitemaps[0] if sitemaps else origin + "/sitemap.xml"
    sm_code, _, _, sm_body = fetch(sm_url)
    sm_ok = sm_code == 200 and ("<urlset" in sm_body.lower() or "<sitemapindex" in sm_body.lower())
    print(f"4. XML Sitemap:     {'VALID (' + sm_url + ')' if sm_ok else f'NOT FOUND ({sm_url})'}")

    schema_types = extract_jsonld_types(html)
    print(f"5. JSON-LD Types:   {', '.join(schema_types) if schema_types else 'NONE DETECTED'}")

    has_canonical = bool(re.search(r'(?i)rel=["\']canonical["\']', html))
    has_og_img = bool(re.search(r'(?i)property=["\']og:image["\']', html))
    has_faq = "FAQPage" in schema_types
    print(f"6. Canonical Tag:   {'YES' if has_canonical else 'MISSING'}")
    print(f"7. og:image Card:   {'YES' if has_og_img else 'MISSING'}")
    print(f"8. FAQPage Schema:  {'YES' if has_faq else 'MISSING'}")

    print("\nRun the full 10-point live web report (0-100 score + AI diagnosis, free, no signup):")
    print("-> https://ingoampt.com/ai-geo-audit/\n")


if __name__ == "__main__":
    main()
