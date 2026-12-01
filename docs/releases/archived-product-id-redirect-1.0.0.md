# Archived product ID redirect 1.0.0

The public ID URL for an archived product now forwards visitors directly to the canonical product page. Visitors following an older bookmark reach the current listing in one step, while the homepage and other product URLs continue to resolve normally.

Anonymous GET and HEAD requests verified the permanent redirect. The canonical page returned a successful response and retained its search metadata and media. The release includes a rollback path and leaves the existing permalink redirect in place.
