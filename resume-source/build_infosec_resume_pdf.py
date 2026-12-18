#!/usr/bin/env python3
"""Build the two-page serif InfoSec resume PDFs (EN + RU).

Usage:
    python3 build_infosec_resume_pdf.py [output_dir]
"""
import os
import sys

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W, H = 595.2756, 841.8898
LM = 40.0
RM = 40.0
RIGHT_X = W - RM

INK = (0.066667, 0.066667, 0.066667)
MUTED = (0.333333, 0.333333, 0.333333)
RULE = (0.266667, 0.266667, 0.266667)
SKILL_SCANNER_URL = "https://github.com/mahmoud0x01/ai-skill-scanner"

FONT_CANDIDATES = [
    (
        "/Users/mahmoudmac/forum-for-job/public/fonts/LiberationSerif-Regular.ttf",
        "/Users/mahmoudmac/forum-for-job/public/fonts/LiberationSerif-Bold.ttf",
    ),
    (
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf",
    ),
    (
        "/System/Library/Fonts/Supplemental/Times New Roman.ttf",
        "/System/Library/Fonts/Supplemental/Times New Roman Bold.ttf",
    ),
]


def register_fonts():
    for reg, bold in FONT_CANDIDATES:
        if os.path.exists(reg) and os.path.exists(bold):
            pdfmetrics.registerFont(TTFont("LS", reg))
            pdfmetrics.registerFont(TTFont("LSB", bold))
            return reg, bold
    sys.exit("No Liberation Serif or Times New Roman fonts found")


