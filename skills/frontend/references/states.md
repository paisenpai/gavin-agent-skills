# Make state transitions recoverable

Write transitions around user intent. For an address editor, use one submission phase such as editing, saving, rejected or saved. Derive disabled and progress indicators from that phase. Store the draft separately from the last confirmed value. For React compare [state structure guidance](https://react.dev/learn/choosing-the-state-structure).

- Associate persistent labels, format hints and inline errors programmatically. Choose input modes that preserve leading zeros. Validate once enough input is present. On failed submit, focus an error summary with field links or the first invalid field. Announce status once without interrupting typing.
- While saving, prevent repeat activation. Keep the draft visible. On timeout after a possible commit, reconcile with the server before replaying. On conflict offer review of newer values. On success show what changed near the action.
- For a search page, distinguish initial loading, refreshing existing results, first use, zero matches, permission denial and failed refresh. Offer create, reset filters, request access or retry only where applicable. Mark stale results and ignore responses for older query generations.
- Use a brief highlight to locate an updated row. Avoid moving a control under a pointer. Under prefers-reduced-motion replace travel and looping loaders with static status text. Ensure completion works without an animation-end event.

Exercise rapid edits, out-of-order responses, keyboard submission, slow connections and recovery after navigating away.
