---
title: "configuring-emails"
doc-id: "mb-e7074322"
updated: "2026-12-28"
type: manual-page
tags: ["access and roles", "messages"]
aliases: ["mb-e7074322"]
---
# [Configuring Emails from the Users Service](#configuring-emails-from-the-users-service)

Custom User Service Emails are available on the [Hobby Plan](https://anvil.works/pricing) and above.

Some log-in methods require automatic emails to be sent to users. You can configure these emails from the Users Service.

Click on the Users Service in the Sidebar Menu, then scroll down until you see “Configure emails from the Users Service”. Here, you will be able to change the address from which automatic emails are sent. You can also edit the content of each automatic email, either in rich text or HTML.

There are four types of emails that can be configured:

-   **Password reset**: This email is configurable when the [Email + Password](authentication_choices#email-password) login option is enabled.

-   **Email confirmation**: When the “Confirm email address before user can log in” option is enabled, you will be able to configure the confirmation email that is sent to new users.

-   **Magic email link**: When users can log in through an [email link](authentication_choices#sign-in-with-email-link), the option to configure this email is available.

-   **Two-Factor Authentication reset**: If [two-factor authentication](two_factor_authentication) is required, and “allow 2-factor reset by email” is enabled, you will be able to configure the email sent when a users requests to reset their two-factor authentication method.

## Links

- **Governs:** [[[default:adr-global/adr-amazon-ses-email-and-crm]]](C:/dev/project-library-global/adr-global/adr-amazon-ses-email-and-crm.md) (Amazon SES is the only email service).
- **Uses:** [[[default:anvil-docs/users/_index]]](C:/dev/project-library-global/anvil-docs/users/_index.md) (the Users service); [[[default:anvil-docs/server/email/_index]]](C:/dev/project-library-global/anvil-docs/server/email/_index.md) (email service).
- **Topics:** access and roles; messages.