CONTENT = {
    "en": {
        "file": "Mahmoud_Ouf_Offensive_Security_Engineer_Resume.pdf",
        "title": "Mahmoud Ouf | Resume",
        "author": "Mahmoud Ouf",
        "col_x": 146.0,
        "body_size": 11.0,
        "lead": 14.0,
        "top_pad": 16.0,
        "bot_pad": 10.0,
        "item_gap": 2.5,
        "block_gap": 8.0,
        "name": "Mahmoud Ouf",
        "headline": "Penetration Tester | Application Security | AI/LLM Red Teaming",
        "email": "contact@mahmoudouf.com",
        "lbl_links": ["LINKS"],
        "links": [
            ("linkedin.com/in/mahmoud0x01", "https://www.linkedin.com/in/mahmoud0x01/"),
            ("github.com/mahmoud0x01", "https://github.com/mahmoud0x01"),
            ("mahmoudouf.com", "https://mahmoudouf.com"),
            ("t.me/rdmsr", "https://t.me/rdmsr"),
        ],
        "lbl_summary": ["SUMMARY"],
        "summary": [
            "Penetration tester and security researcher with a B.Sc. in Software Engineering and hands-on "
            "vulnerability research and bug bounty experience since 2018, backed by 20+ Bugcrowd Hall of Fame "
            "recognitions (including Verisign, DigitalOcean, Pinterest, and Dell) and a top 0.55% ranking on "
            "Hack The Box. Focused on web and API exploitation, business logic flaws, and privilege escalation. "
            "Conducting research in AI security and Red Teaming, performing adversarial testing of large "
            "language models (LLMs) and autonomous AI agents to identify vulnerabilities and potential attack vectors."
        ],
        "lbl_skills": ["SKILLS"],
        "skills": [
            ("Offensive:", "Penetration Testing, Bug Bounty, Privilege Escalation, Active Directory, Kerberos, BloodHound"),
            ("AppSec:", "OWASP Top 10, Web/API Security, Vulnerability Research, Web Cache Attacks"),
            ("Defensive/SOC:", "SOC Fundamentals, Threat Intelligence, Detection Coverage Analysis, SIEM (ELK), MITRE ATT&CK"),
            ("Tools/Platforms:", "Burp Suite, Nmap, Metasploit, Wireshark, Impacket, Linux, Windows, TCP/IP"),
            ("Programming Languages:", "Python, Bash, C/C++, Assembly"),
        ],
        "lbl_lang": ["LANGUAGES"],
        "lang": "Arabic (Native) \u2022 English (C2, Proficient) \u2022 Russian (C1, Advanced)",
        "lbl_exp": ["EXPERIENCE"],
        "exp": [
            (
                "Feb 2025 - Jun 2026",
                "(1 yr 4 mos)",
                "Software Engineer Intern",
                ", National Research Tomsk State University",
                [
                    "\u2022 Shipped two MVPs end-to-end across the SDLC for university research projects\u2014a ticket "
                    "management system and a collaborative document editor with parallel editing, real-time sync, "
                    "and access control.",
                    "\u2022 Created technical documentation and 12 UML diagrams (class, sequence, component, and "
                    "activity) to map architecture, interaction flows, and system boundaries for handover.",
                ],
            ),
            (
                "Jul 2024 - Sep 2024",
                "(2 mos)",
                "Penetration Testing & Application Security Intern",
                ", Bastion Security",
                [
                    "\u2022 Assessed web applications and network infrastructure using Burp Suite and network enumeration "
                    "tooling to identify vulnerabilities and logic flaws, delivering reproducible PoCs and remediation guidance.",
                    "\u2022 Researched web application cache-attack techniques, documenting exploitable caching "
                    "conditions, security impact, and defensive mitigations.",
                    "\u2022 Executed Linux and Windows privilege-escalation and exploitation labs, placing Top 5/100 in "
                    "Bastion\u2019s internal pentesting and privilege-escalation CTF.",
                ],
            ),
            (
                "2018 - 2021",
                "(approx. 3 yrs)",
                "Independent Security Researcher (Bug Bounty)",
                "",
                [
                    "\u2022 Investigated public web and mobile bug bounty targets (including Verisign, DigitalOcean, "
                    "Pinterest, and Dell), uncovering flaws in authentication/session management and OAuth flows "
                    "(CSRF and token reuse), authorization (IDOR and broken access control), and input-handling/"
                    "injection issues (XSS, SSI).",
                    "\u2022 Reported 20+ validated issues ranging from P4 to P1, including an OAuth CSRF leading to "
                    "account takeover (ATO) on Verisign, with reproducible PoCs and remediation guidance.",
                ],
            ),
        ],
        "lbl_proj": ["PROJECTS"],
        "scanner_title": "AI Skill Scanner — Open-source Python CLI",
        "scanner_summary": "• Built an offline CLI that flags prompt injection, exposed credentials, and unsafe "
        "code in AI skill files, archives, and local installations. Exports severity-ranked reports.",
        "project_title": "Aethyros (Open-Source) — Metacognitive Desktop AI Agent & LLM Orchestrator",
        "project_bullets": [
            "• Architected and shipped a cross-platform desktop agent that pairs a primary execution LLM "
            "with an autonomous background supervisor model to detect reasoning loops, skipped dependencies, "
            "and execution stalls in real time.",
            "• Built a cross-project causal knowledge graph and pattern-recognition engine that digests past "
            "sessions to dynamically intervene and patch active agent plans, improving task completion speed "
            "and reliability.",
        ],
        "lbl_edu": ["EDUCATION"],
        "edu_school": "Tomsk State University",
        "edu_deg": "B.Sc. \u2022 Software Engineering \u2022 2022 - 2026",
        "lbl_cert": ["LICENSES &", "CERTIFICATIONS"],
        "certs": [
            ("Certified Network Security Practitioner (CNSP)", ", The SecOps Group \u00b7 ", "Issued 2026", "Credential ID 11896945"),
            ("Blue Team Junior Analyst", ", SecurityBlue Team \u00b7 ", "Issued 2023", None),
            ("Cyber Threat Intelligence", ", IBM \u00b7 ", "Issued 2023", None),
            ("Jr Penetration Tester", ", TryHackMe \u00b7 ", "Issued 2024", None),
        ],
        "lbl_labs": ["RED TEAM", "TRAINING & LABS"],
        "labs_sub": "2026 \u00b7 Self-directed lab & simulation exercises",
        "labs": [
            "\u2022 Executed simulated lab exercises covering a web/API authorization retest report, hybrid Active "
            "Directory + Entra ID identity evidence analysis, and a purple-team detection coverage scorecard.",
            "\u2022 Practiced lab engagement scoping, Rules of Engagement (RoE), deconfliction workflows, and "
            "assumed-breach exercise design.",
        ],
        "lbl_honors": ["HONORS & AWARDS"],
        "honors": [
            (
                "Bug Bounty Hall of Fame",
                ", Bugcrowd",
                (
                    "20+ acknowledgments via Bugcrowd (",
                    "bugcrowd.com/h/mahmoud_adel",
                    "https://bugcrowd.com/h/mahmoud_adel",
                    "). Named programs include Verisign $1,000 CSRF leading to Account Takeover (DomainScope OAuth "
                    "state, paid Jun 2019), DigitalOcean (Apr 2019), Pinterest & Dell (2018).",
                ),
            ),
            ("Hack The Box Top 0.55% Pro Hacker", ", Hack The Box (verified badges)", None),
            ("TryHackMe Top 1%", ", TryHackMe (@iamkernel)", None),
            ("Bastion internal CTF Top 5/100", ", Bastion Security", None),
        ],
    },
    "ru": {
        "file": "Mahmoud_Ouf_Offensive_Security_Engineer_Resume_RU.pdf",
        "title": "Махмуд Оуф | Резюме",
        "author": "Махмуд Оуф",
        "col_x": 135.0,
        "body_size": 11.0,
        "lead": 14.0,
        "top_pad": 16.0,
        "bot_pad": 10.0,
        "item_gap": 2.5,
        "block_gap": 8.0,
        "name": "Махмуд Оуф",
        "headline": "Пентестер | Application Security | AI/LLM Red Teaming",
        "email": "contact@mahmoudouf.com",
        "lbl_links": ["ССЫЛКИ"],
        "links": [
            ("linkedin.com/in/mahmoud0x01", "https://www.linkedin.com/in/mahmoud0x01/"),
            ("github.com/mahmoud0x01", "https://github.com/mahmoud0x01"),
            ("mahmoudouf.com", "https://mahmoudouf.com"),
            ("t.me/rdmsr", "https://t.me/rdmsr"),
        ],
        "lbl_summary": ["О СЕБЕ"],
        "summary": [
            "Пентестер и исследователь безопасности со степенью B.Sc. в области программной инженерии. "
            "С 2018 года занимаюсь поиском уязвимостей и багхантингом, имею 20+ упоминаний в Bugcrowd Hall of Fame "
            "(включая Verisign, DigitalOcean, Pinterest и Dell) и рейтинг топ-0,55% на Hack The Box. "
            "Специализируюсь на эксплуатации уязвимостей веб-приложений и API, ошибках бизнес-логики и повышении "
            "привилегий. Исследование безопасности систем искусственного интеллекта (AI Security Red Teaming), "
            "проведение атакующих испытаний больших языковых моделей (LLM) и автономных ИИ-агентов с целью "
            "выявления уязвимостей и потенциальных векторов атак."
        ],
        "lbl_skills": ["НАВЫКИ"],
        "skills": [
            ("Пентест:", "bug bounty, повышение привилегий, Active Directory, Kerberos, BloodHound"),
            ("AppSec:", "OWASP Top 10, веб-приложения и API, исследование уязвимостей, атаки на веб-кэш"),
            ("Защита:", "основы SOC, анализ угроз, покрытие детектирования, SIEM (ELK), MITRE ATT&CK"),
            ("Инструменты:", "Burp Suite, Nmap, Metasploit, Wireshark, Impacket, Linux, Windows, TCP/IP"),
            ("Языки программирования:", "Python, Bash, C/C++, ассемблер"),
        ],
        "lbl_lang": ["ЯЗЫКИ"],
        "lang": "Арабский (родной) \u2022 Английский (C2) \u2022 Русский (C1)",
        "lbl_exp": ["ОПЫТ РАБОТЫ"],
        "exp": [
            (
                "фев. 2025 – июнь 2026",
                "(1 год 4 мес.)",
                "Стажёр, инженер-программист",
                ", Национальный исследовательский Томский государственный университет",
                [
                    "\u2022 Разработал и выпустил два MVP по полному жизненному циклу ПО (SDLC) для университетских "
                    "исследовательских проектов — систему управления тикетами и редактор для совместной работы с "
                    "документами с параллельным редактированием, синхронизацией в реальном времени и разграничением доступа.",
                    "\u2022 Подготовил техническую документацию и 12 UML-диаграмм (классов, последовательностей, "
                    "компонентов и активностей) для описания архитектуры, потоков взаимодействия и границ систем "
                    "перед передачей.",
                ],
            ),
            (
                "июль – сентябрь 2024",
                "(2 месяца)",
                "Стажёр по тестированию на проникновение и безопасности приложений",
                ", Bastion Security",
                [
                    "\u2022 Тестировал веб-приложения и сетевую инфраструктуру с помощью Burp Suite и инструментов "
                    "сетевой разведки для выявления уязвимостей и ошибок логики, оформляя воспроизводимые PoC и "
                    "рекомендации по устранению.",
                    "\u2022 Проанализировал техники атак на кэширование веб-приложений, задокументировав условия "
                    "эксплуатации, влияние на безопасность и меры защиты.",
                    "\u2022 Отрабатывал лабораторные сценарии эксплуатации уязвимостей и повышения привилегий в Linux "
                    "и Windows, заняв место в топ-5 из 100 во внутреннем CTF Bastion по пентесту и повышению привилегий.",
                ],
            ),
            (
                "2018 – 2021",
                "(около 3 лет)",
                "Независимый исследователь безопасности (багхантинг)",
                "",
                [
                    "\u2022 Исследовал публичные веб- и мобильные цели в программах bug bounty (включая Verisign, "
                    "DigitalOcean, Pinterest и Dell), выявляя уязвимости в аутентификации/управлении сессиями и "
                    "процессах OAuth (CSRF и повторное использование токенов), авторизации (IDOR и нарушения контроля "
                    "доступа) и обработке ввода/инъекциях (XSS, SSI).",
                    "\u2022 Сдал 20+ подтверждённых отчётов уровней от P4 до P1, включая OAuth CSRF с захватом "
                    "аккаунта (ATO) в Verisign, с воспроизводимыми PoC и рекомендациями по исправлению.",
                ],
            ),
        ],
        "lbl_proj": ["ПРОЕКТЫ"],
        "scanner_title": "AI Skill Scanner — сканер безопасности на Python",
        "scanner_summary": "• Разработал офлайн-сканер Markdown-файлов, архивов и установленных навыков ИИ. "
        "Выявляет инъекции инструкций, раскрытие секретов и небезопасный код. Ранжирует находки по риску.",
        "project_title": "Aethyros (Open-Source) — Десктопный AI-агент для оркестрации и метакогнитивного контроля LLM",
        "project_bullets": [
            "• Спроектировал и выпустил систему фонового надзора за coding-агентами: вторая модель в реальном "
            "времени анализирует сессию, выявляет зацикливание или пропущенные шаги и точечно корректирует "
            "план выполнения задачи.",
            "• Реализовал механизм кросс-проектного обучения на основе графа знаний и причинно-следственных "
            "паттернов из прошлых сессий, что ускоряет решение сложных технических задач.",
        ],
        "lbl_edu": ["ОБРАЗОВАНИЕ"],
        "edu_school": "Томский государственный университет",
        "edu_deg": "Бакалавр \u2022 Программная инженерия \u2022 2022 - 2026",
        "lbl_cert": ["СЕРТИФИКАТЫ"],
        "certs": [
            ("Certified Network Security Practitioner (CNSP)", ", The SecOps Group \u00b7 ", "Выдан в 2026 г.", "ID сертификата 11896945"),
            ("Blue Team Junior Analyst", ", SecurityBlue Team \u00b7 ", "Выдан в 2023 г.", None),
            ("Cyber Threat Intelligence", ", IBM \u00b7 ", "Выдан в 2023 г.", None),
            ("Jr Penetration Tester", ", TryHackMe \u00b7 ", "Выдан в 2024 г.", None),
        ],
        "lbl_labs": ["RED TEAM", "ПРАКТИКА"],
        "labs_sub": "2026 \u00b7 Самостоятельные лабораторные и симуляционные учения",
        "labs": [
            "\u2022 Выполнил учебные симуляции: отчёт о повторной проверке авторизации в веб-приложениях и API, "
            "анализ учётных данных в гибридной среде Active Directory + Entra ID и оценочную карту покрытия "
            "детектирования Purple Team.",
            "\u2022 Отработал на лабораторных сценариях определение границ (scoping), правила проведения работ (RoE), "
            "процедуры деконфликтинга и проектирование учений по модели assumed breach.",
        ],
        "lbl_honors": ["ДОСТИЖЕНИЯ"],
        "honors": [
            (
                "Bug Bounty Hall of Fame",
                ", Bugcrowd",
                (
                    "Более 20 публичных благодарностей (",
                    "bugcrowd.com/h/mahmoud_adel",
                    "https://bugcrowd.com/h/mahmoud_adel",
                    "). Verisign: $1\u00a0000 за CSRF-уязвимость с захватом учётной записи в DomainScope (OAuth state), "
                    "награда 06.2019. Также DigitalOcean (апрель 2019), Pinterest и Dell (2018).",
                ),
            ),
            ("Hack The Box: топ 0,55%, Pro Hacker", " (подтверждённые бейджи)", None),
            ("TryHackMe: топ 1%", " (@iamkernel)", None),
            ("Внутренний CTF Bastion: топ-5 из 100", ", Bastion Security", None),
        ],
    },
}


