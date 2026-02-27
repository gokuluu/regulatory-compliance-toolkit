# Regulatory Compliance Toolkit
>
> **International regulatory compliance frameworks for fragrance and cosmetics — 196-country coverage, 95%+ compliance rate**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Countries](https://img.shields.io/badge/Countries%20Covered-196-brightgreen)](https://github.com/gokuluu/regulatory-compliance-toolkit)
[![Compliance](https://img.shields.io/badge/Compliance%20Rate-95%25%2B-blue)](https://github.com/gokuluu/regulatory-compliance-toolkit)
[![Incidents](https://img.shields.io/badge/Regulatory%20Incidents-Zero-brightgreen)](https://github.com/gokuluu/regulatory-compliance-toolkit)
[![Author](https://img.shields.io/badge/Author-Gokul%20Iyappan-blue)](https://github.com/gokuluu)

---

## Overview

A comprehensive regulatory compliance toolkit developed from 5+ years of managing fragrance product registrations, import/export documentation, and regulatory submissions across 196 countries — with a perfect record of **zero regulatory incidents**.

Covers primary frameworks: **IFRA** (International Fragrance Association), **FDA** (US Food & Drug Administration), **CPNP** (EU Cosmetic Products Notification Portal), **Dubai Municipality**, and country-specific GCC requirements.

---

## Compliance Coverage

| Framework | Region | Key Requirements | Status |
|-----------|--------|-----------------|--------|
| **IFRA Standards** | Global | Ingredient restrictions, safety assessments | ✅ Active |
| **FDA Registration** | United States | OTC drug listing, cosmetic registration | ✅ Active |
| **CPNP** | European Union | Product notification, RP designation | ✅ Active |
| **Dubai Municipality** | UAE | Product registration, halal certification | ✅ Active |
| **ECAS** | UAE/GCC | Emirates Conformity Assessment Scheme | ✅ Active |
| **Saudi SFDA** | Saudi Arabia | Product registration, labelling | ✅ Active |

---

## Track Record

| Metric | Result |
|--------|--------|
| **Compliance Rate** | 95%+ maintained continuously |
| **Regulatory Incidents** | Zero (12-month record) |
| **Countries Managed** | 196 (active product registrations) |
| **Audit Readiness** | Documentation retrieval < 2 hours |
| **Submission Lead Time** | 30% reduction vs. manual process |

---

## Repository Contents

```
regulatory-compliance-toolkit/
├── frameworks/
│   ├── ifra-compliance-checklist.md         ← IFRA standard requirements
│   ├── fda-registration-guide.md            ← FDA cosmetic registration steps
│   └── cpnp-submission-workflow.md          ← EU CPNP process guide
├── country-specific/
│   └── uae-dubai-municipality/guide.md      ← UAE Dubai Municipality process
├── templates/
│   └── shipment-documentation-checklist.md  ← Export/import doc checklist
└── automation-tools/
    └── compliance-checker.py                ← Python: document validation tool
```

---

## Key Frameworks

### IFRA Compliance

The International Fragrance Association standards define maximum usage levels for fragrance ingredients across 12 product categories. Compliance requires:

- IFRA Certificate for each fragrance from supplier
- Usage level verification against category limits
- Annual review for updated standard amendments

### Dubai Municipality Registration

Products sold in UAE require DM registration through the SALAMA system:

- Certificate of Analysis (COA) and Certificate of Ingredients (COI)
- Halal certification (where applicable)
- Approved laboratory test reports
- Local agent/distributor authorisation

### FDA Cosmetic Registration

Under the MoCRA (2022 Modernization of Cosmetics Regulation Act):

- Facility registration (biennial)
- Product listing (annual)
- Serious adverse event reporting
- Safety substantiation documentation

---

## Automation Tools

### `compliance-checker.py`

Python tool that validates whether a product's documentation set is complete for a target market. Input: product name + target country. Output: missing documents list + priority remediation steps.

```bash
python compliance-checker.py --product "Atoor Oud 50ml" --market UAE
# Output: ✅ COA present | ✅ COI present | ❌ DM registration pending | ⚠️ IFRA cert expires in 45 days
```

---

## Risk Management Philosophy

Regulatory compliance is a **risk elimination activity**, not a checkbox exercise.

**Framework:**

1. **Proactive monitoring** — track standard amendments quarterly
2. **Document expiry tracking** — IFRA certs, lab reports, registrations
3. **Audit readiness** — all documents retrievable in < 2 hours
4. **Supply chain compliance** — supplier-side requirements managed upstream
5. **Country-specific buffers** — 30-day lead time built into all submissions

---

## Author

**Gokul Iyappan** — Regulatory Compliance & Operations Lead  
Dubai, UAE | [LinkedIn](https://www.linkedin.com/in/gokuluu) | [GitHub](https://github.com/gokuluu)

---

## Disclaimer

This toolkit represents frameworks and processes developed for specific operational contexts. Regulatory requirements change frequently. Always verify current requirements with the relevant regulatory authority before submission. This is not legal or regulatory advice.

## License

MIT — See [LICENSE](LICENSE)
