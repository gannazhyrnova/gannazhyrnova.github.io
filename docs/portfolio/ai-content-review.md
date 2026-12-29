---
description: "See how I check an AI-generated support answer against product rules, correct unsupported instructions and define release checks."
---

# AI Content Review & Validation

**Independent sample · Support assistant**

A customer asks, “I sent an invitation to the wrong address. Can I change it?” This exercise uses a fictional workspace app and a simulated AI response. The product rules below are the reference for the review.

## Product rules

- **R1.** Workspace owners can cancel pending invitations under **People → Invitations**. Only owners can send a new invitation.
- **R2.** The recipient address is read-only. Cancellation invalidates the original link and sends no notification.
- **R3.** After acceptance, the invitation leaves the pending list. The owner must review the member’s access under **People → Members**.

## Draft answer

> Anyone on your team can open Settings, edit the email address and click Resend. The old link expires in 24 hours, and the original recipient gets a cancellation email.

## Claim review

| Claim | Evidence | Editorial decision |
| --- | --- | --- |
| Any teammate can fix it | R1 limits the action to owners. | Identify the required role and tell other readers whom to contact. |
| Edit the address in Settings | R1 and R2 specify a different path and a read-only address. | Replace the invented controls with cancellation and a new invitation. |
| Wait 24 hours | R2 ties invalidation to cancellation. No expiry period is given. | Remove the time estimate. Waiting could leave the invitation active. |
| A cancellation email goes out | R2 says no message is sent. | State what the recipient can expect. |
| The same steps always apply | R3 describes a separate state. | Check acceptance before recommending a fix. |

## Revised answer

If you’re not a workspace owner, contact the owner right away. Tell them which address received the invitation.

If you own the workspace, open **People → Invitations** and look for the incorrect address.

- **The invitation is pending.** Cancel it. The original link stops working and the recipient won’t receive a cancellation email. Send a new invitation to the correct address.
- **The invitation is missing.** Check **People → Members**. If the unintended recipient has joined, review their access immediately. Sending another invitation won’t change an existing member’s access.

## Release decision

**Hold for product verification.** The revised answer matches the supplied rules. Before publishing, I would test cancellation with a pending invitation, check what a non-owner sees and repeat the task after acceptance. I would also ask support what to do if the address appears in neither list.

[Explore my research on AI and technical writing](../articles.md) · [Discuss a review project](../contact.md)