def wrap_segments(segments, size, max_w):
    """Wrap a list of (text, font, color, link_url_or_None) spans into lines of tokens."""
    tokens = []
    for text, font, color, url in segments:
        parts = text.split(" ")
        for i, p in enumerate(parts):
            tok_text = p if i == 0 else " " + p
            if tok_text == "":
                continue
            tokens.append((tok_text, font, color, url))

    lines = []
    cur_line = []
    cur_w = 0.0
    for tok_text, font, color, url in tokens:
        # Strip leading space if at start of line
        draw_text = tok_text.lstrip(" ") if not cur_line else tok_text
        w = pdfmetrics.stringWidth(draw_text, font, size)
        if cur_line and cur_w + w > max_w:
            lines.append(cur_line)
            draw_text = tok_text.lstrip(" ")
            w = pdfmetrics.stringWidth(draw_text, font, size)
            cur_line = [(draw_text, font, color, url, w)]
            cur_w = w
        else:
            cur_line.append((draw_text, font, color, url, w))
            cur_w += w
    if cur_line:
        lines.append(cur_line)
    return lines


def draw_rule(c, y):
    c.setStrokeColorRGB(*RULE)
    c.setLineWidth(0.6)
    c.line(LM, y, RIGHT_X, y)


def draw_label(c, y, lines):
    c.saveState()
    c.setFillColorRGB(*INK)
    t = c.beginText(LM, y)
    t.setFont("LS", 8.2)
    t.setCharSpace(1.0)
    t.setLeading(10.2)
    for line in lines:
        t.textLine(line)
    c.drawText(t)
    c.restoreState()


