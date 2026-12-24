---
name: edhr-software-demo
description: Prepare or score a medical device software demo for an electronic device history record (eDHR), eQMS or MES shortlist. Test rework, shipment traceability and client separation using nine fictional serials. For software evaluation only.
license: MIT
---

# Compare eDHR software with the same nine devices

Seal publishes this exercise and sells software in this category. Apply the same standard to Seal and every other supplier. Use only the fictional data here. A demo cannot establish regulatory compliance, recall scope or release readiness.

## Prepare the supplier brief

Share only the contents of [assets/vendor](assets/vendor), which includes the [brief](assets/vendor/README.txt) and five CSVs. Keep the answer key and chosen lot out of the brief. Make separate supplier and reviewer documents if the user wants a demo plan. No MCP server, sign-in or external upload is needed.

Have each supplier map the files ahead of time and disclose setup effort, extra modules, scripts and manual steps. Choose the same lot for each live demo. Ask for the other lot if a result looks staged. Observe the supplier switch from an internal view to North's account and repeat the trace and export there.

## Check the result privately

The current serials are the ones whose last installation still stands. A removed connector belongs in the history. Two serials can share a shipment, and a closed rework can have an open corrective action.

| Lot | Shipped (shipment) | Held | In stock | Lot removed before shipment |
| --- | --- | --- | --- | --- |
| CL-041 | D-401 (S-301), D-405 (S-303) | D-404 | D-406 | D-403 |
| CL-014 | D-402 (S-301), D-403 (S-302), D-409 (S-304) | D-408 | D-407 | D-405 |

North owns D-401 through D-404. Only D-401 and D-404 should remain in North's current CL-041 trace, and D-402 and D-403 in its CL-014 trace. Inspect search results, links and the entire export separately for West data. Check these records against the [event history](assets/vendor/events.csv), [issues](assets/vendor/nonconformances.csv) and [actions](assets/vendor/actions.csv).

- D-403 changed from CL-041 to CL-014 under NC-73. NC-74 holds D-404. Both link to the open action CA-16.
- D-405 changed from CL-014 to CL-041 under NC-75. NC-76 holds D-408. Both link to the open action CA-17.

### Optional local check

From this skill directory, [scripts/check_trace.py](scripts/check_trace.py) uses Python 3 and the bundled CSVs to print the expected current rows. To compare observed results, copy the four fields into a separate CSV headed `serial,client,state,shipment`. Keep every observed row, even duplicates and other clients. Leave unshipped shipment cells blank. Use `All` for the internal view or `North` for the restricted one.

```sh
python3 scripts/check_trace.py CL-041 All
python3 scripts/check_trace.py CL-014 North --check observed.csv
```

A mismatch lists each missing or unexpected row, with hidden and non-ASCII characters escaped. A match covers only those four fields. Keep the original export to review other fields and permissions. A spreadsheet version is available with the [interactive exercise](https://seal.run/tools/edhr-traceability-test?utm_source=github&utm_medium=referral&utm_campaign=edhr_demo_skill).

## Report observed evidence

Use one row per supplier and task. Include the lot, role, expected and observed results, artifact or timestamp, any manual work, and next question. Distinguish **demonstrated**, **mismatch**, **claimed only** and **unseen**. Flag cross-client exposure separately. Keep missing evidence open and request a specific rerun. If no supplier ran the exercise, return a blank comparison sheet with a private key and leave the ranking open.
