---
description: "Review a corrected page proof, eight short edits and a full support article with editorial notes."
hide:
  - toc
---

# Technical Editing & Proofreading

A reader following a procedure needs to know what to do, what the software will do next, and how to tell whether the task worked. Eight short examples and a [full editing exercise](#editing-a-support-article) show how I approach those questions.

The first numbered example uses wording from a Git documentation draft. The other examples are editing exercises created for this portfolio. The CRM examples use Visit Desk, a fictional product.

[See my merged Rocky Linux edits](../open-source.md)

## Final proof check

**Independent sample · Final check before publication**

The layout editor has supplied a page proof and a style sheet. The approved interface label is **Save draft**. Figure 4 shows the saved draft. The recovery procedure starts on page 18.

**Page proof**

> Select Save Draft to save you’re changes. The draft appears in in the sidebar (see Figure 3). If the draft is missing, follow the steps on page 81.

**Corrected proof**

> Select **Save draft** to save your changes. The draft appears in the sidebar (see Figure 4). If the draft is missing, follow the steps on page 18.

| Correction | Check |
| --- | --- |
| Save Draft → **Save draft** | Match the button’s capitalization and apply the style for controls. |
| you’re → your | Use the possessive before “changes.” |
| in in → in | Remove the duplicate word. |
| Figure 3 → Figure 4 | Match the reference to the correct illustration. |
| 81 → 18 | Verify the page number against the recovery procedure. |

**Handoff to layout.** Recheck the two references after pagination. If the text moves, update the page number before exporting the final PDF.

[See a full chapter review](technical-publishing.md) · [Discuss a proofreading project](../contact.md)

## 1. Eliminating redundancy

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p>Every time the user successfully executes the <code>git commit</code> command, Git internally generates an ID as an identifier.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<p>Git assigns a unique ID to each commit.</p>
</div>

</div>

<div class="editorial-note" markdown>

**Editorial rationale**

“ID” already means “identifier.” I also removed the command sequence because this sentence introduces a concept. In a procedure about creating a commit, I would keep the command in the action step.

</div>

## 2. Using active voice

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p>After the report is submitted, a confirmation email is sent to the team lead and the report is reviewed.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<p>After you submit the report, Visit Desk emails the team lead. The team lead then reviews the report.</p>
</div>

</div>

<div class="editorial-note" markdown>

**Editorial rationale**

The original leaves the reviewer unnamed. The revision distinguishes the automated notification from the task the team lead performs. Before publishing, I would confirm that assignment with the product owner.

</div>

## 3. Improving procedural instructions

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p>After choosing the month and completed visits under Visits, apply your filters and click Export CSV and then Download if the number in the dialog is correct.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<ol>
<li>Open <strong>Visits</strong> and select the reporting month.</li>
<li>Set <strong>Status</strong> to <strong>Completed</strong> and select <strong>Apply</strong>.</li>
<li>Note the total number of results across all pages.</li>
<li>Select <strong>Export CSV</strong>.</li>
<li>If the total in the dialog matches the result count, select <strong>Download</strong>. Otherwise, cancel and check the filters.</li>
</ol>
</div>

</div>

<div class="editorial-note" markdown>

**Editorial rationale**

I restructured a complex sentence into five sequential steps, highlighted interface elements, and clarified how users can verify the expected result before downloading the file. I also added instructions for handling discrepancies.

</div>

## 4. Simplifying a complex condition

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p>Unless the user has been granted permission to export visits, the Export CSV option will remain unavailable even in cases where the user has been granted permission to view visits.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<p>You can view visits without export permission. To use <strong>Export CSV</strong>, ask your workspace administrator for export access.</p>
</div>

</div>

<div class="editorial-note" markdown>

**Editorial rationale**

The reader can already see the visits. I start with that observation, explain the separate permission and name the person who can help.

</div>

## 5. Writing a useful error message

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p><strong>Operation unsuccessful</strong></p><p>The selected period is invalid. Please rectify the issue and try again.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<p><strong>Check the end date</strong></p><p>The end date must be on or after the start date.</p>
</div>

</div>

<div class="editorial-note" markdown>

**Editorial rationale**

This message appears when the end date precedes the start date. I named the field and used “on or after” so users know a one-day report is valid.

</div>

## 6. Keeping terminology consistent

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p>Open <strong>Tasks</strong> and select the assignment. Choose <strong>Edit</strong>, change the deadline and save the activity.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<p>Open <strong>Tasks</strong> and select the task. Choose <strong>Edit</strong>, update <strong>Due date</strong> and select <strong>Save</strong>.</p>
</div>

</div>

<div class="editorial-note" markdown>

**Editorial rationale**

The draft uses three names for one object. Repeating “task” keeps the reader oriented. I also matched the field and button names to the sample interface.

</div>

## 7. Restructuring a help topic

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p>You can use <code>git log</code> to check changes. The <code>--stat</code> option shows file statistics. To see a short list, use <code>--oneline</code>. The <code>-p</code> option shows patches. Add <code>-5</code> to limit the output to five commits. Run the command in your repository.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<p><strong>Find a recent commit</strong></p>
<p>In your repository, run <code>git log --oneline -5</code>. Each line shows an abbreviated commit ID and the commit subject.</p>
<p><strong>Inspect the latest commit</strong></p>
<ul>
<li>For a summary by file, run <code>git log -1 --stat</code>.</li>
<li>For the patch, run <code>git log -1 -p</code>.</li>
</ul>
</div>

</div>

<div class="editorial-note" markdown>

**Editorial rationale**

The original mixes a prerequisite, a task and a list of options. I moved the prerequisite to the first instruction and grouped the commands by what the reader wants to see. The headings also make the different result limits explicit.

</div>

## 8. Proofreading a release note

<div class="comparison-grid">

<div class="comparison-card before">
<span class="comparison-label">Before</span>
<p>The exported file contain all matching visits, including those on subsequent pages. If a visit note contains a comma the application now keep the note in one cell.</p>
</div>

<div class="comparison-card after">
<span class="comparison-label">After</span>
<p>The exported file contains all matching visits, including those on subsequent pages. If a visit note contains a comma, the application now keeps the note in one cell.</p>
</div>

</div>

<div class="editorial-note" markdown>

**Proofreading notes**

I corrected subject–verb agreement in “file contains” and “application keeps” and added a comma after the introductory clause. I kept the release note’s wording and scope intact.

</div>

---

## Editing a support article

**Independent sample · Visit Desk**

A team lead has downloaded a monthly report that looks incomplete. The draft mixes permissions, export scope and spreadsheet settings. My goal is to help the reader decide whether the file is safe to send.

### Original version

> **Information concerning the visit report**
>
> Visits can be downloaded by clicking the export option in the Visits area and then downloading the file. In some situations it might be necessary to contact your administrator if you are not able to export, although this may also be because there are no results. You can change the date range if necessary. It is important to note that leading zeros can sometimes be removed by the application that you are using to view the data.
>
> The number of results should be checked. For example, if there are 38 visits, you might only see 25. The file is expected to include the visits on other pages as well. You can cancel the operation if the numbers are different. The selected month and visit status are also important when preparing monthly reports, as the correct number of rows does not necessarily mean that the correct data has been downloaded.
>
> If you experience any difficulties, check your filters and try again. If the issue persists, contact support. You should not send any unnecessary customer information.

### Edited version

#### Check a visit report before sharing it

Open **Visits** and select the month and status your manager requested. Select **Apply** and note the total above the list. If the list shows 1–25 of 38, you should receive 38 visits.

1. Select **Export CSV**. Compare the total in the dialog with the total above the list.
2. If the counts differ, select **Cancel** and check the filters. If they match, select **Download**.
3. Import **Visit ID** as text to preserve leading zeros.
4. Count the data rows. Exclude the header. For 38 visits, expect 39 spreadsheet rows including the header.
5. Check the dates and statuses. If any visit falls outside the requested filters, hold the report.

#### If something goes wrong

- **Export CSV is unavailable.** Check for matching visits. If results appear, ask your administrator to check your export permission.
- **Rows are missing.** Repeat the export with the same filters. If the counts still differ, send support the expected count, actual count and page size. Leave out customer details.

### Editorial decisions

| Change | Reason |
| --- | --- |
| Separated the two totals | The first check happens before download. The second requires the file. |
| Replaced “the export option” with the button label | Readers can verify they are using the right control. |
| Moved spreadsheet settings to the import step | Readers need to preserve zeros before opening the data. |
| Split troubleshooting by symptom | The team lead can distinguish a permission issue from missing rows. |

[Review the related test cases](software-testing.md) · [View Rocky Linux contributions](../open-source.md) · [All work samples](../portfolio.md)
