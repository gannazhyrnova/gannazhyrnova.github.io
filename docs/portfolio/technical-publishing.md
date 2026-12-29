---
description: "Read a sample peer review of a technical book chapter, including a worked example, an author query and a publication recommendation."
---

# Technical Publishing & Peer Review

**Independent sample · Technical book chapter**

This mock review uses an original excerpt from a fictional handbook for junior data analysts. The editor asked whether a beginner could reproduce the result and explain why the total changed.

## Chapter 4 · Counting orders

> Join the Orders and Items tables on the order ID. Count the rows in the result to find the number of orders placed today. The sample data contains three orders.

## Review for the editor

**Recommendation · Revise before publication.** The example counts line items as orders. A reader can follow every instruction correctly and still report the wrong total. The chapter needs a smaller worked example before the first exercise.

### Reproducing the problem

The Orders table contains orders A and B, both placed today. Order A contains two items and order B contains one. An inner join on the order ID produces these rows.

| Order ID | Item |
| --- | --- |
| A | Notebook |
| A | Pen |
| B | Folder |

There are three rows and two orders. Counting distinct order IDs in this result works for the example, but an inner join would also remove orders that have no matching items.

### Comments for the author

| Priority | Location | Requested revision |
| --- | --- | --- |
| Required | First paragraph | Define what one row represents in each table before introducing the join. |
| Required | Worked example | Show how to count orders directly in Orders. Reserve the join for questions about items. |
| Author query | Exercise 4.2 | Should an order with no items count? State the business rule in the exercise and apply it in the answer key. |
| Copyedit | Throughout | Use “order ID” in prose and preserve the exact column name in code. |

## Suggested replacement passage

To count today’s orders, start with the Orders table. Each row represents one order. Filter by today’s order date and count the remaining rows. You should see two orders, A and B.

Now join those orders to Items on the order ID. Order A appears twice because it contains a notebook and a pen. Order B appears once. The result has three rows because each row now describes a line item.

**Check your understanding.** Add a second item to order B. How many orders and how many joined rows do you expect?

**Answer.** The order count stays at two. The join now returns four rows.

## Before sign-off

Run the revised exercise with an order that has no items. Compare the result with the author’s rule, then update the figure caption, worked example and answer key together.

[See a proofreading pass](technical-editing.md#final-proof-check) · [Discuss a manuscript](../contact.md)
