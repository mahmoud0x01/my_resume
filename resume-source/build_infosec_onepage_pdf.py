#!/usr/bin/env python3
"""Builds the 1-page serif InfoSec resume PDFs (EN + RU) matching the existing
single-page two-column design and typography.

Usage:
    python3 build_infosec_onepage_pdf.py [output_dir]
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
        "body_size": 10.0,
        "lead": 11.4,
        "top_pad": 13.0,
        "bot_pad": 6.0,
        "item_gap": 1.2,
        "block_gap": 5.5,
        "name": "Mahmoud Ouf",
        "headline": "Penetration Tester & Application Security Engineer",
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
            "Software Engineering graduate and offensive security practitioner specializing in web and API "
            "exploitation, application logic flaws, and privilege escalation. Proven track record across 20+ "
            "Bugcrowd Hall of Fame acknowledgments (including Verisign, DigitalOcean, Pinterest, and Dell), "
            "Top 0.55% on Hack The Box, and Top 5/100 in Bastion Security\u2019s internal pentesting and "
            "privilege-escalation CTF. Committed to practical, reproducible PoCs and concrete remediation "
            "guidance grounded in how application architectures actually operate."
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
                None,
                "Software Engineer Intern",
                ", National Research Tomsk State University",
                [
                    "\u2022 Built and shipped two MVPs across the full SDLC (requirements elicitation through delivery) "
                    "for university research projects, turning research workflows into documented software tooling.",
                    "\u2022 Authored technical documentation and 12 UML/system diagrams (component and activity) during "
                    "requirements and design phases, clarifying component boundaries for review and handover.",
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
                None,
                "Independent Security Researcher (Bug Bounty)",
                "",
                [
                    "\u2022 Investigated OAuth flows, authentication/session handling, and authorization logic (IDOR, CSRF, "
                    "XSS, Broken Access Control (BAC), Server-Side Injection (SSI), token reuse) across public bug "
                    "bounty web and mobile apps (Verisign, DigitalOcean, Pinterest, Dell), reporting 20+ validated "
                    "issues\u2014including a $1,000 Verisign OAuth CSRF-to-ATO\u2014with step-by-step PoCs and fix guidance.",
                ],
            ),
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
        "body_size": 9.5,
        "lead": 10.5,
        "top_pad": 11.5,
        "bot_pad": 5.5,
        "item_gap": 1.0,
        "block_gap": 4.8,
        "name": "Махмуд Оуф",
        "headline": "Пентестер и инженер по безопасности приложений",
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
            "Выпускник по направлению «Программная инженерия» и практик наступательной безопасности со "
            "специализацией в эксплуатации веб-приложений и API, уязвимостях логики приложений и повышении "
            "привилегий. Подтверждённый опыт: 20+ отметок в Bugcrowd Hall of Fame (включая Verisign, "
            "DigitalOcean, Pinterest и Dell), топ 0,55% на Hack The Box и топ-5 из 100 во внутреннем CTF "
            "компании Bastion Security по пентесту и повышению привилегий. Нацелен на подготовку практических, "
            "воспроизводимых PoC и конкретных рекомендаций по устранению уязвимостей с учётом реальной "
            "архитектуры приложений."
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
                None,
                "Стажёр, инженер-программист",
                ", Национальный исследовательский Томский государственный университет",
                [
                    "\u2022 Разработал и довёл до релиза два MVP по полному жизненному циклу ПО (от сбора требований до "
                    "сдачи) для университетских исследовательских проектов, переведя исследовательские задачи в "
                    "документированные программные инструменты.",
                    "\u2022 Подготовил техническую документацию и 12 диаграмм (UML, компонентные и активности) на "
                    "этапах сбора требований и проектирования, зафиксировав границы компонентов для ревью и передачи.",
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
                None,
                "Независимый исследователь безопасности (Bug Bounty)",
                "",
                [
                    "\u2022 Исследовал процессы OAuth, обработку аутентификации/сессий и логику авторизации (IDOR, CSRF, "
                    "XSS, Broken Access Control (BAC), Server-Side Injection (SSI), повторное использование токенов) "
                    "в веб- и мобильных приложениях на публичных программах bug bounty (Verisign, DigitalOcean, "
                    "Pinterest, Dell), сдав 20+ подтверждённых отчётов — включая CSRF с захватом аккаунта в Verisign "
                    "($1\u00a0000) — с пошаговыми PoC и рекомендациями по исправлению.",
                ],
            ),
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


def wrap_plain(text, font, size, max_w):
    words = text.split(" ")
    lines = []
    cur = ""
    for w in words:
        trial = w if not cur else cur + " " + w
        if pdfmetrics.stringWidth(trial, font, size) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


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

    # ---- Skills ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_skills"])
    last_y = y
    for i, (lbl, txt) in enumerate(d["skills"]):
        if i:
            y = last_y - lead - item_gap
        lines = wrap_segments([(lbl, "LSB", INK, None), (" " + txt, "LS", INK, None)], sz, col_w)
        last_y = draw_rich_lines(c, col_x, y, lines, sz, lead)
    y_rule = last_y - bot_pad
    draw_rule(c, y_rule)

    # ---- Languages ----
    y = y_rule - top_pad
    draw_label(c, y, d["lbl_lang"])
    lines = wrap_segments([(d["lang"], "LS", INK, None)], sz, col_w)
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
            c.setFont("LS", min(9.5, sz))
            c.drawString(LM, y - lead, dur_str)

        title_segs = [(role, "LSB", INK, None)]
        if org:
            title_segs.append((org, "LS", INK, None))
        title_lines = wrap_segments(title_segs, sz, col_w)
        last_y = draw_rich_lines(c, col_x, y, title_lines, sz, lead)

        for b in bullets:
            by = last_y - lead - item_gap
            b_lines = wrap_segments([(b, "LS", INK, None)], sz, col_w)
            last_y = draw_rich_lines(c, col_x, by, b_lines, sz, lead)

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

    print(f"[{lang}] final baseline y = {last_y:.2f} pt (bottom margin >= {last_y:.2f} pt) -> {out_path}")
    if last_y < 24.0:
        raise RuntimeError(f"[{lang}] overflowed 1-page bottom margin: last_y={last_y:.2f}")

    c.showPage()
    c.save()
    return out_path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    repo_root = os.path.dirname(here)
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(repo_root, "static")
    os.makedirs(out, exist_ok=True)
    register_fonts()
    for lg in ("en", "ru"):
        build(lg, out)
