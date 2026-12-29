# Before You Quote

**“Can you do it for £300?”** At £60 an hour that sounds like five hours. With £30 of expenses, you have four and a half. What can you actually deliver in that time, and who will pay you?

Before You Quote is a free AI skill for freelancers. It turns a freelance enquiry into a private decision and a short client reply. It works from the details you supply. It does not look people up, verify credit or send anything.

## Try this fictional enquiry

> Use $before-you-quote. A designer has asked me for two short films for their customer. They have £300 all in. I charge £60 per hour. Prep and admin take 1 hour, the shoot takes 2 hours, and each finished edit takes 1.5 hours including one feedback round. Travel costs £30 altogether and travel time is already included. The designer approves the edits but hasn't said who pays. Draft a friendly reply.

### Private decision

Clarify who pays. The designer approves the edits. Either the designer or their customer could be commissioning the work.

| Scope | Total time | Target fee including travel | Effective hourly rate on a £300 budget |
| --- | ---: | ---: | ---: |
| Two films | 6 hours | £390 | £45 |
| One film | 4.5 hours | £300 | £60 |

### Draft reply

> Thanks for sending that over. I can do the shoot and one finished film for £300, or both films for £390. That includes travel and one round of feedback per film. Which works best for you, and would I be invoicing you or your customer?

## Get started

[Download the project ZIP](https://github.com/glynch70/before-you-quote/archive/refs/heads/main.zip) and unzip it.

Open [the skill](skills/before-you-quote/SKILL.md) to review the instructions. For a project using Codex, copy the whole folder called `before-you-quote` from `skills/` into the project's `.agents/skills/` directory. Start a fresh session and try the example above. Alternatively, paste the instructions into a chat with a redacted brief.

### Run the calculator without AI

The optional calculator needs Python 3.8 or newer and no extra packages. Run this from the repository root using one currency and a consistent tax basis. Enter time in decimal hours, so 90 minutes is 1.5.

```sh
python3 skills/before-you-quote/scripts/quote.py --rate 60 --costs 30 --fee 300 --hours 1 2 1.5 1.5
python3 -m unittest discover -s tests -v
```

The calculator runs locally. The chat provider still receives what you put in your prompt. Remove personal details and confidential client information before testing or filing an issue.

## Help improve it

Try the [five review cases](REVIEW.md) or send a pull request with a fix. If something goes wrong, [open an issue](https://github.com/glynch70/before-you-quote/issues/new) with a fictional example, what you expected and what happened. Please keep real client details out of public issues.

## Licence

Created by [Garry Lynch](https://github.com/glynch70). Released under the [MIT licence](LICENSE).
