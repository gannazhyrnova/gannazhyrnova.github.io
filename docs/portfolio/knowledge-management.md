---
description: "See how a help center routes three different support questions about CSV exports."
---

# Knowledge Management

**Independent sample · Help center design**

## Organize help for visit exports

Three people search for “CSV”. A team lead needs a report, an administrator needs to grant access, and a support agent needs to investigate missing rows. I give each task a distinct entry point.

| Reader’s question | Destination | Suggested search terms |
| --- | --- | --- |
| How do I download June visits? | [Export filtered visits](technical-writing.md#export-completed-visits-for-a-monthly-review) | download, spreadsheet, monthly report |
| Why is Export CSV unavailable? | Check export access, below | disabled, grayed out, permissions |
| Why did I get only 25 rows? | Check missing records, below | first page, incomplete, missing visits |

### Check export access

1. Check whether any visits match the filters. If the list is empty, clear one filter at a time.
2. If visits appear, ask the administrator to check export permission for the affected workspace.
3. If the user has permission, collect the workspace name, time of the attempt and exact message for support. Leave customer records out of the ticket.

### Check missing records

Compare the confirmation total with the number of data rows. Exclude the header. If the file ends at exactly one page, repeat the check with a different page size. Send support the two counts and page sizes.

### Maintain the collection

| Change | Owner to consult | Content to review |
| --- | --- | --- |
| Export behavior changes | Product owner | Procedure, release note, lesson |
| Role permissions change | Workspace administrator | Access article and UI message |
| New report of missing rows | Support lead | Troubleshooting and test cases |

Keep the full procedure in one article. Link to it from training and troubleshooting. After a release, review searches with no results and tickets reopened after readers used the article. Those are signals to investigate, not proof that a page failed.

---

[All work samples](../portfolio.md)
