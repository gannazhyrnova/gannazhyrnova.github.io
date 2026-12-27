---
hide:
  - toc
---

# Technical Editing & Proofreading

A reader following a procedure needs to know what to do, what the software will do next, and how to tell whether the task worked. These eight examples show how I edit for those questions, from a single sentence to the structure of a help topic.

The first example uses wording from a Git documentation draft. The other examples are editing exercises created for this portfolio. The CRM examples use Visit Desk, a fictional product.

[See my merged Rocky Linux edits](../open-source.md)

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

[View Rocky Linux contributions](../open-source.md){ .portfolio-button }
[Back to portfolio](../portfolio.md){ .portfolio-button .outline-button }
