---
description: "Inspect six manual tests and a simulated defect report for a filtered export."
---

# Software Testing

**Independent writing sample · Test design**

## Test a filtered CSV export

**Scope** · Fictional Visit Desk release. These are designed tests. The defect below is simulated.

**Fixture** · In a test workspace, create 38 completed June visits with IDs 0001–0038, one cancelled June visit and one completed visit on 1 July. Include a record on each June boundary. Use 25 rows per page. Give the lead export access and the viewer read access only.

| ID | Action | Expected result |
| --- | --- | --- |
| T01 | As lead, filter June by Completed. Export from page 2. | IDs 0001–0038 each appear once. The file has one header. |
| T02 | Check the boundary dates in T01. | Both June boundaries appear. The July visit and cancelled visit are absent. |
| T03 | Choose a month with no visits. | The total is zero. Export is disabled and no file is created. |
| T04 | As viewer, open the same list. | Export is disabled. The explanation identifies the missing permission. |
| T05 | Set a visit note to `Київ, центр`. Import the CSV as UTF-8. | The full note occupies one cell. Adjacent columns remain aligned. |
| T06 | Open confirmation and choose Cancel. | No file downloads. The list and filters remain unchanged. |

## Sample defect · Export contains only the visible page

**Environment** · Simulated desktop build, lead account, fixture above.

**Steps**

1. Filter the list to completed visits in June 2026.
2. Stay on page 1. Check that the total is 38.
3. Select **Export CSV** and confirm 38 visits.
4. Count the data rows in the downloaded file.

**Expected** · 38 distinct visit IDs.

**Simulated result** · 25 IDs. The remaining 13 do not appear.

**Impact** · A team lead could submit an incomplete monthly report without seeing a warning.

**Retest** · Repeat from both pages and with 10 rows per page. Compare the sets of IDs, since the same row count can hide duplicates.

[Trace the tests to acceptance criteria](functional-documentation.md)

---

[All work samples](../portfolio.md)
