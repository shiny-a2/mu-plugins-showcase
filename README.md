# MU Plugins Showcase

## December 29 preview

The operator page now loads the revised local preview that requires note-specific permission. Browser checks on synthetic cards verified that ordinary typing still works with the preview disabled.

A local operator-card prototype lets staff review Persian note drafts before saving. Cancelling preserves typed text. Browser tests used synthetic input and simulated saves. No speech engine, microphone capture or live rollout is included.

## December 28 updates

### Catching conflicting receipts

A cashier can see the same total on two different baskets. The connector checks the original items, quantities and prices before treating a repeated invoice as a duplicate. It also flags a payment reference that appears under a second invoice number.

In an isolated test, a missing receipt held one sale while the following sale went through. The first sale was picked up on a later pass once the receipt was complete. Reassigning a customer link in the test store kept the purchase, tier credit, rewards and receipt notification out of the other account. Live verification is pending.

### A counter purchase in the customer’s club history

A paid store invoice can now appear in the customer’s CRM history and count toward their club tier. The club applies its usual points rules. A buyer without a verified membership keeps a purchase record without an automatic account or points grant.

In an isolated store, sending the same invoice twice and running the points calculation twice produced one purchase and one grant. Conflicting customer details and a stopped club schedule held the sale for review. Live store verification is pending.

The staff app refreshes the open customer card, sales report, club list and stock view without discarding an unfinished count. A guest receipt stays separate if someone registers the same phone later. Browser tests exercised reconnection, delayed replies and access changes in both themes on phone and desktop layouts.

### More focused watch filters · 1.6.8-rc12

Shoppers browsing a watch category see options relevant to watches. Seven jewellery groups no longer crowd the default list on the main watch page. A shared link with an existing selection keeps that selection available. Mixed categories retain their choices.

Browser checks on mobile and desktop found the same product links in the same order before and after the update. The jewellery page kept its full set of filters.

### Matching a counter sale to the right customer

Some stores keep phone numbers in a separate contact list. The connector can now use the primary mobile from that list. If the number also belongs to another customer, even as a secondary contact, the sale stays on hold for review.

In synthetic tests, the store received the same sale details from both supported contact layouts. The connector also flagged possible accounting documents without attaching them when the relationship to the invoice could not be verified. Live accounting checks remain pending.

### Checking what came back to each warehouse · Test release

A shop can refund a payment while the buyer still has the item. The accounting connector now checks the returned items against the quantities WooCommerce restored at each location. An unclear split waits for review.

On a temporary WooCommerce store, a test order drew one unit from each of two warehouses. Two separate refunds restored exactly one unit to each warehouse. The same checks passed with both WooCommerce order storage modes. The accounting responses were simulated.

Separate outage tests distinguished a connection loss before final approval from a lost response after approval. The first case resumed the checks. The second could only look for an existing invoice. An unrelated order from a previous installation also stayed on hold without blocking the queue.

## December 27 updates

### Connecting online sales with store accounting · Test release

The Windows connector checks paid web orders against the customer, product and warehouse records before submitting an invoice. When different locations supply the same order, each line keeps its actual stock location. Orders that cross separate accounting systems wait for review.

An operator can pair a store, pause incoming requests and check an order's history. In a test, the connector matched a buyer without a saved link by checking the account, mobile number and delivery address. A shared number or a changed address stopped the invoice. Replaying a counter sale created no extra sale or contact.

A refund can arrive in stages when two warehouses supplied the same item. In one simulation, the Excel report linked each refund to its original warehouse and invoice line. In another, the connection dropped after the second return. The connector verified the existing document on the next attempt without submitting it twice. An unclear warehouse split waited for review.

The connector can also attach an accounting voucher issued after the sale. It checks the invoice link and balanced amounts independently of the payment receipt. Tests rejected conflicting documents and kept an open web reservation from being counted as available stock.

The compatibility check can flag a missing field before the connector reads customer or sales records. In a test with one renamed field, it identified the affected part of the catalog and cleared the other eight checks.

In a simulated outage, the store recorded the sale but the reply never arrived. On the next run the connector found and verified the existing invoice, then linked its number to the order without creating a second sale. Installation and removal also passed on two Windows Server versions. A licensed test company is still needed before a live rollout.

## December 26 updates

### Showroom review · Desk 1.8.14

