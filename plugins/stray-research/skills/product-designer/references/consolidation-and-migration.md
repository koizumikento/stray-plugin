# Consolidation and switching

Use the relevant path for a redesign, import or retirement decision. Keep implementation and destructive operations outside this design.

1. Map each existing job to its users, entry points, authoritative records, identities, lifecycle, permissions, downstream consumers and observed usage. Include exports, integrations and historical references. Similar labels alone are weak evidence of duplication.
2. Choose separately whether to share navigation, actions, reads or storage. A common inbox can retain distinct approval histories. Merge records only when identity, meaning, authority, retention and lifecycle can be reconciled. Preserve the narrowest applicable visibility for combined views and derivatives.
3. For switching products, inventory source versions, access to the original app, official export paths and representative samples. Distinguish a discoverable file, readable values, reproduced appearance, editable structure and full round-trip behavior. For example, a flattened page preserves appearance but may lose editable fields.
4. For each source map destination keys, transforms, collisions, missing values, unsupported features and user-visible loss. Define duplicate handling, version order, replay safety, concurrent writes and how exceptions will be reconciled. Keep reversible cutover steps bounded by retention and permission requirements.
5. Define acceptance from actual user tasks. Compare counts, identities, relationships, historical access, totals and representative content. Check cross-role denials, repeat import, interrupted migration and recovery. Explain why any mismatch is expected.
6. Specify when to switch readers and writers, update links and retire obsolete records, tables, routes and exports. Require verified destination and consumer coverage, reconciled exceptions, recovery evidence and authorized disposition. Name the rollback trigger and owner. Report what remains unknown without claiming a migration ran.
