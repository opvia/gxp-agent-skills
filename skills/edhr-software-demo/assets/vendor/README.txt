eDHR software demo  |  Seal  |  Exercise 1

These fictional records describe a contract manufacturer working for two customers.
Map the five CSV files into a test environment. Show where you need another system,
a manual step or a custom report. Use the same setup for both customers.

devices.csv lists one row per serial. Each device has one connector at a time.
events.csv gives the connector history in sequence within each serial. Removed
connectors no longer count as installed. All rework happened before shipment.
shipments.csv lists one row per shipped serial. Several serials can ship together.
nonconformances.csv and actions.csv link issues to corrective actions by ID.
The issue status and the status of a shared action can differ.
Give the internal reviewer access to both clients. North may see only North data.

During the demo the reviewer will name a lot (CL-041 or CL-014).

1. Which serials still contain the chosen connector lot? Separate shipped units, held units and stock. Show the shipment IDs.

2. Which serials once used the lot but no longer do? Show the original installation, removal and replacement in sequence.

3. Open each linked nonconformance and follow it to the corrective and preventive action (CAPA). Show open holds separately from completed rework.

4. Repeat the current trace as North. Show only North’s units and shipments. Check the exported records for any West data.

This exercise compares software. It does not determine recall scope or release decisions.