Managers can find outstanding showroom counts without scrolling past completed reviews. The queue opens on records that still need attention and offers filters by day and brand. A separate view keeps the full history for the selected day. Existing branch permissions and approval steps stay in place.

## December 22 updates

### Archive filters 1.6.8-rc11 · Returning to the watch list

When a saved filter opens an empty page, shoppers can return to the first page or follow a numbered link without losing their sort order. If the in-stock filter leaves the Rado collection empty, a single link clears it. The empty message stays separate from product cards so shoppers can distinguish a search result from a watch for sale.

### Comparing pocket watches

The new guide explains why two pocket watches with a silver finish may have different case materials. Shoppers can compare similar watches in similar condition and look for documentation before drawing conclusions about material or age. The edit removes a price range that could go stale. The surrounding shopping terms stay the same.

### Installment directory 1.4.4

The mobile and desktop footers now share a list of seven payment guides. Removing four outdated offers from the directory helps shoppers avoid starting an application with a former partner. The online payment guide remains available. Keyboard checks cover the links in both light and dark themes.

### Understanding Swarovski listings

The guide explains availability alerts and how to compare offers when a listing has no price. A 38 mm case gives shoppers a concrete comparison, and the FAQ explains why appearance alone cannot establish authenticity.

### Comparing Michael Kors watches

The guide compares 26 mm and 40 mm cases against a watch the shopper already wears. The updated FAQ explains which features can affect price and why appearance alone cannot establish authenticity.

### Comparing Gucci watches

The guide compares 27 mm and 35 mm cases and explains what an availability alert does. The pricing FAQ covers materials and model series, then shows why condition and documentation matter when comparing older watches.

### Calvin Klein search and sharing previews

The category description now guides shoppers to compare model codes, case sizes and prices. It avoids a blanket country-of-origin claim and keeps the comparison advice when the price summary refreshes.

### Comparing Calvin Klein watches

The buying guide compares 38 mm and 38.5 mm cases and explains how to compare prices for the same model. It also explains why a matching code and the weight of a watch cannot prove authenticity on their own. Shoppers can check the model specifications and ask for a traceable proof of purchase.

### Matching a watch to jewelry

The women’s watch guide compares two 24 mm Hanowa models. One pairs a rose gold dial with a matching strap. The other combines a silver dial with a two-tone strap. The comparison describes colors and helps shoppers choose a style.

### Choosing a Rado watch

The guide helps shoppers compare 39 mm and 36 mm cases against a watch that fits them well. It also explains how to compare prices by reference and condition. The FAQ clarifies that ceramic parts can still scratch.

### Checking the specifications of a Frederique Constant watch

The collection guide directs shoppers to the water resistance entry for their chosen reference. It also explains how to match reference numbers before comparing prices across listings.

### Comparing Frederique Constant watches

Shoppers can compare a 30 mm quartz watch with a 34 mm automatic model by reference number. The guide suggests measuring against a watch that already fits comfortably and links back to the wider collection.

### Swatch collection navigation

The label above the filters now identifies Swatch watch models. It covers both collaborations and the wider range, so shoppers can move past the first page without seeing an unrelated Gucci dealership reference.

### A clearer label for the Omega collection

The Omega collection includes bracelets alongside watches. A single product label replaces an unrelated Gucci dealership reference above the filters and fits all three pages, including the last page with a single item.

### Omax collection filters

A misplaced Gucci dealership reference above the filters could make shoppers think they had opened the wrong collection. The new label identifies the women's and men's Omax models. The guide to older models and the product links stay in place.

### A clearer label for the Cartier collection

The label above the filters now names the women's and men's Cartier models. It replaces an unrelated Gucci dealership reference that could confuse shoppers about which collection they were browsing.

### Choosing an Omega bracelet

Shoppers looking at jewellery were seeing advice about watch cases and movements. The revised guide explains how to compare bracelet colours and model codes, check wrist size and request a price when a listing calls for an enquiry. The product cards and sales terms stay unchanged.

### Comparing older Omax models

The collection guide used a price range and stock counts that could become outdated as the catalogue changed. The revised text explains how to match a model reference and compare watches in similar condition. It also distinguishes the origin of the movement from where the watch was assembled. The sales terms and link to the brand history stay in place.

### Reading prices in the Omega collection

