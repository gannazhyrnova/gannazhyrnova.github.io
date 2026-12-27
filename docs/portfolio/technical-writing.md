---
description: "Compare bilingual guides for dental teams and read three excerpts from food formulation manuals."
---

# Technical Writing

My work includes bilingual online help for dental teams and three user guide excerpts for food formulation software. The final sample shows how I would document a CSV export in a fictional CRM.

## Dental Space One

**Commercial project · Bilingual documentation**

Dental Space One is a software platform designed to
support collaboration between dental laboratories
and dental professionals.

I developed user documentation in English and Ukrainian
to help users navigate the application and complete
their daily tasks.

### Project overview

| Category | Details |
|---|---|
| Industry | Dental Technology |
| Documentation type | Online User Guide |
| Target audience | Dental laboratory staff and dentists |
| Languages | English and Ukrainian |
| My role | Technical Writer |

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

**Commercial project · Web and mobile documentation**

I wrote multilingual guides for field representatives and managers. The guides covered scheduling visits, checking progress against a cycle plan and reading reports. The following example uses a fictional application and data.

## Visit Desk · CRM writing sample

I created this example for a fictional CRM to show how a team lead can catch an incomplete export before sending a monthly report.

### Export completed visits for a monthly review

Your manager needs a list of completed visits for June. The list spans several pages.

**Before you start** · You need permission to export visits. Dates use your workspace time zone.

1. Open **Visits** and select **Clear filters**.
2. Set **Visit date** from **1 June 2026** through **30 June 2026**.
3. Select **Status → Completed**, then **Apply**.
4. Check the total above the list. If it says **38 results**, expect 38 records in the file, even if the first page shows only 25.
5. Select **Export CSV**. Confirm the number of visits and select **Download**.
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
