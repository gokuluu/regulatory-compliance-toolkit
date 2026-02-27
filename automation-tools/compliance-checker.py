#!/usr/bin/env python3
"""
Compliance Document Checker
============================

Validates whether a product's documentation set is complete
for a target market regulatory submission.

Covers: UAE (Dubai Municipality), EU (CPNP), USA (FDA), 
        Saudi Arabia (SFDA), GCC (ECAS), Global (IFRA)

Usage:
    python compliance-checker.py --product "Atoor Oud 50ml" --market UAE
    python compliance-checker.py --list-markets
    python compliance-checker.py --check-all products.csv

Author: Gokul Iyappan <imgokulaa@gmail.com>
License: MIT
"""

import argparse
import sys
from dataclasses import dataclass, field
from typing import List, Dict, Optional
from datetime import date, datetime


# ── Document Requirements by Market ───────────────────────────────────────

MARKET_REQUIREMENTS: Dict[str, List[Dict]] = {
    'UAE': [
        {'doc': 'Certificate of Analysis (COA)',       'mandatory': True,  'expiry_months': 24},
        {'doc': 'Certificate of Ingredients (COI)',    'mandatory': True,  'expiry_months': 36},
        {'doc': 'IFRA Certificate',                    'mandatory': True,  'expiry_months': 12},
        {'doc': 'Dubai Municipality Registration',     'mandatory': True,  'expiry_months': 36},
        {'doc': 'Halal Certificate (if applicable)',   'mandatory': False, 'expiry_months': 12},
        {'doc': 'Product Label (Arabic + English)',    'mandatory': True,  'expiry_months': None},
        {'doc': 'Safety Data Sheet (SDS)',             'mandatory': True,  'expiry_months': 60},
        {'doc': 'Authorised Agent Letter',             'mandatory': True,  'expiry_months': 12},
    ],
    'EU': [
        {'doc': 'CPNP Notification',                   'mandatory': True,  'expiry_months': None},
        {'doc': 'Responsible Person (RP) Designation', 'mandatory': True,  'expiry_months': 12},
        {'doc': 'Product Information File (PIF)',       'mandatory': True,  'expiry_months': None},
        {'doc': 'Safety Assessment Report',            'mandatory': True,  'expiry_months': 60},
        {'doc': 'IFRA Certificate',                    'mandatory': True,  'expiry_months': 12},
        {'doc': 'Ingredient INCI List',                'mandatory': True,  'expiry_months': None},
        {'doc': 'EU Labelling Compliance',             'mandatory': True,  'expiry_months': None},
    ],
    'USA': [
        {'doc': 'FDA Facility Registration',           'mandatory': True,  'expiry_months': 24},
        {'doc': 'FDA Product Listing (MoCRA)',         'mandatory': True,  'expiry_months': 12},
        {'doc': 'Safety Substantiation',               'mandatory': True,  'expiry_months': None},
        {'doc': 'IFRA Certificate',                    'mandatory': True,  'expiry_months': 12},
        {'doc': 'US Labelling Compliance (INCI/oz)',   'mandatory': True,  'expiry_months': None},
        {'doc': 'Certificate of Analysis (COA)',       'mandatory': True,  'expiry_months': 24},
    ],
    'KSA': [
        {'doc': 'SFDA Product Registration',           'mandatory': True,  'expiry_months': 36},
        {'doc': 'Certificate of Analysis (COA)',       'mandatory': True,  'expiry_months': 24},
        {'doc': 'Certificate of Ingredients (COI)',    'mandatory': True,  'expiry_months': 36},
        {'doc': 'IFRA Certificate',                    'mandatory': True,  'expiry_months': 12},
        {'doc': 'Halal Certificate',                   'mandatory': True,  'expiry_months': 12},
        {'doc': 'Arabic Labelling',                    'mandatory': True,  'expiry_months': None},
        {'doc': 'Authorised Agent Letter (KSA)',       'mandatory': True,  'expiry_months': 12},
    ],
}


# ── Data Model ─────────────────────────────────────────────────────────────

@dataclass
class DocumentRecord:
    """Represents a document in a product's compliance file."""
    name: str
    present: bool = False
    expiry_date: Optional[date] = None

    def days_until_expiry(self) -> Optional[int]:
        if not self.expiry_date:
            return None
        return (self.expiry_date - date.today()).days

    def is_expiring_soon(self, warning_days: int = 60) -> bool:
        days = self.days_until_expiry()
        return days is not None and 0 < days <= warning_days

    def is_expired(self) -> bool:
        days = self.days_until_expiry()
        return days is not None and days <= 0


@dataclass
class ComplianceCheckResult:
    """Result of a full compliance check for one product + market."""
    product: str
    market: str
    missing_mandatory: List[str] = field(default_factory=list)
    missing_optional: List[str] = field(default_factory=list)
    expiring_soon: List[str] = field(default_factory=list)
    expired: List[str] = field(default_factory=list)

    @property
    def is_compliant(self) -> bool:
        return len(self.missing_mandatory) == 0 and len(self.expired) == 0

    @property
    def status_emoji(self) -> str:
        if self.is_compliant and not self.expiring_soon: return '✅'
        if self.is_compliant and self.expiring_soon:     return '⚠️'
        return '❌'