Watch and bracelet listings can appear side by side. The revised guide asks shoppers to check the item type and model reference before comparing prices. It also points readers interested in the Omega and Swatch collaboration to its own collection. The edit replaces a fixed price range and availability claim while leaving product listings unchanged.

### Comparing G-Shock watches

The buying guide repeated an old starting price and model count in four places. The revised copy helps shoppers compare watches by model code, features and case length. The change leaves prices and stock records untouched. Checks cover both text blocks, their headings and links, and a neighboring collection.

### Going from the G-Shock guide to the right watches

Both catalogue buttons in the G-Shock history article led to the general watch collection. The updated links go straight to G-Shock watches. The checks follow the route through to a specific model and cover keyboard navigation on both buttons.

## December 21 updates

### Finding Roamer watches from the brand guide

The Roamer guide’s catalogue button used to take readers to Rado watches. The correction points it to the Roamer collection and keeps the article and button text intact. Both pages loaded successfully, so the check also compares the brand on the button with the heading at the destination.

### A more accurate watch FAQ

On one watch page, a question about brand history linked to a different watch. This correction hides that misleading answer for visitors while keeping the other six answers intact. Checks cover older cached answers, freshly generated answers and a second watch with a valid history link.

### Comparing two watches for daily wear

The selection guide promised ten brands but listed nine. The revised introduction gives shoppers a practical comparison instead. For a watch worn under a sleeve, check each model’s case thickness against a watch that already feels comfortable. The existing brand links stay in place.

### Checking the fit of a replacement watch strap

A brand name alone cannot tell a shopper whether a strap fits. The revised answer distinguishes a decorative bracelet from a replacement strap and asks shoppers to check their watch model and the attachment type. The visible answer and structured FAQ use the same wording.

### Checking a wedding gift before ordering

A photo of two watches can make a single-watch listing look like a pair. The matching watches guide asks shoppers to check the item count and each model in the listing before ordering a gift for two. Only the wedding advice paragraph changes.

### Choosing a watch for everyday use

The women's watch category now suggests comparing two dials in ordinary room light at the distance you normally check the time. This gives shoppers a practical way to judge readability. We verified the updated paragraph on mobile and desktop responses. The product listings and the rest of the guide were left in place.

### Clearer watch buying advice

The Elegangs category now helps shoppers compare watch case sizes and check whether a listed price covers one watch or a pair. The update preserves the existing link to matching pairs. We checked the published paragraph on mobile and desktop responses. Pricing and inventory data stayed unchanged.

### Product FAQ link checks

The review build keeps brand history links focused on guides. It omits the question when a guide is unavailable and refreshes older answers on the next render. Offline checks covered both themes, phone and desktop widths, and keyboard and pointer interaction. Live rollout is pending.

Prepared: [supplier source-price verification](docs/supplier-feed-controls.md), tested locally; deployment and production acceptance remain pending.

Installed: [approved image publication compatibility](docs/releases/approved-image-publication-2026-11-25.md), checked in a disposable store and on two live product pages.

The [cold competitor report update](docs/releases/competitor-cold-report-2026-11-25.md) records the released equal-result performance improvement with original evidence retained.

The [source availability update](docs/releases/competitor-source-availability-2026-11-25.md) separates complete inventory, sampled analysis and upstream collection failures.

The [daily competitor-evidence update](docs/releases/competitor-activity-reuse-2026-11-25.md) removes repeated processing while retaining the same management report.

The [Repair photo and confirmation update](docs/releases/repair-photo-framing-confirmations-2026-11-25.md) makes watch decisions deliberate and photo replacement easier to review.

The [competitor coverage update](docs/releases/competitor-report-reuse-2026-11-25.md) clarifies catalogue and analysis scope while reducing repeated report work.

The [repair queue update](docs/releases/repair-branch-queue-2026-11-24.md) keeps branch views separate and opens case details on demand.

An open case with a missed first-response deadline can now pass to another eligible sales operator. The case note names both operators and records the missed deadline. A manual transfer button is available in the case header. Tests covered repeated checks, excluded cases and rollback when the note could not be saved.

The operator card shows the customer’s club tier, lead source and lead number beneath the contact details. Phone and lead numbers use Persian digits. Browser checks covered known and missing values at phone and desktop widths in both themes.

The [verified profile update](docs/releases/verified-account-signin-2026-11-24.md) keeps named staff sign-in and customer history together.

