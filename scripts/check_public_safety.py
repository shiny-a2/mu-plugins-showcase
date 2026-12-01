#!/usr/bin/env python3
"""Refuse to publish anything that should not leave the private repository.

This runs before every push. Publishing is the one action in this project that
cannot be undone: a private mistake is a commit to amend, a public one is
already indexed. So the checker is deliberately paranoid and fails closed — an
unreadable file, an unexpected path, or an unknown pattern is a failure, not a
warning.

It reports stable category names and never echoes the offending content, so the
failure output itself cannot become the leak.
"""

import hashlib
import pathlib
import re
import sys
from typing import List, Tuple

ROOT = pathlib.Path(__file__).resolve().parents[1]

# An allowlist rather than a denylist. A new file is a deliberate decision, not
# something that arrives by accident with a git add -A.
APPROVED_PATHS = frozenset(
    {
        "docs/releases/archived-product-id-redirect-1.0.0.md",
        "docs/releases/catalogue-import-reliability-1.2.1.md",
        "docs/releases/photoshop-scheduled-templates-22.1.7-candidate.md",
        "docs/releases/reviewed-jewelry-types-1.3.0-candidate.md",
        "docs/releases/scoped-photoshop-render-candidate-20261201.md",
        "docs/releases/set-catalogue-media-1.0.0-candidate.md",
        "docs/releases/supplier-cron-read-3.4.10-candidate.md",
        "docs/releases/supplier-cron-read-3.4.10.md",
        "docs/releases/wrist-catalogue-media-candidate.md",
        "docs/releases/carousel-background-discovery-2026-11-25.md",
        "docs/releases/cache-warmer-load-deferral-2026-11-25.md",
        "docs/update-notes-october-2026-archive.md",
        "docs/releases/home-render-once-2026-11-25.md",
        "docs/releases/home-render-performance-2026-11-25.md",
        "docs/releases/approved-image-publication-2026-11-25.md",
        "docs/releases/competitor-cold-report-2026-11-25.md",
        "docs/releases/order-exchange-wallet-1.8.0.md",
        "docs/releases/competitor-source-availability-2026-11-25.md",
        "docs/releases/competitor-activity-reuse-2026-11-25.md",
        "docs/releases/repair-photo-framing-confirmations-2026-11-25.md",
        "docs/releases/competitor-report-reuse-2026-11-25.md",
        "docs/releases/club-exact-tier-labels-20261119.md",
        "docs/releases/club-approved-launch-tokens-20261119.md",
        "docs/releases/club-source-reconciliation-20261118.md",
        "docs/releases/club-launch-invoice-clarity-20261118.md",
        "docs/releases/2026-11-18-purchase-standing.md",
        "docs/releases/repair-market-notifications-2.17.2.md",
        "docs/releases/repair-photo-review-2026-11-18.md",
        "docs/releases/technician-photo-gallery-2026-11-24.md",
        "docs/releases/verified-account-signin-2026-11-24.md",
        "docs/releases/repair-branch-queue-2026-11-24.md",
        "docs/releases/repair-case-drafts-2.17.0.md",
        "docs/releases/timed-sale-preview-2026-11-18.md",
        "docs/releases/branch-exchange-review-2026-11-18.md",
        "docs/releases/2026-11-18-purchase-standing.md",
        "docs/releases/2026-11-18-reviewed-counter-corrections.md",
        "docs/releases/verified-sales-context-2026-11-17.md",
        "docs/releases/2026-11-18-counter-sale-announcements.md",
        "docs/releases/category-sitemap-lastmod-2026-11-17.md",
        "docs/releases/rules-link-design-20261117.md",
        "docs/releases/purchase-policy-1.3.0.md",
        ".gitignore",
        "README.md",
        "docs/releases/customer-name-review-2026-11-17.md",
        "docs/releases/sms-template-contracts-2026-11-17.md",
        "docs/architecture-notes.md",
        "docs/brand-directory-ux.md",
        "docs/club-earning-policy.md",
        "docs/club-notification-sms.md",
        "docs/currency-delivery-pricing.md",
        "docs/desk-showroom-count.md",
        "docs/country-gate-browser-pass.md",
        "docs/customer-panel-preview.md",
        "docs/cache-boundary.md",
        "docs/catalog-image-batching.md",
        "docs/caterpillar-product-guidance.md",
        "docs/loyalty-storefront.md",
        "docs/loyalty-scheduler-recovery.md",
        "docs/marketplace-seller-registration.md",
        "docs/marketplace-reviewed-edits.md",
        "docs/operator-feedback-labels.md",
        "docs/privacy-boundary.md",
        "docs/supplier-feed-controls.md",
        "docs/update-notes.md",
        "docs/update-notes-2026-11-04.md",
        "docs/update-notes-2026-11-06.md",
        "docs/black-friday-shopping-picks.md",
        "docs/releases/2026-11-24-order-receipt-pricing.md",
        "docs/releases/2026-10-30.md",
        "docs/releases/2026-10-31-bulk-editor.md",
        "docs/releases/branch-desk-1.3.0-prepared.md",
        "docs/releases/branch-desk-1.3.1.md",
        "docs/releases/desk-controls-1.6.1.md",
        "docs/releases/apps-integration-2026-11-05.md",
        "docs/releases/unbox-commissioning-1.2.0.md",
        "docs/releases/unbox-free-post-1.2.1.md",
        "docs/releases/wrist-studio-2.0.2.md",
        "docs/releases/wrist-studio-2.0.6-preparation.md",
        "docs/releases/wrist-studio-2.0.8-preparation.md",
        "docs/releases/mobile-buybar-1.0.2-prepared.md",
        "docs/releases/product-front-speed-2026-11-05.md",
        "docs/releases/repair-marketplace-counts-2.14.8.md",
        "docs/releases/repair-intake-2.15.0.md",
        "docs/releases/repair-workspace-2.15.1.md",
        "docs/releases/repair-payment-review-2.15.2.md",
        "docs/releases/archive-filter-counts-2026-11-19.md",
        "docs/releases/filter-count-visibility-2026-11-28.md",
        "docs/releases/filter-prewarm-reuse-2026-11-28.md",
        "docs/releases/administrative-access-2026-11-19.md",
        "docs/releases/php-error-log-retention-2026-11-19.md",
        "docs/releases/manage-metric-comparison-2026-11-19.md",
        "docs/releases/manage-competitor-decisions-1.6.1.md",
        "docs/releases/competitor-brand-evidence-2026-11-18.md",
        "docs/releases/manage-small-brand-activity-1.12.7.md",
        "docs/releases/manage-market-advisor-1.9.0.md",
        "docs/releases/operations-data-review-2026-11-16.md",
        "docs/releases/2026-11-16-confirmed-reference-correction.md",
        "docs/releases/2026-11-16-supplier-import-automation.md",
        "docs/releases/desk-count-review-1.7.0.md",
        "docs/releases/occasion-gifts-1.1.0.md",
        "docs/releases/repair-authenticity-payment-review-2.16.3.md",
        "docs/releases/go-giftcard-2026-11-11.md",
        "docs/releases/bulk-editor-save-speed-2026-11-11.md",
        "docs/releases/brand-header-2026-11-12.md",
        "docs/releases/brand-menu-2026-11-17.md",
        "docs/releases/order-stock-location-2026-11-14.md",
        "docs/releases/supplier-warranty-location-2026-11-15.md",
        "docs/releases/supplier-catalog-workflow-2026-11-16.md",
        "docs/releases/repair-marketplace-counts-2026-11-15.md",
        "docs/releases/repair-marketplace-scope-2026-11-05.md",
        "samples/README.md",
        "samples/php/admin-action-policy.php",
        "samples/php/bounded-cleanup-loop.php",
        "samples/php/request-classifier.php",
        "scripts/check_public_safety.py",
        "tests/test_public_safety.py",
        ".github/workflows/public-safety.yml",
    }
)

