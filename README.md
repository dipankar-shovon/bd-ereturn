# BD e-Return

A Claude skill for preparing and reviewing Bangladesh NBR e-Returns in English or Bangla.

Start with a fictional demo, or use relevant documents to prepare a real draft. Claude checks current official rules, explains the figures and asks for confirmation before entering a section. The taxpayer handles sign-in, payments, the declaration and the final Submit action.

## Quick start

```text
/bd-ereturn help me submit my e-Return
```

For a no-login test, try `/bd-ereturn try a demo in Bangla`. The demo uses fictional data and never opens the tax portal. For a real filing, you review the draft and submit it yourself.

## Install in Claude Code

1. Download this repository via **Code → Download ZIP** and extract it.
2. Copy the complete `bd-ereturn` folder to one of the following locations.

| Scope | Folder |
| --- | --- |
| Personal, Windows | `%USERPROFILE%\.claude\skills\bd-ereturn\` |
| Personal, macOS or Linux | `~/.claude/skills/bd-ereturn/` |
| One project | `<project>/.claude/skills/bd-ereturn/` |

The installed file must be `bd-ereturn/SKILL.md` inside the selected skills directory. When replacing an older installation, remove the old `bangladesh-e-return` folder from that same skills directory after confirming your new copy exists.

Open Claude Code in the project and type:

```text
/bd-ereturn help me submit my e-Return
```

To try the fictional demo first, type:

```text
/bd-ereturn try a demo in Bangla
```

## Install in Claude chat or Cowork

In your personal Claude account, enable code execution and file creation when required, then open **Customize → Skills → + Create skill → Upload a skill**. Zip the `bd-ereturn` folder (with `SKILL.md` inside), upload that ZIP and enable **bd-ereturn**. Labels may vary with the current Claude interface.

Start a conversation with:

```text
Use bd-ereturn to help me submit my e-Return.
```

The slash command above is for Claude Code. In chat, use the enabled skill by name. File access and automatic portal entry require the browser or computer tools available in your current Claude session. When those tools are unavailable, the skill guides you through verified manual entry.

[Claude Code skill documentation](https://code.claude.com/docs/en/skills) · [Claude skill uploads](https://support.claude.com/en/articles/12512180-use-skills-in-claude) · [Claude in Chrome](https://code.claude.com/docs/en/chrome)

## বাংলায় শুরু করুন

স্কিল চালিয়ে **বাংলা** বেছে নিন। প্রথমবার **নমুনা পরীক্ষা** দিয়ে কাজের ধাপগুলো দেখে নিতে পারেন।

আসল রিটার্নের জন্য প্রয়োজনীয় নথি কম্পিউটারের এক ফোল্ডারে রাখুন এবং ফোল্ডারের পাথ দিন। Claude নথির সঙ্গে অঙ্ক মিলিয়ে আপনার অনুমোদন নিয়ে খসড়ায় তথ্য বসাবে। **পুরো রিটার্ন বুঝিয়ে দিন** বা **একটি অংশ বুঝিয়ে দিন** বেছে নিয়ে ব্যাখ্যা চাইতে পারেন। চূড়ান্ত পর্যালোচনার পর আপনি নিজে NBR পোর্টালে দাখিল করবেন।

## Current tax policy

For every real return, the workflow checks current official sources before calculating tax and refreshes the check before the submission handoff. It records the applicable period, effective dates and verification date. Material conflicts or unresolved rules leave the return in draft until clarified.

The demo contains fixed assessment-year 2026–27 figures for repeatable testing. Its calculations are examples for that test. Actual returns use newly verified rules for the selected year.

## Privacy and verification

Use your personal Claude account for personal tax records. Keep documents outside this source folder. Claude's processing and retention depend on the account and tools in use. For bug reports use fictional figures and redact personal information.

The demo calculations and packaging checks pass. Live installation, browser entry and NBR acknowledgement verification still need end-to-end testing in each Claude environment.

## Source and validation

The source ZIP includes the skill folder, this guide, the MIT license and repeatable checks. From its root run:

```text
python tests/check_release.py
```

See [tests/scenarios.md](tests/scenarios.md) for manual behavior checks and [SECURITY.md](SECURITY.md) for reporting problems.

Version 0.2.0. Installation documentation checked on 30 November 2026. MIT license, see [LICENSE](LICENSE).
