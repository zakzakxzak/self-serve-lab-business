# HANDOFF01 · Resume here

**Next task FIELD01** · Owner checks the workbook on a physical phone from this branch. Open [the operations checklist](OPERATIONS.md) and use the first two release checks. Record device family, app version, results and any blocker in a new GitHub commit. No sign-in, invoice, launch, outreach or public hosting has been authorized outside this repo. Do not share passwords, email recovery access or identity documents.

**Scope** · Canada, C$0 upfront, phone only. Product 01 is seller pricing. The next product is home bakery only after a decision on 01. [Plan](PLAN.md) contains the full ten-product queue and stop conditions. Branch `research/lab-06-services` builds on 5cdc2bf. Main is unchanged. Stay on the working branch or branch from its latest head. The current GitHub history supersedes local task boards.

## Verified checkpoints

| File | GitHub revision |
|---|---|
| [PLAN.md](PLAN.md) | [0f3a64a5](https://github.com/zakzakxzak/self-serve-lab-business/commit/0f3a64a5b5876ededb517d03facca1dc22089a52) |
| [ACCOUNTS.md](ACCOUNTS.md) | [e2d97f2b](https://github.com/zakzakxzak/self-serve-lab-business/commit/e2d97f2bcbca0bca9a867411d7ed5438a9eccdf4) |
| [seller.html](seller.html) | [dfccaf60](https://github.com/zakzakxzak/self-serve-lab-business/commit/dfccaf609260ad139ecf3dd634f0c866bda85416) |
| [test_seller.py](test_seller.py) | [510a6f42](https://github.com/zakzakxzak/self-serve-lab-business/commit/510a6f42a2b372234b6ed256c031474f0c2c10c2) |
| [pricing.xlsx](pricing.xlsx) | [5d93d7b4](https://github.com/zakzakxzak/self-serve-lab-business/commit/5d93d7b4b6067def5aa814d1450fabc72e0ac9aa) |
| [build_pack.py](build_pack.py) | [b2603869](https://github.com/zakzakxzak/self-serve-lab-business/commit/b26038690e9ee45cc49fb91ec7b19332754a83f5) |
| [test_pack.py](test_pack.py) | [8b7a073c](https://github.com/zakzakxzak/self-serve-lab-business/commit/8b7a073c9efb268b95a9a457ec0d53203ee696da) |
| [LAUNCH.md](LAUNCH.md) | [a4421557](https://github.com/zakzakxzak/self-serve-lab-business/commit/a442155767a29f3826c2ea04fd6212abf6df6a85) |
| [OPERATIONS.md](OPERATIONS.md) | [598689d6](https://github.com/zakzakxzak/self-serve-lab-business/commit/598689d64922d2a446364cecfe78f6ed4da1af3d) |
| [SELLER-RESEARCH.md](SELLER-RESEARCH.md) | [221c193c](https://github.com/zakzakxzak/self-serve-lab-business/commit/221c193c8d9495ecd7d278fcfdd40d6e3d8a3775) |

## Reproduce

1. In a trusted cloud environment with Python 3.12, Chromium, Playwright, openpyxl, XlsxWriter and LibreOffice installed, check out this branch. A phone owner can leave these steps to a contributor.
2. From the root run `python3 test_seller.py` then `python3 test_pack.py`. The first expects Chromium on PATH or a Playwright browser. The second needs soffice and a writable temporary directory. To regenerate in a clean folder, copy build_pack.py there, run it and compare formulas and sample results before replacing any release.
3. Chromium verified a 320px layout, no outbound page requests, invalid rates, reset, decimal comma, losses and independent price-floor calculations. Direct sandbox launch failed on a browser system call. The same local checks succeeded with the approved browser runtime. LibreOffice recalculated edited values, including the 10% versus 30% promo, invalid rates, blank rows and a loss. The workbook has 200 formula cells, no macros and no external references. The original binary was checked against the GitHub blob.
4. Local Agent Playbook in a scoped checkout used dependency tickets and independent reviews. An early plan-only check omitted older suites. Restored those and reran all five checks including mobile research and seller pricing. PLAN01, ACCESS01, DEMO01, QA01 and PACK01 passed. Cached checks are not new runs. Keep the evidence here because the local queue, private dashboard and machine-specific paths do not travel with GitHub.

## Parallel work protocol

- Assign one writer per file. Start from the latest branch revision. Use distinct IDs and separate branches for concurrent edits. Announce dependencies in the checkpoint. Read related lessons first and test with dummy inputs. Contributors should never need owner credentials.
- Upload each completed task immediately. Use a commit subject with ID, result and next action. Confirm the remote contents. If another writer changed the file, reread and reconcile instead of force-pushing. Update this note when priorities, failures or blockers change. Check history for commits newer than this table.
- Independent reviewer verifies a clean revision. If a check fails, record cause, fix, rerun and retain a regression test. Do not change the acceptance criteria merely to pass. Roll back via a reviewed revert of the affected checkpoint on a new branch. Never reset shared history.
- For future sessions with the playbook installed, recreate open tasks only. Use the [team guide](https://github.com/zakzakxzak/agent-playbook/blob/main/.agent-kit/TEAM.md) and include the two product tests above. Do not overwrite a project's existing checks. Record actual costs only. No fee was paid for hosting or distribution and no provider usage bill was available.

## Remaining gates

No physical phone compatibility or save-and-reopen proof. No province, legal structure, account eligibility, processor onboarding, checkout test or settled payment confirmed. No publication or customer contact. The C$9.99 offer remains hypothetical. The owner chose repo-only collaboration. After FIELD01, ask for permission before external tests and follow the interest gate in PLAN01. If no external work is authorized, keep the release on hold. The next work available without external access is fixing any documented device issue.