def draw_rich_lines(c, x, y, lines, size, lead):
    cur_y = y
    for line in lines:
        cur_x = x
        for text, font, color, url, w in line:
            c.setFillColorRGB(*color)
            c.setFont(font, size)
            c.drawString(cur_x, cur_y, text)
            if url:
                c.linkURL(url, (cur_x, cur_y - 2.0, cur_x + w, cur_y + size), relative=0)
            cur_x += w
        cur_y -= lead
    last_baseline = y - (len(lines) - 1) * lead
    return last_baseline


def finish_page(c, lang, page, last_y):
    if last_y < 60:
        raise RuntimeError(f"[{lang}] page {page} overflows: last baseline {last_y:.2f} pt")
    c.setFillColorRGB(*MUTED)
    c.setFont("LS", 9.5)
    c.drawRightString(RIGHT_X, 36, f"{page} / 2")
    c.showPage()


def build(lang, outdir):
    d = CONTENT[lang]
    out_path = os.path.join(outdir, d["file"])
    c = canvas.Canvas(out_path, pagesize=(W, H))
    c.setTitle(d["title"])
    c.setAuthor(d["author"])

    col_x = d["col_x"]
    col_w = RIGHT_X - col_x
    sz = d["body_size"]
    lead = d["lead"]
    top_pad = d["top_pad"]
    bot_pad = d["bot_pad"]
    item_gap = d["item_gap"]
    block_gap = d["block_gap"]

    # ---- Header ----
    c.setFillColorRGB(*INK)
    c.setFont("LSB", 18.0)
    nw = pdfmetrics.stringWidth(d["name"], "LSB", 18.0)
    c.drawString((W - nw) / 2.0, 802.8898, d["name"])

    c.setFont("LSB", 10.4)
    hw = pdfmetrics.stringWidth(d["headline"], "LSB", 10.4)
    c.drawString((W - hw) / 2.0, 788.4898, d["headline"])

    c.setFont("LS", 10.0)
    ew = pdfmetrics.stringWidth(d["email"], "LS", 10.0)
    ex = (W - ew) / 2.0
    c.drawString(ex, 773.8898, d["email"])
    c.linkURL(f"mailto:{d['email']}", (ex, 771.3898, ex + ew, 783.3898), relative=0)

    y_rule = 766.7898
    draw_rule(c, y_rule)

    # ---- Links ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_links"])
    lx = col_x
    c.setFillColorRGB(*INK)
    c.setFont("LS", 10.0)
    for label, url in d["links"]:
        lw = pdfmetrics.stringWidth(label, "LS", 10.0)
        c.drawString(lx, y, label)
        c.linkURL(url, (lx, y - 2.0, lx + lw, y + 10.0), relative=0)
        lx += lw + 7.5
    y_rule = y - bot_pad
    draw_rule(c, y_rule)

    # ---- Summary ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_summary"])
    last_y = y
    for i, para in enumerate(d["summary"]):
        if i:
            y = last_y - lead - item_gap
        lines = wrap_segments([(para, "LS", INK, None)], sz, col_w)
        last_y = draw_rich_lines(c, col_x, y, lines, sz, lead)
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)

    # ---- Experience ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_exp"])
    y -= 14.5
    last_y = y
    date_max_w = col_x - LM - 8.0
    for i, (date_str, dur_str, role, org, bullets) in enumerate(d["exp"]):
        if i:
            y = last_y - lead - block_gap
        # Date in left column (shrink slightly if needed to fit left column cleanly)
        d_sz = sz
        while pdfmetrics.stringWidth(date_str, "LS", d_sz) > date_max_w and d_sz > 8.0:
            d_sz -= 0.1
        c.setFillColorRGB(*INK)
        c.setFont("LS", d_sz)
        c.drawString(LM, y, date_str)
        if dur_str:
            c.setFillColorRGB(*MUTED)
            c.setFont("LS", 9.5)
            for line_index, line in enumerate(dur_str.splitlines(), start=1):
                c.drawString(LM, y - line_index * 13, line)

        title_segs = [(role, "LSB", INK, None)]
        if org:
            title_segs.append((org, "LS", INK, None))
        title_lines = wrap_segments(title_segs, sz, col_w)
        last_y = draw_rich_lines(c, col_x, y, title_lines, sz, lead)

        for b in bullets:
            by = last_y - lead - item_gap
            b_lines = wrap_segments([(b, "LS", INK, None)], sz, col_w)
            last_y = draw_rich_lines(c, col_x, by, b_lines, sz, lead)

    # ---- Skills ----
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)
    y = y_rule - 12.0
    draw_label(c, y, d["lbl_skills"])
    skills_lead = 12.0
    skills_gap = 1.5
    for i, (lbl, txt) in enumerate(d["skills"]):
        if i:
            y = last_y - skills_lead - skills_gap
        lines = wrap_segments([(lbl, "LSB", INK, None), (" " + txt, "LS", INK, None)], sz, col_w)
        last_y = draw_rich_lines(c, col_x, y, lines, sz, skills_lead)

    finish_page(c, lang, 1, last_y)

    # ---- Continuation header ----
    c.setFillColorRGB(*INK)
    c.setFont("LSB", 14)
    c.drawString(LM, H - 44, d["name"])
    c.setFont("LS", 10)
    c.drawRightString(RIGHT_X, H - 44, d["email"])
    email_width = pdfmetrics.stringWidth(d["email"], "LS", 10)
    c.linkURL(f"mailto:{d['email']}", (RIGHT_X - email_width, H - 47, RIGHT_X, H - 34))
    y_rule = H - 54
    draw_rule(c, y_rule)

    # ---- Projects ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_proj"])
    scanner_title = [(d["scanner_title"], "LSB", INK, None), (" · ", "LS", MUTED, None),
                     ("GitHub", "LS", MUTED, SKILL_SCANNER_URL)]
    last_y = draw_rich_lines(c, col_x, y, wrap_segments(scanner_title, sz, col_w), sz, lead)
    scanner_summary = wrap_segments([(d["scanner_summary"], "LS", INK, None)], sz, col_w)
    last_y = draw_rich_lines(c, col_x, last_y - lead - item_gap, scanner_summary, sz, lead)

    y = last_y - lead - block_gap
    project_title = [(d["project_title"], "LSB", INK, None)]
    last_y = draw_rich_lines(c, col_x, y, wrap_segments(project_title, sz, col_w), sz, lead)
    if lang == "en":
        platforms = [("(macOS, Linux — aethyros.com)", "LS", MUTED, "https://aethyros.com/")]
    else:
        platforms = [("(macOS, Linux)", "LS", MUTED, None)]
    last_y = draw_rich_lines(c, col_x, last_y - lead, wrap_segments(platforms, sz, col_w), sz, lead)
    for bullet in d["project_bullets"]:
        lines = wrap_segments([(bullet, "LS", INK, None)], sz, col_w)
        last_y = draw_rich_lines(c, col_x, last_y - lead - item_gap, lines, sz, lead)
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)

    # ---- Languages ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_lang"])
    lines = wrap_segments([(d["lang"], "LS", INK, None)], sz, col_w)
    last_y = draw_rich_lines(c, col_x, y, lines, sz, lead)
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)

    # ---- Education ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_edu"])
    last_y = draw_rich_lines(c, col_x, y, wrap_segments([(d["edu_school"], "LSB", INK, None)], sz, col_w), sz, lead)
    last_y = draw_rich_lines(
        c, col_x, last_y - lead - item_gap, wrap_segments([(d["edu_deg"], "LS", INK, None)], sz, col_w), sz, lead
    )
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)

    # ---- Licenses & Certifications ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_cert"])
    last_y = y
    for i, (bold, sep, issued, extra) in enumerate(d["certs"]):
        if i:
            y = last_y - lead - item_gap
        segs = [(bold, "LSB", INK, None), (sep, "LS", INK, None), (issued, "LS", MUTED, None)]
        last_y = draw_rich_lines(c, col_x, y, wrap_segments(segs, sz, col_w), sz, lead)
        if extra:
            last_y = draw_rich_lines(
                c, col_x, last_y - lead, wrap_segments([(extra, "LS", MUTED, None)], sz, col_w), sz, lead
            )
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)

    # ---- Red Team Training & Labs ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_labs"])
    last_y = draw_rich_lines(c, col_x, y, wrap_segments([(d["labs_sub"], "LS", MUTED, None)], sz, col_w), sz, lead)
    for item in d["labs"]:
        by = last_y - lead - item_gap
        last_y = draw_rich_lines(c, col_x, by, wrap_segments([(item, "LS", INK, None)], sz, col_w), sz, lead)
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)

    # ---- Honors & Awards ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_honors"])
    last_y = y
    for i, (bold, suffix, body) in enumerate(d["honors"]):
        if i:
            y = last_y - lead - item_gap
        segs = [(bold, "LSB", INK, None)]
        if suffix:
            segs.append((suffix, "LS", INK, None))
        last_y = draw_rich_lines(c, col_x, y, wrap_segments(segs, sz, col_w), sz, lead)
        if body:
            pre, link_lbl, link_url, post = body
            b_segs = [
                (pre, "LS", INK, None),
                (link_lbl, "LS", INK, link_url),
                (post, "LS", INK, None),
            ]
            last_y = draw_rich_lines(c, col_x, last_y - lead - item_gap, wrap_segments(b_segs, sz, col_w), sz, lead)

    finish_page(c, lang, 2, last_y)
    c.save()
    print(f"[{lang}] wrote {out_path}")
    return out_path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(repo_root, "static")
    os.makedirs(out, exist_ok=True)
    register_fonts()
    for lg in ("en", "ru"):
        build(lg, out)
