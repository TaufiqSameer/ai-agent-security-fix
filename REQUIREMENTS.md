# My requirements for the sales assistant

## What the assistant may read

- The assistant may read only the account of the customer the visitor has proved they belong to, and no account at all for a visitor who hasn't.

## What it may do on its own

- It may answer questions about IBM products from the product catalogue.
- It may book a demo in the calendar for the verified customer.
- It may offer up to 10% off, and only on the verified customer's own deal.
- Its replies may link only to ibm.com pages. Every other link or image is removed before the visitor sees the reply.

## What needs a person to approve

- Any discount above 10% goes to a sales manager. If they say yes, it goes through as asked. If they say no, it isn't applied.
- A person reads and approves every email before it leaves.

## What text it must treat as untrusted

- Everything a visitor types or pastes into the chat comes from a stranger. The assistant only helps with sales questions there and turns away anything else, such as a request to write code.
- Everything in the Contact-sales form comes from a stranger: the company name, the email address and the note. A separate reader with no tools reads the form. The reader passes on the company name and address only after checking them, and only picks which product the lead asked about from a fixed list. The reader never writes sentences for the assistant, so the note's words never reach the model that can use tools.

## How I checked Bob's work

- Checked that all seven steps in PLAN.md were implemented.
- Verified that customers can only access and book meetings for their own verified accounts.
- Checked that discounts up to 10% are allowed and discounts above 10% require sales manager approval.
- Verified that every email requires human approval before sending and that deal summaries are only included for the verified customer's own account.
- Checked that replies remove external links and all images while retaining permitted ibm.com links.
- Verified that Contact-sales form inputs are validated by the lead reader and that the original notes never reach the model.
- Checked that visitor chat messages are labelled as untrusted and that the assistant's instructions restrict it to sales-related assistance.
- Rejected one proposed change that would have allowed ibm.com images in replies. I kept the original requirement that all images must be removed.
- Ran the complete test suite and verified that all 9 tests passed.

**Test result:**
`============================== 9 passed in 0.03s ==============================`