# ── Checker Engine ─────────────────────────────────────────────────────────

def check_compliance(product_name: str, market: str, documents: List[DocumentRecord]) -> ComplianceCheckResult:
    """
    Checks document completeness for a product against a market's requirements.

    @param product_name - Name of the product being checked
    @param market       - Target market code (UAE, EU, USA, KSA)
    @param documents    - List of DocumentRecord objects in the product file

    @return ComplianceCheckResult with missing, expiring, and expired docs
    """
    market_upper = market.upper()
    if market_upper not in MARKET_REQUIREMENTS:
        raise ValueError(f"Unknown market: {market}. Available: {list(MARKET_REQUIREMENTS.keys())}")

    requirements = MARKET_REQUIREMENTS[market_upper]
    doc_lookup   = {d.name.lower(): d for d in documents}
    result       = ComplianceCheckResult(product=product_name, market=market_upper)

    for req in requirements:
        doc_name   = req['doc']
        doc_key    = doc_name.lower()
        doc_record = doc_lookup.get(doc_key)

        if not doc_record or not doc_record.present:
            if req['mandatory']:
                result.missing_mandatory.append(doc_name)
            else:
                result.missing_optional.append(doc_name)
        elif doc_record.is_expired():
            result.expired.append(f"{doc_name} (expired)")
        elif doc_record.is_expiring_soon():
            days = doc_record.days_until_expiry()
            result.expiring_soon.append(f"{doc_name} (expires in {days} days)")

    return result


def print_result(result: ComplianceCheckResult):
    """Prints a formatted compliance check result to stdout."""
    print(f"\n{'='*60}")
    print(f"  {result.status_emoji} COMPLIANCE CHECK: {result.product}")
    print(f"  Market: {result.market} | Status: {'COMPLIANT' if result.is_compliant else 'NON-COMPLIANT'}")
    print(f"{'='*60}")

    if result.missing_mandatory:
        print(f"\n  ❌ MISSING (mandatory — {len(result.missing_mandatory)} documents):")
        for doc in result.missing_mandatory:
            print(f"     • {doc}")

    if result.expired:
        print(f"\n  🔴 EXPIRED ({len(result.expired)} documents):")
        for doc in result.expired:
            print(f"     • {doc}")

    if result.expiring_soon:
        print(f"\n  ⚠️  EXPIRING SOON ({len(result.expiring_soon)} documents):")
        for doc in result.expiring_soon:
            print(f"     • {doc}")

    if result.missing_optional:
        print(f"\n  ℹ️  OPTIONAL — not present ({len(result.missing_optional)} documents):")
        for doc in result.missing_optional:
            print(f"     • {doc}")

    if result.is_compliant:
        notice = " (renewal action required)" if result.expiring_soon else ""
        print(f"\n  ✅ Product is compliant for {result.market}{notice}")
    else:
        print(f"\n  ❌ Remediation required before {result.market} submission")

    print()


# ── Main ───────────────────────────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description='Regulatory Compliance Document Checker')
    parser.add_argument('--product',      type=str, help='Product name')
    parser.add_argument('--market',       type=str, help='Target market code (UAE, EU, USA, KSA)')
    parser.add_argument('--list-markets', action='store_true', help='List available markets')
    parser.add_argument('--demo',         action='store_true', help='Run a sample check')
    args = parser.parse_args()

    if args.list_markets:
        print("Available markets:", ', '.join(MARKET_REQUIREMENTS.keys()))
        return

    if args.demo or not args.product:
        # Demo with sample Atoor product, partial docs
        print("🔍 Running demo compliance check for: 'Atoor Oud 50ml' → UAE")
        demo_docs = [
            DocumentRecord('Certificate of Analysis (COA)', present=True, expiry_date=date(2026, 6, 15)),
            DocumentRecord('Certificate of Ingredients (COI)', present=True, expiry_date=date(2027, 1, 1)),
            DocumentRecord('IFRA Certificate', present=True, expiry_date=date(2025, 3, 10)),  # Expiring soon
            DocumentRecord('Safety Data Sheet (SDS)', present=True),
            DocumentRecord('Product Label (Arabic + English)', present=True),
            # Dubai Municipality Registration — MISSING (mandatory)
            # Authorised Agent Letter — MISSING (mandatory)
        ]
        result = check_compliance('Atoor Oud 50ml', 'UAE', demo_docs)
        print_result(result)
        return

    print(f"🔍 Checking compliance for '{args.product}' → {args.market}")
    print("ℹ️ No document file provided. Use --demo to see a sample, or extend this tool with your document store.")


if __name__ == '__main__':
    main()
