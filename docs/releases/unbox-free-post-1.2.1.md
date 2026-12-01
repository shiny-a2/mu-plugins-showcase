# Unbox free-post boundary — 1.2.1

The store's free-post offer shares a shipping-method instance with paid express delivery. This update restricts automatic Unbox registration to orders carrying the explicit free-post marker and a zero shipping charge. Paid express orders using the same instance remain outside this rule.

The code is installed with automatic registration still disabled. Local contract checks passed, and the installed files were verified against the tagged private release. The first live shipment and activation await a valid destination postcode and carrier-write verification. No shipment or charge is claimed by this update.

The release can be reverted using the retained file backups; shipment records, once created, require carrier reconciliation rather than a blind retry.