# This repository publishes deliberately rewritten sample code, so PHP under
# samples/ is expected. That is a narrow exemption from the embedded-source rule
# and nothing else: every other rule still applies to those files, and a sample
# outside samples/ is still refused. Pinned by a test.
SAMPLE_SOURCE_PREFIX = "samples/"

MAX_FILE_BYTES = 256 * 1024
# The long-running chronological note narrowly crossed the generic ceiling.
# Keep the exception path-specific and bounded; new documents retain 256 KiB.
FILE_SIZE_LIMITS = {"docs/update-notes.md": 264 * 1024}
SECRET_PATTERNS: Tuple[Tuple[str, "re.Pattern[bytes]"], ...] = (
    ("private-key", re.compile(rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----")),
    ("certificate", re.compile(rb"-----BEGIN " rb"CERTIFICATE-----")),
    ("aws-access-key", re.compile(rb"\bAKIA[0-9A-Z]{16}\b")),
    ("github-token", re.compile(rb"\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("generic-secret", re.compile(rb"\bsk-[A-Za-z0-9_-]{20,}\b")),
    (
        "secret-assignment",
        re.compile(
            rb"(?i)\b(?:password|passwd|client_secret|api[_-]?key|access[_-]?token)"
            rb"\s*[:=]\s*[\"']?[A-Za-z0-9_./+=-]{12,}"
        ),
    ),
)

IPV4 = re.compile(r"(?<![0-9.])(?:[0-9]{1,3}\.){3}[0-9]{1,3}(?![0-9.])")
EMAIL = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.IGNORECASE)
# Iranian mobile numbers, in every form the store's own code accepts.
MOBILE = re.compile(r"(?<![0-9])(?:\+98|0098|0)?9[0-9]{9}(?![0-9])")

# Things that identify this particular client, its infrastructure, or its
# private source. None of them belong in a public engineering write-up.
CLIENT_TERMS = re.compile(
    r"(?i)\b(?:javaheri\w*|kavenegar|snapp\s*pay|snapppay|digikala|torob|"
    r"public_html|cpanel|almalinux|litespeed|memcached|"
    r"wp-config|wp_postmeta|wp_options|a2_ch_\w+|a2_crm_\w+|crmnahayi)\b"
)

# Source code, rather than a description of it.
EMBEDDED_SOURCE = re.compile(
    r"(?m)(?:<\?php|\bwp_ajax_|\badd_action\s*\(|\badd_filter\s*\(|"
    r"\bINSERT\s+INTO\b|\bCREATE\s+TABLE\b|\$wpdb\b)"
)

# A long hex run is either an internal digest or a key. Neither is publishable.
LONG_HEX = re.compile(r"(?<![0-9a-fA-F])[0-9a-fA-F]{32,}(?![0-9a-fA-F])")

# example.* are the reserved documentation domains; the other two are this
# project's own public presence. Nothing client-owned is listed, on purpose.
ALLOWED_DOMAINS = frozenset(
    {"example.com", "example.net", "example.org", "example.test", "amiraliyaghouti.com", "github.com"}
)
DOMAIN = re.compile(
    r"(?<![A-Za-z0-9_-])(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?\.)+"
    r"(?:com|net|org|io|dev|ir|co|app|cloud|me)(?![A-Za-z0-9-])"
)


def content_failures(relative: str, data: bytes) -> List[str]:
    failures: List[str] = []

    if len(data) > FILE_SIZE_LIMITS.get(relative, MAX_FILE_BYTES):
        return ["file-too-large"]

    if b"\x00" in data:
        return ["binary-content"]

    for name, pattern in SECRET_PATTERNS:
        if pattern.search(data) is not None:
            failures.append(name)

    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return failures + ["invalid-utf8"]

    if IPV4.search(text) is not None:
        failures.append("ip-address")

    if EMAIL.search(text) is not None:
        failures.append("email-address")

    if MOBILE.search(text) is not None:
        failures.append("mobile-number")

    if relative != "scripts/check_public_safety.py" and CLIENT_TERMS.search(text) is not None:
        failures.append("client-or-infrastructure-identifier")

    # The checker necessarily contains its own patterns; exempting only this file
    # keeps the rule honest everywhere else. The test suite deliberately builds
    # its fixtures from concatenated fragments rather than being exempted, so it
    # can prove each rule without carrying the payload it asserts about.
    if relative != "scripts/check_public_safety.py":
        if not relative.startswith(SAMPLE_SOURCE_PREFIX) and EMBEDDED_SOURCE.search(text) is not None:
            failures.append("embedded-source")

        # Pinning a workflow action to a commit is required — an unpinned action
        # is the actual risk — and a commit id is the opposite of a secret. The
        # exemption is therefore scoped to that exact shape in that exact place,
        # not to the file, so any other long hex in a workflow still fails.
        scanned_for_hex = text

        if relative.startswith(".github/workflows/"):
            scanned_for_hex = re.sub(r"uses: \S+@[0-9a-f]{40}\b", "uses: <pinned>", scanned_for_hex)

        if LONG_HEX.search(scanned_for_hex) is not None:
            failures.append("long-hex-digest")

    for match in DOMAIN.finditer(text):
        domain = match.group().lower().rstrip(".")
        if domain not in ALLOWED_DOMAINS:
            failures.append("unapproved-domain")
            break

    return failures


def main() -> int:
    findings: List[str] = []
    seen = set()

    for path in sorted(ROOT.rglob("*")):
        if not path.is_file():
            continue

        relative = path.relative_to(ROOT).as_posix()

        if relative == ".git" or relative.startswith(".git/") or "__pycache__" in relative:
            continue

        seen.add(relative)

        if relative not in APPROVED_PATHS:
            findings.append(f"{relative}: unapproved-path")
            continue

        try:
            data = path.read_bytes()
        except OSError:
            findings.append(f"{relative}: unreadable")
            continue

        for failure in content_failures(relative, data):
            findings.append(f"{relative}: {failure}")

    if findings:
        print("public showcase safety scan: FAILED")
        for finding in findings:
            print("  - " + finding)
        return 1

    digest = hashlib.sha256(
        b"".join(sorted((ROOT / p).read_bytes() for p in seen))
    ).hexdigest()[:12]
    print(f"public showcase safety scan: ok ({len(seen)} files, content digest {digest})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
