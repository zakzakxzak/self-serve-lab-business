# LAB-02 · Would sellers pay before uploading a batch?

**Hold development.** There is evidence of payment for in-store automation. Evidence for a separate US$9 download is missing. Validate one audience and one distribution channel before starting a prototype.

Checked December 22, 2026 · Lead owns demand.md and README.md · Payment and free-tool researchers supplied separate notes · One desk research session, $0 · Proposed field test capped at 6 hours over 14 days. Decision rule below.

## Buyer and trigger

Test English-speaking Shopify operators who handle supplier files themselves, receive 50+ images at a time and list products in several colors. These are screening hypotheses. Ask about their last upload, batch size and frequency. An upcoming catalog drop is a better trigger than a general interest in photo editing.

- [700 images in 2022](https://community.shopify.com/t/144330) and [300+ photos in 2023](https://community.shopify.com/t/206483) show real batch jobs. Only the second explicitly describes a pre-upload bottleneck.
- [500 SKUs in 2024](https://community.shopify.com/t/363417) involved retaining alt text during a theme change. Exclude live-store migrations. A ZIP cannot guarantee metadata survives.
- [2026 agency discussion](https://community.shopify.com/t/664741/2) describes variant mismatches slipping through. That is adjacent evidence. Some errors require checking the live store.
- Exclude occasional small batches, shoppers fixing theme CSS and teams requiring automatic updates inside Shopify. Test whether matching photos to SKUs merits extra work outside the store. A CSV and local folder are only useful if the seller already has reliable identifiers.

## Spending evidence

- [Weaves & Walls, January 25, 2026](https://apps.shopify.com/reviews/2052040) reported buying Pixc's $5 monthly option and then encountering access issues. Currency unspecified.
- [Raw kicks, February 11, 2026](https://apps.shopify.com/reviews/2077618) reported subscribing and paying for Pixc after using free resizes, then disputing how the allowance was counted.
- [JAce LeVon, June 16, 2020](https://apps.shopify.com/reviews/574241) reported purchasing a Pixc subscription specifically to select resizing options, then struggling with portrait resizing.
- [EmFreudery Designs, June 8, 2022](https://apps.shopify.com/reviews/901294) described using Pixc's pay-as-you-go plan for weekly uploads and objected to extra per-image costs.
- [AK TOOLS, August 19, 2025](https://apps.shopify.com/reviews/1845189) wanted to try Hextom renaming before paying. This is a trial objection, not a confirmed refusal.

These selected self-reports support testing transparent pricing and a fully functional sample export. They cannot establish retention, market size or willingness to buy a standalone browser tool.

[Pixc](https://apps.shopify.com/photo-resize-by-pixc) displayed CA$7.21 monthly for 100 regular images before overages. [Hextom](https://apps.shopify.com/bulk-image-edit) displayed CA$14.41 monthly for 1,000 edits. Shopify localized these estimates. The proposed US$9 one-time price is a hypothesis.

## What already works

**Windows sellers can already resize and rename in bulk at no cost.** [PowerToys Image Resizer](https://learn.microsoft.com/en-us/windows/powertoys/image-resizer) can include the original name, preset and dimensions in output filenames. [PowerRename](https://learn.microsoft.com/en-us/windows/powertoys/powerrename) adds previewable search and replace, including regular expressions. The [MIT license](https://github.com/microsoft/PowerToys/blob/main/LICENSE) allows commercial use. Requires Windows and installation. Neither guide gives a numeric batch cap.

| Alternative | Verified scope and limits |
|---|---|
| [Bulk Resize Photos](https://bulkresizephotos.com/en) | Advertises free, unlimited usage without uploads or signup. No batch renaming or per-batch maximum verified on the landing page. |
| [Shopify Image Resizer](https://www.shopify.com/tools/image-resizer) | Free. Ten images at once on desktop, one on mobile. Bulk renaming unverified. |
| [Hextom](https://apps.shopify.com/bulk-image-edit) | Free tier includes 50 image edits per month and square resizing. Unlimited renaming and general resizing are listed on the paid Basic tier. |
| [XnConvert](https://www.xnview.com/en/xnconvert/) | Batch resizing with reusable presets. Free for private or educational use including nonprofits. Company use requires a license, €15 for one seat. |

[Pixnelo](https://community.shopify.com/t/720828) also advertises 100 images in a browser for free. [ListingPilot](https://community.shopify.com/t/658611) describes duplicate SKU detection in supplier spreadsheets. Both are vendor posts. Count neither as demand. The narrower question is whether a preview of wrong colors, duplicate names and missing SKU matches saves enough manual checking. Ambiguous supplier names may require support. Avoid promising automatic matches.

## Distribution without followers

[YouTube explains](https://support.google.com/youtube/answer/9962575?hl=en) that relevance, engagement and quality influence search. Public English YouTube autocomplete returned “how to make all product images same size shopify” for [this stem](https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=how%20to%20make%20all%20product%20images). [Shopify bulk rename images](https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=shopify%20bulk%20rename%20images) produced only a generic renaming suggestion. Suggestions vary and provide no volume or ranking guarantee. Some Shopify Community searches were rate-limited. This is a convenience sample.

1. **Days 1–3.** Use a free form with a clearly labeled concept and a static example. Show two files called front.jpg under red and blue folders, then the proposed red and blue SKU filenames. Ask whether the last batch had a mismatch, what fixed it, how often it happens and whether they need an in-store app. Offer “Free checklist only” or “Notify me at US$9 one time.” Collect email only with opt-in. No checkout.
2. **Days 4–7, after approval.** Publish two short, searchable YouTube tutorials using existing tools and original examples. A — “How to make Shopify product photos the same size without cropping.” B — “How to match supplier photos to Shopify SKUs before upload.” Solve the problem on screen. Link the form via channel profile with a source code per tutorial or ask which tutorial brought them. No paid traffic, direct pitches or unsolicited links.
3. **Days 8–14.** Review search terms, impressions, views, unique visits where available, completed forms, qualified sellers and price-specific opt-ins per source. If YouTube gets no relevant impressions, try a separate text walkthrough with a downloadable filename checklist in a community that explicitly permits it. Disclose authorship. A new SEO page may take longer than this test.

## Decision and handoff

- Under 100 relevant visits or fewer than 15 distinct qualifying responses means insufficient evidence. Diagnose impressions → views → visits → qualified responses. If reach stays low after one channel change, pause rather than build.
- At that minimum, require five sellers reporting a recent matching problem and three of those opting in at US$9 before considering a prototype. If most need a live integration, drop the standalone concept. If interest centers on free resizing, shelve it.
- These thresholds are judgment calls. Only actual purchases validate payment. At three purchases per 100 visitors, US$9 yields US$27 gross per 100. US$500 gross per month would take 56 sales and roughly 1,867 relevant visits at that hypothetical rate before fees, refunds and support. No recurring revenue assumed.
- Next owner — research lead. Obtain publication approval before running the field test. No posting, customer contact, spending or product development in this round.
