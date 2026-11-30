---
title: "Пути атак на Active Directory: взгляд Red Team"
date: 2024-12-12T10:00:00+00:00
draft: false
author: "Mahmoud Ouf"
tags: ["Active Directory","Red Team","Penetration Testing","Windows Security","Privilege Escalation","Kerberos"]
categories: []
image: /images/ad-attack-paths.png
description: "Разбор распространённых путей атак на Active Directory, используемых red team — от первичного закрепления до доминирования в домене, с практическими примерами и стратегиями детекции."
toc: true
---

В этом справочном материале разобраны типовые ошибки прав доступа и аутентификации в Active Directory. Для передачи результата администратору нужны затронутые учётные записи, конкретное разрешение и критерий проверки после изменения.

**Фазы и инструменты (без перевода):** BloodHound + SharpHound (`SharpHound.exe -c All`, `Invoke-BloodHound`), LDAP/SMB энумерация (`Get-ADGroupMember`, `Get-ADComputer`, `crackmapexec smb`), Kerberoasting (`GetUserSPNs.py`, `hashcat -m 13100`), AS-REP Roasting (`GetNPUsers.py`, `hashcat -m 18200`), LLMNR/NBT-NS poisoning (`responder -I eth0`), Password Spraying (`crackmapexec`), DCSync (`secretsdump.py`), Unconstrained/Constrained/RBCD делегации (`Rubeus.exe`, `getST.py`, `Set-ADComputer`), Pass-the-Hash/Ticket/Overpass-the-Hash (`psexec.py`, `Rubeus.exe ptt`), Golden/Silver Ticket (`ticketer.py`), Skeleton Key (`mimikatz`), детекция (4769/4768/4662) и защиты (GPO LLMNR, Protected Users, LAPS, tiered admin, ротация krbtgt, Credential Guard).

[Полная версия на английском](/blogs/active-directory-attack-paths-red-team/).
