# LAB-05 · Would Firefox users pay to verify a tab backup?

**Hold development.** The reports support a risk of losing work. None of the payment comments reviewed asks for a check that every open URL appears in a saved copy. Test that specific benefit before building.

Checked 22 December 2026 · Research owner Codex · 30-minute desk research budget · $0 spent · Files [README](../README.md) and round4/tab-verification.md

## What would the buyer get for $9?

A Firefox user clearing a large research window could catch missing URLs **before** closing it. An automated check would save the effort of comparing lists. A successful comparison would say nothing about whether pages will load later, or whether logins, form entries or tab groups will survive.

| Alternative | What it already does |
|---|---|
| [Copy All Tab Urls](https://addons.mozilla.org/en-US/firefox/addon/copy-all-tab-urls-we/) | Copy URLs from the current window or all windows. A local text file gives users a readable copy for free. |
| [Tab Session Manager](https://addons.mozilla.org/en-US/firefox/addon/tab-session-manager/) | Free automatic saves at intervals and on window close, plus session export. |
| [Tabmanager.io](https://tabmanager.io/pricing) | Free session management. Advanced bundles backup and sync at $2.99/month billed annually. |
| [tabExtend](https://www.tabextend.com/pricing) | Pro includes daily backups and multiple workspaces at a displayed $8/month. |

Both sites display dollar signs. These are advertised bundle prices. Neither establishes a sale or isolates the value of verification.

## Which failures would a comparison catch?

- [Kris](https://addons.mozilla.org/en-US/firefox/addon/onetab/reviews/2780041/) saw tabs remain open after consolidation. Compare the original list with the saved list to see whether any were actually missed. Remaining open alone does not establish loss.
- [Echdarion](https://addons.mozilla.org/en-US/firefox/addon/onetab/reviews/2791681/) lost sessions after an update. A separate file might help recovery. A check at save time cannot prevent later deletion.
- [Goofy3696](https://addons.mozilla.org/en-US/firefox/addon/onetab/reviews/2779370/) could not reopen a link in a new window. Matching URLs would miss that failure entirely.

Only the first report plausibly fits the proposed check. These are individual reports about OneTab, with no estimate of failure frequency.

## Payment evidence

A [search for “pay” in Tab Session Manager issues](https://github.com/sienori/Tab-Session-Manager/issues?q=pay) returned four threads. Two users expressed willingness to pay for [preserving Chrome groups](https://github.com/sienori/Tab-Session-Manager/issues/652#issuecomment-740034289) and [better search](https://github.com/sienori/Tab-Session-Manager/issues/480#issuecomment-670026585). The others concerned [project help](https://github.com/sienori/Tab-Session-Manager/issues/1337) and a [hypothetical refund after repeated failures](https://github.com/sienori/Tab-Session-Manager/issues/457#issuecomment-799807739). No confirmed purchase surfaced. This small, single-keyword sample misses other phrasing and private transactions.

## Next owner · Distribution lead

Ask the project owner for publication approval. Then use a searchable Firefox help article about saving tabs as text. Show this free method first.

> Keep the window open. In Copy All Tab Urls choose Current Window and Only Web. Copy the list into a local text file and save it. Reopen it and compare each web address with the open tabs, including repeated addresses. Keep the file private. Leave any unsaved work open.

Then show the proposed offer.

> Would you pay US$9 once to have Firefox flag web addresses missing from your saved list before you close a window? This is a concept. No download or payment is available. [Notify me at US$9]

Ask which problem occurred in the past 30 days — missing URLs at save time, later loss, failed reopening, or none. Collect no URLs or free-text history. Keep optional notification emails separate from anonymous responses.

At 100 distinct relevant visitors, continue to a payment feasibility check only with at least five distinct price opt-ins and at least three of those reporting missing URLs at save time. Otherwise stop. Below 100, discovery remains unresolved. Opt-ins measure interest only. Local comparison could avoid hosting saved sessions, but extension permissions, duplicate tabs and recovery support could erode a one-time margin. No publication, outreach, code or buyer test occurred.
