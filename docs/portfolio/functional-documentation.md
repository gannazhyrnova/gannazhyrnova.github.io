---
description: "Trace a user story through business rules, acceptance criteria and test cases."
---

# Business & Functional Documentation

**Independent sample · Feature specification**

## Visit Desk · Export filtered visits

**User story** · As a team lead, I want to export all visits that match my filters so that I can prepare a monthly report without combining individual pages.

**Scope** · One UTF-8 CSV for the current workspace. Scheduled reports, custom columns and exports across workspaces are out of scope.

### Rules

- Use the same access restrictions and filters as the list. Interpret both date boundaries in the workspace time zone.
- Show the total number of matching visits before the user confirms. Pagination must not limit the export.
- Include one header row. Write one row per visit with Visit ID, Visit date, Status and Note. Preserve ID text and quote fields containing commas.
- Keep the list filters unchanged after cancellation or download.

### Acceptance criteria

| ID | Given | When | Then | Tests |
| --- | --- | --- | --- | --- |
| AC1 | 38 matches over two pages | The lead exports from either page | All 38 matching IDs appear once | T01, T02 |
| AC2 | No matches | The list refreshes | Export is unavailable | T03 |
| AC3 | A viewer lacks permission | The viewer opens the list | Export is disabled with an explanation | T04 |
| AC4 | A note contains Ukrainian text and a comma | The lead imports the file as UTF-8 | The note stays in one field | T05 |
| AC5 | Confirmation is open | The lead cancels | No file is created and filters persist | T06 |

### Decision still needed

What if the result set changes between confirmation and download? I would ask the product owner whether to use a snapshot or ask the user to confirm the new count. I would add a concurrency test once that decision is recorded.

[Read the tests](software-testing.md) · [Read the user guide](technical-writing.md#export-completed-visits-for-a-monthly-review)

---

[All work samples](../portfolio.md)
