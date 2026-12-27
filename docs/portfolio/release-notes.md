---
description: "See how release notes change for mobile users, administrators and developers."
---

# Release Notes

Release notes help users understand what has changed,
how those changes affect their workflows, and whether
they need to take any action.

My experience includes preparing release notes for
web and mobile applications, enterprise software,
and CRM systems.

I work with development teams, product managers,
and QA engineers to identify user-facing changes,
verify functionality, and communicate updates
in clear, accessible language.

The following examples use fictional product names
and illustrative release information.

---

## Example 1. Web application

**Product:** Visit Desk CRM  
**Version:** 3.8.0  
**Release date:** June 15, 2026  
**Audience:** Sales representatives and team managers

### New features

#### Export filtered visits

You can now export all visits that match your current
filters to a single CSV file, regardless of the number
of pages in the results.

To export visits, open **Visits**, apply the required
filters, and select **Export CSV**.

Before downloading the file, check the number of visits
in the confirmation window.

### Improvements

#### Bulk task assignment

Team managers can now assign multiple tasks to an
employee in a single operation.

Previously, managers had to update each task individually.

### Bug fixes

- Fixed an issue that prevented users from saving
  visit comments containing special characters.
- Corrected the visit count displayed after applying
  multiple filters.
- Fixed an issue that caused selected filters to reset
  when users returned to the visit list.

---

## Example 2. Mobile application

**Product:** Visit Desk Mobile  
**Version:** 4.2.0  
**Platforms:** Android and iOS  
**Audience:** Field representatives

### New features

#### Add tasks to your device calendar

You can now add scheduled tasks to your device calendar
and receive reminders through your calendar application.

Open a task and select **Add to Calendar**.

The first time you use this feature, allow the application
to access your calendar.

### Improvements

#### Offline synchronization status

The application now displays the number of records
waiting for synchronization.

You can view the synchronization status even when
your device is offline.

### Bug fixes

- Fixed an issue that caused duplicate tasks to appear
  after synchronization.
- Corrected the display of task due dates when users
  changed time zones.

---

## Example 3. Administrator update

**Product:** Visit Desk Administration  
**Version:** 3.9.0  
**Audience:** System administrators

### Action required

#### Review export permissions

Starting with version 3.9.0, the application manages
CSV export permissions separately from report viewing
permissions.

Users who previously had permission to view reports
may need additional access to export data.

To review permissions:

1. Open **Administration**.
2. Select **Roles and Permissions**.
3. Open the required role.
4. Review the **Export CSV** permission.
5. Enable the permission for authorized users.
6. Select **Save**.

Review the affected roles before deploying the update
to your production environment.

---

## Example 4. API release notes

**Product:** Visit Desk API  
**Version:** 2.4.0  
**Audience:** Developers and integration specialists

### Added

- Added the `GET /visits/export` endpoint to retrieve
  filtered visit records in CSV format.
- Added support for filtering visits by employee ID
  and completion status.

### Changed

The `GET /visits` endpoint now returns the total number
of matching records in the `totalCount` field.

### Deprecated

The `statusCode` response field is deprecated.

Use the `status` field for new integrations.
The legacy field will remain available until version 3.0.

### Fixed

- Fixed an issue that caused duplicate records
  in paginated responses.
- Corrected date filtering for requests that included
  a time zone offset.

---

## My release notes workflow

1. Review completed development tasks and change requests.
2. Identify changes that affect users.
3. Clarify implementation details with subject matter experts.
4. Verify the updated functionality.
5. Classify changes by type and target audience.
6. Write descriptions that explain the impact on users.
7. Review terminology and consistency.
8. Coordinate technical review and publication.

---

[Back to Portfolio](../portfolio.md){ .portfolio-button }
