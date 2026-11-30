---
title: "Checking an AI-assisted security report against the bounty record"
date: 2026-11-30T09:00:00+07:00
draft: false
author: "Mahmoud Ouf"
tags: ["Application Security", "Report Writing"]
categories: ["Application Security"]
description: "Four claims about a real account-takeover report, what the evidence supports, and what to leave out of a retest summary."
toc: true
---

The hardest date to get right in my Verisign case is the one the record never gives. The Bugcrowd screenshot shows a $1,000 award on **14 June 2019** and a change to *Resolved* on **24 June 2019**. When did the fix reach production? I don’t have a deployment record.

That distinction matters when a tester uses an AI assistant to turn notes into a report. A sentence can read well and still put the wrong event on the right date. An earlier public caption for this finding dated the bounty to April 2018. The correction comes from the dated reward entry. There’s no way to tell who or what introduced the error from the wording alone. [Original reward record](/images/verisign-csrf-reward.png)

## Four claims an editor can check

| Candidate sentence | Decision | Evidence |
| --- | --- | --- |
| Verisign validated account takeover. | Keep. | The program’s reply explicitly confirms the scenario. |
| The program awarded $1,000 in April 2018. | Correct the date to 14 June 2019. | The reward entry gives the amount, date and recipient. |
| The patch went live on 24 June 2019. | Replace with “Verisign marked the report resolved on 24 June.” | A report status records a workflow event. A deployment needs its own evidence. |
| The researcher verified the production fix. | Leave open. | The screenshot contains no post-fix test result. |

## What I would give an AI editor

Give the editor a redacted event list with one reference per event. Keep names of test accounts, tokens and private correspondence out of the prompt. Ask it to draft one sentence per event and return the evidence reference beside each sentence. Require an explicit “unknown” for the discovery date, deployment date and retest result when those fields are empty.

A defensible handoff for this case reads: “Verisign validated account takeover in DomainScope’s account-linking flow and awarded $1,000 on 14 June 2019. The program marked the report resolved ten days later. The available record does not establish when the fix was deployed or whether a researcher retested it.”

This is an editorial exercise using one historical disclosure. The four sentences were chosen to illustrate distinct decisions. They provide no model accuracy score. The underlying technical case and the original reward image are available together. [DomainScope disclosure](/blogs/verisign-csrf-account-takeover-domainscope/)
