---
title: "$1,000 CSRF to Full Account Takeover at Verisign (DomainScope)"
date: 2026-08-29T06:12:06+07:00
draft: false
author: "Mahmoud Ouf"
tags: ["CSRF", "OAuth", "Account Takeover", "Bug Bounty", "Verisign", "Web Security", "Responsible Disclosure"]
categories: ["Security Research"]
image: /images/verisign-csrf-reward.png
description: "A $1,000 account-linking finding in Verisign DomainScope, the original Bugcrowd reward record and the checks a retest would need."
toc: true
---

I reported an account-linking flaw in Verisign’s DomainScope through Bugcrowd. Using accounts I controlled, I showed that a Google identity could become attached to the wrong DomainScope profile. That identity could then sign in to the profile. Verisign confirmed account takeover and awarded $1,000.

## What went wrong

DomainScope supported sign-in with LinkedIn and let an existing user add Google as another way to sign in. The application accepted a Google authorization response without checking that the signed-in user had started that linking request. Google had authenticated the external identity. DomainScope still needed to establish which local account had asked to link it.

I submitted a description and a video using my own test accounts. No customer account was needed to demonstrate impact. The report also described a second consequence. Once inside an OAuth-first account, the session holder could set a local password and retain another way to sign in.

## What the program confirmed

On 14 June 2019, the program confirmed the account-takeover scenario and awarded $1,000. The report changed to *Resolved* on 24 June. I can date those two events from the record. I don’t have a patch deployment date or a documented post-fix retest.

![Bugcrowd activity showing the reward on 14 June and resolution on 24 June 2019.](/images/verisign-csrf-reward.png)

## What I would verify in a retest

The application should accept a linking response only for the pending request in the same user session. For a rejected or expired request, the account’s list of sign-in identities should stay unchanged. I would record that list before and after each case, then check that an ordinary user can still link their own identity. These are proposed acceptance criteria.

[Public Bugcrowd profile](https://bugcrowd.com/h/mahmoud_adel) · [OAuth security best current practice, section 4.7](https://www.rfc-editor.org/rfc/rfc9700.html#section-4.7)
