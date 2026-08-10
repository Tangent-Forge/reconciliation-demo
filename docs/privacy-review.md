# Privacy / clean-room review

**Status: cleared for public use.**

This repository contains a data-reconciliation demo built for portfolio
purposes. Before publishing it anywhere, run this checklist again.

## Attestation

- The company name ("Northstar Facility Services"), all customer IDs,
  project IDs, work-order numbers, invoice/payment IDs, dates, dollar
  amounts, and every seeded exception in this dataset were **generated
  from scratch** by `fixtures/generate_fixtures.py` using a fixed random
  seed. Nothing was copied, renamed, rescaled, or "sanitized" from any
  real client, employer, or project dataset.
- The reconciliation logic (`src/normalize.py`, `src/reconcile.py`,
  `src/classify.py`) implements a general pattern (join two or more
  sources that should agree, surface what doesn't) that is not specific
  to any one client's schema, cost-code structure, or business rules.
- No file in this repository references any real company, project number,
  contract value, or individual by name.

## Why this matters

The person building this demo currently holds a full-time role where the
strongest real evidence of this exact skill set exists inside a client
project marked business-sensitive. That evidence is genuinely strong, but
it cannot be used as public portfolio proof without the employer's
written permission (separate from this demo, and not yet obtained as of
this writing). This repository exists specifically so that a portfolio
case study doesn't have to wait on that permission.

## Before every future publish

- [ ] Re-read this file.
- [ ] Confirm no new fixture, script, or doc references real names, real
      dollar amounts, or a real project/job number.
- [ ] If in doubt about a specific number or pattern, generalize it further
      rather than publishing it "to be safe."
