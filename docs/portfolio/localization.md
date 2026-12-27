---
description: "Follow the same task in two languages and see how I handle interface labels and Ukrainian plurals."
---

# Localization & Translation

## Dental Space One

**Commercial project · English & Ukrainian**

I developed bilingual user documentation for Dental
Space One, a software platform for dental laboratories
and dental professionals.

The project required consistent terminology, clear
procedural instructions, and accurate representation
of the software interface in both languages.

### Bilingual documentation samples

| English | Ukrainian |
|---|---|
| [Getting started with Dental Space One](https://docs.dentalspaceone.com/en/reference/160-start/?role=lab) | [Початок роботи з Dental Space One](https://docs.dentalspaceone.com/uk/reference/160-start/?role=lab) |
| [Create an order](https://docs.dentalspaceone.com/en/reference/01-addorder/) | [Створити замовлення](https://docs.dentalspaceone.com/uk/reference/01-addorder/) |

### Areas of focus

- Terminology consistency across both languages.
- Localization of software interface terminology.
- Clear and natural instructional language.
- Consistent document structure and formatting.
- Adaptation of technical content for the target audience.

[English documentation](https://docs.dentalspaceone.com/en/reference/160-start/?role=lab){ .portfolio-button }
[Ukrainian documentation](https://docs.dentalspaceone.com/uk/reference/160-start/?role=lab){ .portfolio-button .outline-button }

---

**Independent sample · English → Ukrainian**

## Localizing a CSV export for Ukrainian users

I translate Rocky Linux documentation in Crowdin. For this separate exercise I localized a fictional CRM workflow, including the confirmation dialog and recovery messages.

| Context | English | Ukrainian |
| --- | --- | --- |
| Button | Export CSV | Експортувати у CSV |
| Dialog title | Export filtered visits? | Експортувати відфільтровані візити? |
| Scope | Includes all pages. | До файлу потраплять візити з усіх сторінок. |
| Empty state | No visits match your filters. | За вибраними фільтрами візитів не знайдено. |
| Recovery | Change the filters and try again. | Змініть фільтри й повторіть спробу. |
| Permission | Ask your administrator for export access. | Зверніться до адміністратора, щоб отримати дозвіл на експорт. |

### One number, three forms

I keep the placeholder intact and check the rendered string with multiple values.

| Example counts | Ukrainian message |
| --- | --- |
| 1, 21 | Вибрано {count} візит |
| 2, 3, 4, 22 | Вибрано {count} візити |
| 0, 5, 11, 12, 14, 25 | Вибрано {count} візитів |

### From interface to help text

**English** · Select **Export CSV**. Check the total and select **Download**.

**Українська** · Натисніть **Експортувати у CSV**. Перевірте загальну кількість візитів і натисніть **Завантажити**.

I use the same labels in the interface and the instructions. Before release, I would check the longer Ukrainian button on a narrow screen and test 11 and 21 separately.

---

[All work samples](../portfolio.md)