Operators can dictate Persian text directly into a customer message, edit the draft and save it with a title using a single button. Phone and desktop browser checks exercised simulated speech input and template selection in both themes.

The operator card now shows why a case closed and summarizes its latest recorded order, including the item, status and date when available. A missing browsing timestamp no longer appears as a claim that the customer never visited. Browser tests covered a closed sale with an order and no browsing history on phone and desktop in both themes.

Operators can now save a reusable message while writing to a customer and carry the selected text into the SMS or chat workflow. Product sharing sits beside messaging in the card header, and operators can record the requested brand when a product is unavailable. Browser tests checked the message text and intended recipient using simulated requests at phone and desktop widths.

The operator customer card brings recent product views, cart additions and stock requests into the opening summary. It explains when the next contact is due and keeps branch selection beside the invitation that requires it. Browser tests covered choosing and changing an outcome on phone and desktop in light and dark themes.

The [technician photo update](docs/releases/technician-photo-gallery-2026-11-24.md) adds per-photo review tools and navigation through enlarged watch images.

Operators can filter their personal notification center by lead, follow-up, chat and ticket. Opening a notice takes them to the assigned record and saves its read status across devices. Browser checks covered filtering, opening a ticket and refreshing the list in light and dark themes at phone and desktop widths.

Released [per-photo background review](docs/releases/repair-photo-review-2026-11-18.md). The installed workflow returned a catalogue-photo preview for review.

Installed operations update: [leaner month comparison in a private dashboard](docs/releases/manage-metric-comparison-2026-11-19.md); authenticated response-time measurement remains pending.

Installed update: [supplier import follow-up and branch stock recovery](docs/releases/2026-11-16-supplier-import-automation.md), with live workflow observation still pending.

Installed repair update: [registration and publication notifications](docs/releases/repair-market-notifications-2.17.2.md); physical-device receipt remains unverified.

Latest repair workflow update: [editable cases and saved intake drafts](docs/releases/repair-case-drafts-2.17.0.md), released with installation and read-only access checks.
Latest operations update: [automatic supplier locations from warranty providers](docs/releases/supplier-warranty-location-2026-11-15.md).
Supplier preview installed: [reviewed catalog updates and traceable outcomes](docs/releases/supplier-catalog-workflow-2026-11-16.md); live writes and company acceptance remain pending.

Public-safe umbrella showcase for private WordPress MU-plugin work across WooCommerce performance, operations, API controls, diagnostics, admin safety, and frontend workflow improvements.

This repository is documentation and sanitized portfolio proof only. It is not a source mirror. Production MU-plugin source, logs, defensive implementation details, customer/order data, store identifiers, payment workflow details, and site-specific configuration stay private.

## Review Summary

- [Club introduction messages](docs/club-notification-sms.md): current level, next level and usable credit, including the regular silver introduction.

- [Correct club introduction level names](docs/releases/club-approved-launch-tokens-20261119.md): installed alignment with approved message positions, with previous send protection retained.

- [Preserved error logs with bounded rotation](docs/releases/php-error-log-retention-2026-11-19.md): the installed operations update keeps prior diagnostics available and limits future log growth; the next scheduled rotation still needs observation.

- [Administrative access recovery check](docs/releases/administrative-access-2026-11-19.md): a scoped production access change with an independent reconnection test and timed recovery path.

- [Reliable archive filter counts](docs/releases/archive-filter-counts-2026-11-19.md): large category filters now complete bounded count work without showing partial options; cold response time remains a follow-up.

- [Customer invoice clarity and club launch controls](docs/releases/club-launch-invoice-clarity-20261118.md): installed accounting references, explicit review states and clearer messaging counts, with native access checks.

- [Reviewed purchase sources and club balances](docs/releases/club-source-reconciliation-20261118.md): installed duplicate-source safeguards and a verified bounded reconciliation, with wallet history and unresolved evidence preserved.

- [Timed sale preview and brand discovery](docs/releases/timed-sale-preview-2026-11-18.md): a compact campaign countdown, temporary home introduction and automatically populated discounted-brand rail.

- [Repair case editing and saved drafts](docs/releases/repair-case-drafts-2.17.0.md): capture a phone number during a busy intake, finish the same case later and review who changed its information.

- Customers can return to a verified private chat for order, loyalty and marketplace information. After installation, the store rejected unverified requests for both account information and purchase history. [Verified sales context](docs/releases/verified-sales-context-2026-11-17.md)

