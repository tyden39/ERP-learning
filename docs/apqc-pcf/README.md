# APQC Process Classification Framework (PCF) — Cross-Industry v7.4

AI-ready conversion of `K014750_APQC Process Classification Framework (PCF) - Cross Industry - PDF Version 7.4.pdf` (August 2024).

## What it is

A taxonomy of cross-functional business processes used to compare organizational performance. It has 13 enterprise-level categories: 1.0–6.0 are operating processes, 7.0–13.0 are management and support services.

## Levels and numbering

| Level | Name | Code pattern | Count |
|---|---|---|---|
| 1 | Category | `N.0` | 13 |
| 2 | Process Group | `N.N` | 72 |
| 3 | Process | `N.N.N` | 357 |
| 4 | Activity | `N.N.N.N` | 1297 |
| 5 | Task | `N.N.N.N.N` | 189 |

- `code` is the hierarchical number (e.g. `1.1.1`); its parent is the code with the last segment removed (level 2 parents are `N.0`).
- `pcf_id` is APQC's stable 5-digit element ID. It identifies the concept, so it can appear twice when APQC reuses an element (13.7.5–13.7.11 and 13.8.5–13.8.11 share IDs).
- Source gaps kept as-is: there is no 13.8.4 in the PDF, and 11.1.3.5 is printed twice (deduplicated here).

## Files

- `pcf.jsonl` — one JSON object per element: `code`, `pcf_id`, `name`, `level`, `level_name`, `parent_code`, `category`, `path`. Best for programmatic lookup and RAG.
- One Markdown file per category (below), for reading or chunking by category.
- `introduction.md` — full front matter of the PDF: overview, history, level definitions, numbering scheme, copyright.

| Code | Category | PCF ID | Elements | File |
|---|---|---|---|---|
| 1.0 | Develop Vision and Strategy | 10002 | 130 | [01-develop-vision-and-strategy.md](01-develop-vision-and-strategy.md) |
| 2.0 | Develop and Manage Products and Services | 10003 | 100 | [02-develop-and-manage-products-and-services.md](02-develop-and-manage-products-and-services.md) |
| 3.0 | Market and Sell Products and Services | 10004 | 205 | [03-market-and-sell-products-and-services.md](03-market-and-sell-products-and-services.md) |
| 4.0 | Manage Supply Chain for Physical Products | 20022 | 147 | [04-manage-supply-chain-for-physical-products.md](04-manage-supply-chain-for-physical-products.md) |
| 5.0 | Deliver Service | 20025 | 67 | [05-deliver-service.md](05-deliver-service.md) |
| 6.0 | Manage Customer Service | 20085 | 104 | [06-manage-customer-service.md](06-manage-customer-service.md) |
| 7.0 | Develop and Manage Human Capital | 10007 | 153 | [07-develop-and-manage-human-capital.md](07-develop-and-manage-human-capital.md) |
| 8.0 | Manage Information Technology (IT) | 20607 | 321 | [08-manage-information-technology-it.md](08-manage-information-technology-it.md) |
| 9.0 | Manage Financial Resources | 17058 | 266 | [09-manage-financial-resources.md](09-manage-financial-resources.md) |
| 10.0 | Acquire, Construct, and Manage Assets | 19207 | 89 | [10-acquire-construct-and-manage-assets.md](10-acquire-construct-and-manage-assets.md) |
| 11.0 | Manage Enterprise Risk, Compliance, Remediation, and Resiliency | 16437 | 56 | [11-manage-enterprise-risk-compliance-remediation-and-resiliency.md](11-manage-enterprise-risk-compliance-remediation-and-resiliency.md) |
| 12.0 | Manage External Relationships | 10012 | 54 | [12-manage-external-relationships.md](12-manage-external-relationships.md) |
| 13.0 | Develop and Manage Business Capabilities | 10013 | 236 | [13-develop-and-manage-business-capabilities.md](13-develop-and-manage-business-capabilities.md) |

## Attribution

APQC's Process Classification Framework® (PCF) is an open standard developed by APQC, a nonprofit that promotes benchmarking and best practices worldwide. The PCF is intended to facilitate organizational improvement through process management and benchmarking, regardless of industry, size, or geography. To download the full PCF or industry-specific versions of the PCF, as well as associated measures and benchmarking, please visit www.apqc.org/pcf.
