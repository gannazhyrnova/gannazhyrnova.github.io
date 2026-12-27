---
description: "Explore bilingual dental guides, food formulation manuals and a case study on documenting Proxima CRM."
---

# Technical Writing

[Dental Space One](#dental-space-one) · [Food formulation guides](#food-formulation-software) · [Proxima CRM case study](#proxima-crm) · [Visit Desk sample](#visit-desk-crm-writing-sample)

## Dental Space One

**Commercial project · Bilingual documentation**

I wrote the English and Ukrainian guides for Dental Space One, a platform that dentists and dental laboratories use to work together on orders.

### Documentation samples

Explore the same procedure in both languages to compare
terminology, structure, and instructional content.

**Creating an order**

[English version](https://docs.dentalspaceone.com/en/reference/01-addorder/){ .portfolio-button }
[Ukrainian version](https://docs.dentalspaceone.com/uk/reference/01-addorder/){ .portfolio-button .outline-button }

### Complete documentation

[English user guide](https://docs.dentalspaceone.com/en/reference/160-start/?role=lab){ .portfolio-button }
[Ukrainian user guide](https://docs.dentalspaceone.com/uk/reference/160-start/?role=lab){ .portfolio-button .outline-button }

---

## Food formulation software

**My role** · Technical writer for an enterprise food formulation application.

I wrote these English user guides for product developers and formulation specialists. Each excerpt addresses a decision that affects a recipe or its nutritional evaluation.

### Convert Quantity

**When a batch size changes, which ingredients should change with it?**

A formulator can adjust every ingredient or change the quantity of just one. I put the prerequisites first, then separated the two procedures so readers can go straight to the one that fits their recipe.

[Read Convert Quantity · PDF, 8 pages](https://drive.google.com/file/d/16jPTw4v8lQ546PhdqKFuwPr5oky3NmWN/view?usp=sharing){ .portfolio-button }

### Design by Intent (DBI)

**Which nutrients should the team track as the recipe changes?**

I show readers how to add nutrients to the **Targets and Limits** panel, revise their target values and remove nutrients they no longer need to monitor. The guide covers both initial setup and later adjustments.

[Read Design by Intent · PDF, 6 pages](https://drive.google.com/file/d/1QxXj-_DY7VlQx2PLknVANnJEWFHnNiC6/view?usp=sharing){ .portfolio-button }

### Nutri-Score

**How do scoring rules become a result for a particular product?**

This guide connects two parts of the workflow. I explain how to define the scoring rules and then show how to apply them to a product in the **Regulatory Calculation** tool.

[Read Nutri-Score · PDF, 11 pages](https://drive.google.com/file/d/1Y1ShDe5GmJhniYQ5JtcOnUTNLIoSjk-6/view?usp=sharing){ .portfolio-button }

---

## Proxima CRM

**Commercial project · Case study**

Technical Writer at Proxima Research · May 2025 – September 2026

### Documenting a visit from planning to reporting

Proxima CRM helps pharmaceutical field teams plan visits and track their work. I wrote multilingual guides for the web and mobile applications. My documentation covered visit scheduling, cycle plans and reporting.

### Two readers, two questions

A field representative planning the week needs to know which visits to schedule. A manager reviewing the same work needs to understand how much of the cycle plan the team has completed. A visit can be on the calendar without having taken place. That distinction matters when someone reads a progress report.

| Reader’s question | What I documented |
| --- | --- |
| Which visits do I need to make this cycle? | How to read the cycle plan and check progress against it. |
| When will I make a particular visit? | How to schedule a visit and review the schedule. |
| How much work has the team completed? | How to use reports to compare completed visits with the plan. |

### Writing and reviewing multilingual guides

A useful starting point for a procedure is the screen the reader has open. For a scheduling task, that means identifying the visit and its date. For a reporting task, it means establishing the reporting period and what the figures represent.

When reviewing a multilingual procedure, I check the action against the interface for that platform and language. I also check the expected result. For example, a scheduling procedure should end with a visit on the schedule. A reader should never have to infer that the visit counts as completed.

### Editorial takeaway

The most useful distinction in this workflow is between a plan, a scheduled action and a recorded result. I use those terms deliberately so that readers know what they can conclude from each screen.

This case study summarizes my work without reproducing internal guides, screenshots or customer data.

---

## Visit Desk · CRM writing sample

**Independent sample · Fictional CRM**

Visit Desk is a fictional product. This exercise shows how a team lead can catch an incomplete export before sending a monthly report.

### Export completed visits for a monthly review

Your manager needs a list of completed visits for June. The list spans several pages.

**Before you start** · You need permission to export visits. Dates use your workspace time zone.

1. Open **Visits** and select **Clear filters**.
2. Set **Visit date** from **1 June 2026** through **30 June 2026**.
3. Select **Status → Completed**, then **Apply**.
4. Check the total above the list. If it says **38 results**, expect 38 records in the file, even if the first page shows only 25.
5. Select **Export CSV**. If the count matches the list total, select **Download**. Otherwise, cancel and check the filters.
6. Open the downloaded file in a spreadsheet. Choose UTF-8 if prompted and import **Visit ID** as text to preserve leading zeros.

**Check your export.** The file should contain 38 data rows plus the header for this example. Check that all dates fall in June and every status is Completed.

#### If you cannot export

| What you see | What to do |
| --- | --- |
| No matching visits | Clear the status filter first. If visits appear, check whether the team has marked them complete. |
| Results appear but Export CSV is unavailable | Ask your workspace administrator to check your export permission. |
| The confirmation count looks wrong | Cancel the download. Check the date range and any remaining team filters. |

[Feature requirements](functional-documentation.md) · [Test cases](software-testing.md) · [Release notes](release-notes.md)

---

[All work samples](../portfolio.md)