- [Focused brand navigation](docs/releases/brand-menu-2026-11-17.md): priority and established best-selling brands appear directly, while complete alphabetical and country directories remain available.

- [Clearer brand category paths](docs/releases/brand-menu-2026-11-17.md#brand-category-paths): correct country wording in breadcrumbs while keeping category addresses stable and the responsive text readable.

- [Rules and contact page design](docs/releases/rules-link-design-20261117.md): installed responsive navigation and layout, with original branding and approved terms preserved; live mobile/desktop light/dark checks passed.

- **Purchase tracking, 18 November 2026.** The order confirmation page now emits a purchase for paid orders and confirmed card transfers. Reloading the page can retry a missed browser event using the same transaction ID. Item revenue reflects discounts, with shipping and tax reported separately. Tests covered unpaid orders, confirmed transfers and repeat visits. The callback was verified on the live store. A separate desktop test confirmed that the live homepage sent a page view and the Google collector returned HTTP 204. For the completed 31 October to 6 November test window, both Analytics properties reported events on control hostnames, while the storefront hostname had no reported events. Purchase attribution remains unverified.
- [Clearer purchase and return policies](docs/releases/purchase-policy-1.3.0.md): installed fulfillment choices, shipping responsibilities and linked marketplace terms, with scoped backups and live verification.

- [Birthday and anniversary gifts](docs/releases/occasion-gifts-1.1.0.md): installed gift terms, one reminder, responsive gift pages and verified conversion; new messaging templates await provider confirmation.

- [Market advisor and Google visibility](docs/releases/manage-market-advisor-1.9.0.md): evidence-linked priorities, explicit analysis and separately labelled search measurements.

- [Competitor brand evidence candidate](docs/releases/competitor-brand-evidence-2026-11-18.md): distinct reference counts, retailer drilldowns and a bounded watch-category source, with uncertainty shown explicitly.

- [Authenticity payment review in the repair desk](docs/releases/repair-authenticity-payment-review-2.16.3.md): a clear hold on further assessment and card issuance while physical receipt and a recorded return remain available.

- [Original brand artwork in the storefront header](docs/releases/brand-header-2026-11-12.md): a responsive light/dark logo update checked on the live home page.

- [Repair payment and customer-panel review](docs/releases/repair-payment-review-2.15.2.md): clearer receipt decisions, current invoice status and responsive service feedback.

- [Faster product bulk editing and visible save failures](docs/releases/bulk-editor-save-speed-2026-11-11.md): smaller editor pages, less broad refresh work and clear failure feedback.

- [Repair workspace polish and invoice release](docs/releases/repair-workspace-2.15.1.md): clearer customer-first intake, consistent staff screens and a refined customer invoice view, with messaging provider validation pending.

- [Complete GO browsing and clearer gift-card terms](docs/releases/go-giftcard-2026-11-11.md): later category products load, and gift-card restrictions appear before checkout.

- [Accurate category update dates in sitemaps](docs/releases/category-sitemap-lastmod-2026-11-17.md): category edits can advance sitemap dates without changing customer-facing pages or product URLs.

- [Repair intake clarity](docs/releases/repair-intake-2.15.0.md): customer lookup, clearer intake and estimates, branch-specific notices, and a staged final-invoice path.

- [Desk calendars and choice menus](docs/releases/desk-controls-1.6.1.md): selectable Persian dates and consistent searchable menus, tested locally and awaiting deployment.
- [Shipping commissioning preparation](docs/releases/unbox-commissioning-1.2.0.md): clearer readiness, opt-in dispatch and tested tracking behavior, with live activation still pending.

- [Measured wrist preview pilot](docs/releases/wrist-studio-2.0.2.md): the selected watch image, explicit scale calibration and a limited live rollout with device-testing limits.

- [Exact-watch wrist preview preparation](docs/releases/wrist-studio-2.0.8-preparation.md): bounded image preparation, an optional wrist-size estimate and local interface checks, with catalogue approval and deployment still pending.

- [Branch management dashboard release](docs/releases/branch-desk-1.3.1.md): full-range sales charts, customer tiers, repairs, recorded costs and reviewed messaging, with live scope and interface checks.

- [Repair marketplace queue clarity](docs/releases/repair-marketplace-counts-2.14.8.md): consistent waiting counts and a clear distinction between review decisions and listing status.

- [Evidence-based operator feedback labels](docs/operator-feedback-labels.md): clearer customer-state labels, transparent reasons and responsive review in both themes.

- [Isolated customer panel preview](docs/customer-panel-preview.md): separate staging, service-specific feedback and guided tours tested with generated records.

- [Storefront performance and update notes](docs/update-notes.md): bounded anonymous caching, a scoped bulk-editor latency fix, and staged maintenance with checkout smoke checks.

- [Branch showroom counts and manager club view](docs/desk-showroom-count.md): daily physical checks with a branch-scoped customer history.
- [Branch-specific showroom totals](docs/desk-showroom-count.md): separate model and unit counts, with one-action brand confirmation for manager review.

- [Reversible supplier-feed controls](docs/supplier-feed-controls.md): shared pause guards and verified catalog availability updates.

- [Brand directory usability and shared themes](docs/brand-directory-ux.md): visible search, accessible refinements and readable logo-led cards across mobile/desktop.

- **Problem:** production WooCommerce systems often need urgent fixes and long-term safeguards across performance, checkout, admin operations, REST traffic, storage, and diagnostic tooling without introducing large plugin dependencies.
- **Solution:** a private MU-plugin collection of small, reversible, source-controlled modules that can be deployed independently and grouped by operational risk.
- **Engineering focus:** request classification, cache boundaries, bounded cleanup, admin-only workflows, API pressure control, SEO/schema safety, archive pagination stability, checkout/payment boundaries, rollback-aware operations, and low-overhead diagnostics.
- **Public scope:** architecture, module taxonomy, operational boundaries, update notes, and sanitized snippets.

## Business Context

MU plugins are useful when a commerce site needs guaranteed boot-time behavior, emergency mitigations, or operational features that should not depend on normal plugin activation state. The private collection is used as an infrastructure layer rather than a single monolithic application.

The work is organized around several production concerns:

1. Protect high-pressure request paths such as cart, checkout, search, REST, and AJAX.
2. Reduce shared-host CPU/DB pressure with scoped guards and lightweight cache patterns.
3. Keep admin workflows responsive by limiting heavy background tasks and dashboard noise.
4. Provide operations tools for product exports, order repair, stock workflows, and admin-only payment handling.
5. Add diagnostic tools that help identify slow requests, storage growth, and runtime issues.
6. Improve frontend commerce workflows through isolated UI modules.
7. Repair public metadata/schema output without exposing production SEO rules or store data.
8. Keep archive pagination, infinite-scroll behavior, and externalized frontend assets safe under real catalog browsing.
9. Keep each module small enough to disable, rollback, or split into a dedicated private repo.

## What This Demonstrates

- [Marketplace seller registration UX](docs/marketplace-seller-registration.md) with clear Persian guidance, explicit service consent and responsive theme validation.

- [Consistent loyalty earning](docs/club-earning-policy.md) with safe historical review and accessible checkout choices.

- [Loyalty scheduler recovery](docs/loyalty-scheduler-recovery.md) with explicit channel-rate semantics, idempotent replay and a monitored server-side runner.

- [Country-gate browser passes](docs/country-gate-browser-pass.md) for durable public viewing from trusted overseas devices without granting account or administration access.

- [Currency and delivery pricing](docs/currency-delivery-pricing.md) with server-calculated quotes and consistent cart behavior.

- [Tier-aware loyalty notifications](docs/club-notification-sms.md) with accurate reward values, configurable delivery and duplicate protection.

- Date-consistent personnel accounts with shared financial rules, individual payment evidence and auditable expense entry.

- Evidence-based competitor analysis with shared dashboard and messaging calculations, explicit uncertainty, source-quality visibility, and [cautious grouped stock-change review](docs/releases/manage-small-brand-activity-1.12.7.md).

- Small reversible modules for production WordPress/WooCommerce systems.
- Performance and operations work around cache boundaries, REST pressure, query safety, queues, transients, and admin workflows.
- API and request-boundary thinking without publishing live guard rules.
- SEO/schema repair, asset-delivery, and archive-pagination patterns that improve public surfaces while keeping implementation private.
- Operational tooling for exports, admin-only order workflows, storage audits, and diagnostics.
- Frontend UX improvements delivered as isolated MU modules where boot-time availability matters.
- Public-safe grouping of many private MU-plugin modules into one reviewer-friendly showcase.
- Clear distinction between portfolio proof and production code.
- Byte-verifiable source provenance for customer-facing authentication and account-panel modules before security refactoring begins.

## Architecture Overview

The private source is managed as a production MU-plugin umbrella with split private repos for selected modules:

- **Performance guards:** reduce load from expensive archives, REST endpoints, frontend assets, background queues, pagination edges, and transient storms.
- **API/request controls:** classify request types and apply different behavior to REST, AJAX, checkout, cart, crawler, and admin traffic.
- **Admin operations:** support export, order repair, status recovery, payment back-office workflows, and controlled maintenance actions.
- **SEO/schema safety:** keep product/category metadata, JSON-LD output, ItemList structures, favicon behavior, and LCP hints consistent without exposing live SEO rules.
- **Diagnostics:** capture low-overhead performance/storage/runtime signals for investigation while keeping logs private.
- **Frontend modules:** improve search overlays, offcanvas cart, product discovery, infinite-scroll behavior, watch finder flows, mobile UI, and product cards.
- **Safety wrappers:** use capability checks, nonces, small batches, and feature flags so changes can be rolled out or disabled with limited blast radius.

See `docs/architecture-notes.md` for the detailed reviewer walkthrough.
- [Catalog image batching](docs/catalog-image-batching.md) — rejecting failed cutouts before export, preserving reusable templates, and distinguishing queue tests from visual acceptance.
- [Cache boundary](docs/cache-boundary.md) — keeping account pages out of a full-page cache, and why the dangerous failure was an outage rather than a leak
- [Loyalty storefront](docs/loyalty-storefront.md) — putting a points and wallet programme on a shop that is already selling, and the failures that only appear once real money is involved

## Key Engineering Decisions

- **Umbrella showcase:** one public overview is clearer than one public repo per archived MU file.
- **Small modules:** operational changes stay narrow, reversible, and easier to audit.
- **Fail safe:** public examples discuss request classes and boundaries, not exact production controls.
- **Bounded work:** cleanup/export/scan tasks are chunked to avoid long-running web requests.
- **Admin-only operations:** back-office features are separated from public checkout surfaces.
- **Private source remains authoritative:** public docs explain outcomes and architecture only.

## Tech Stack

- WordPress MU-plugin architecture
- WooCommerce operations and performance
- PHP
- Optional JavaScript/CSS companions
- WordPress REST/AJAX hooks
- WP-Cron and admin-post workflows
- Production diagnostics and admin tooling patterns

## Privacy Boundary

Public files describe the architecture and engineering approach only. Production source, logs, exact guard rules, customer/order data, payment workflow details, file paths, defensive internals, and site-specific configuration remain private.

Read the full boundary in `docs/privacy-boundary.md`.

## Reviewer Path

- Start with this README for the operating model and module categories.
- Read `docs/architecture-notes.md` for workflow and engineering decisions.
- Read `docs/privacy-boundary.md` for what is intentionally excluded.
- Check `docs/update-notes.md` for public-facing change history.
- Review `samples/README.md` for the Phase 3 sanitized sample plan.

## Repository Structure

- `docs/architecture-notes.md` — architecture, workflow, and engineering decisions.
- `docs/privacy-boundary.md` — what is public versus private.
- `docs/update-notes.md` — public update log.
- `samples/README.md` — sanitized sample-code overview.
- `samples/php/` — short public-safe PHP snippets for request classification, bounded cleanup, and admin action policy.

## Phase Status

- **Phase 1:** showcase skeleton, privacy boundary, and reviewer path.
- **Phase 2:** employer-friendly module taxonomy, architecture notes, and risk boundaries.
- **Phase 3:** sanitized snippets for request classification, bounded maintenance, and admin action safety.

## Links

- Portfolio: <https://amiraliyaghouti.com>
- GitHub profile: <https://github.com/shiny-a2>
- Private source umbrella: `shiny-a2/mu-plugins` (not public)

## Latest update

[October 30, 2026 release notes](docs/releases/2026-10-30.md).

[Bulk-editor compatibility update — October 31, 2026](docs/releases/2026-10-31-bulk-editor.md).

Latest repair update: [assigned marketplace access and reliable upload retries](docs/releases/repair-marketplace-scope-2026-11-05.md).

[Order correction wallet refunds](docs/releases/order-exchange-wallet-1.8.0.md) covers the new payout option for exchange differences.
