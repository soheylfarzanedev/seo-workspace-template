# Audit: Technical SEO — 2026-12-01
## Findings
- 9 URLs "Crawled - currently not indexed" (mostly thin tag pages).
- Arabic pages missing reciprocal hreflang on 4 URLs.
- Product images average 900 KB; shop page LCP about 3.8 s (fake measurement).
- Duplicate meta descriptions on 6 blog posts.
## Impact (high/med/low)
- Hreflang gaps: high · Not indexed tag pages: medium · Image weight/LCP: medium · Duplicate descriptions: low
## Fix plan
1. Add hreflang pairs for the 4 Arabic URLs.
2. Set noindex on thin tag archives in Rank Math.
3. Compress and convert product images to WebP.
4. Rewrite the 6 duplicate meta descriptions.
## Verification
Re-inspect URLs in Search Console after 2 weeks; re-run page speed test; confirm indexed count rises from 44.
