---
description: "Trace a Nextcloud share ID across two API operations in an interactive OpenAPI reference."
---

# API Documentation

**University project · TCLoc · Individual work**

## Nextcloud Files · Give a reviewer temporary access

A developer needs to share a draft with Maya and revoke that particular share after review. I paired the user guide with an OpenAPI 3.0.3 reference. The connection between the two operations is the **share ID**.

[Read the specification](https://github.com/gannazhyrnova/tcloc_indproject/blob/main/nextcloud-file-sharing-api.yaml) · [Open Swagger UI](https://gannazhyrnova.github.io/tcloc_indproject/api/) · [Read the project guide](https://github.com/gannazhyrnova/tcloc_indproject/wiki)

### 1. Create the share

The example uses a fictional host and user. Paths below are relative to the server URL in the specification. The example shows the form fields in decoded form.

| POST /shares | Value | Purpose |
| --- | --- | --- |
| `path` | `/Project Review/Review-draft.odt` | Select the draft. |
| `shareType` | `0` | Share with an individual user. |
| `shareWith` | `maya` | Identify the recipient. |
| `permissions` | `1` | Grant read access. |

Use the authentication and `OCS-APIRequest` header defined in the specification. Send the fields as `application/x-www-form-urlencoded`.

### 2. Keep the response value you need

After a successful request, save `ocs.data.id`. If the returned value is `42`, use it in the next request. Do not substitute Maya’s username or the file ID.

### 3. Remove that share

Send `DELETE /shares/42` for this example. In the JSON response, check that `ocs.meta.status` is `ok` before marking the review complete. Removing this share leaves the original file in place. Maya may still have access through another share.

**Documentation decision.** I used the same file and recipient across the example so readers can follow the operation without translating between unrelated examples.

[AI use and review record](https://github.com/gannazhyrnova/tcloc_indproject/blob/main/AI-use-and-review-record.md)

---

[All work samples](../portfolio.md)
