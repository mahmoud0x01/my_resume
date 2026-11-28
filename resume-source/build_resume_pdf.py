#!/usr/bin/env python3
"""Builds the single-column ReportLab resume PDFs (EN + RU) with a headline under the name.

Usage:  python3 build_resume_pdf.py [output_dir]
Output: Mahmoud_Ouf_Offensive_Security_Engineer_Resume.pdf and Mahmoud_Ouf_Offensive_Security_Engineer_Resume_RU.pdf
Layout numbers were measured from the original EN PDF (A4, 55pt side margins,
Arial 29.5 / 17.4 / 11.7 / 11.1 pt). Sections flow across pages automatically.
"""
import os
import sys

from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

W, H = 595.2756, 841.8898
LM = 55.0
TEXT_W = W - 2 * LM
DARK = (0.12549, 0.129412, 0.141176)
GREY = (0.411765, 0.411765, 0.411765)
BLUE = (0.0, 0.352941, 0.780392)
BASE = 0.788  # baseline offset from text "top" as a fraction of font size

S_NAME, S_HEAD, S_H2, S_H3, S_BODY = 29.5, 13.0, 17.4, 11.7, 11.1
LEAD = 15.5
HEAD_DY = 24.0       # headline pushes the contact block down by this much
PAGE_TOP = 46.1      # first title on pages 2+
BOTTOM = 800.0       # lowest allowed text bottom
SEC_GAP = 34.0       # last line of a section -> next section title
BLOCK_GAP = 22.0     # last line of a block -> next block title
PARA_GAP = 21.0      # paragraph step
T_OFF = 30.0         # section title -> first line
LAB_GAP = LEAD + 4.0  # step between Red Team training items
GROUP_GAP = LEAD + 4.0

FONT_SETS = [
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
    ("/Library/Fonts/Arial.ttf", "/Library/Fonts/Arial Bold.ttf"),
    ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
     "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"),
]


def register_fonts():
    for reg, bold in FONT_SETS:
        if os.path.exists(reg) and os.path.exists(bold):
            pdfmetrics.registerFont(TTFont("R", reg))
            pdfmetrics.registerFont(TTFont("B", bold))
            return
    sys.exit("No Arial/Liberation Sans font found")


CONTENT = {
    "en": {
        "file": "Mahmoud_Ouf_Offensive_Security_Engineer_Resume.pdf",
        "title": "Mahmoud Ouf | Resume",
        "name": "Mahmoud Ouf",
        "headline": "Offensive Security Engineer | Penetration Testing & Red Teaming",
        "location": "Egypt",
        "h_summary": "Summary",
        "summary": "Cybersecurity engineer focused on application security and offensive security. Top 0.55% on "
                   "Hack The Box; 20+ Bugcrowd Hall of Fame acknowledgments, including Verisign, DigitalOcean, "
                   "Pinterest, and Dell, for vulnerabilities found and fixed in production. Hands-on experience in "
                   "penetration testing, vulnerability research, web cache-attack research, and SOC fundamentals. "
                   "Holds CNSP, Blue Team Junior Analyst, and Jr Penetration Tester credentials.",
        "h_skills": "Skills",
        "skills": [
            ("Offensive:", "Penetration Testing, Bug Bounty, Privilege Escalation, Active Directory, Kerberos, BloodHound"),
            ("AppSec:", "OWASP Top 10, Web/API Security, Vulnerability Research, Web Cache Attacks"),
            ("Defensive/SOC:", "SOC Fundamentals, Threat Intelligence, Detection Coverage Analysis, SIEM (ELK), MITRE ATT&CK"),
            ("Tools/Platforms:", "Burp Suite, Nmap, Metasploit, Wireshark, Impacket, Linux, Windows, TCP/IP"),
            ("Programming Languages:", "Python, Bash, C/C++, Assembly"),
        ],
        "h_exp": "Experience",
        "exp": [
            ("Penetration Testing & Application Security Intern", "Bastion Security", "Jul 2024 - Sep 2024 (3 mos)",
             ["Completed internship track, including company-led lectures, CTF challenges and laboratory "
              "work on vulnerability exploitation.",
              "Conducted a research project analyzing web application cache-attack techniques.",
              "Ranked Top 5 of 100 in internal penetration-testing and privilege-escalation challenges."]),
            ("Software Engineer Intern", "National Research Tomsk State University", "2025 - 2026 (1 yr)",
             ["Delivered 2 MVPs + 12 diagrams (UML/SDLC) and used them to document system behavior and make "
              "findings reproducible."]),
        ],
        "h_edu": "Education",
        "edu": ("Tomsk State University", "B.Sc. \u2022 Software Engineering \u2022 2022 - 2026"),
        "h_cert": "Licenses & certifications",
        "certs": [
            ("Certified Network Security Practitioner (CNSP)", " - The SecOps Group", "Issued 2026", "Credential ID 11896945"),
            ("Blue Team Junior Analyst", " - SecurityBlue Team", "Issued 2023", None),
            ("Cyber Threat Intelligence", " - IBM", "Issued 2023", None),
            ("Jr Penetration Tester", " - TryHackMe", "Issued 2024", None),
        ],
        "h_labs": "Red Team training",
        "labs_head": "Self-directed operator training",
        "labs_sub": "2026",
        "labs": ["Completed applied assessments: web/API authorization retest report, hybrid AD + Entra ID "
                 "identity evidence analysis, purple-team detection scorecard.",
                 "Practiced red team scoping, rules of engagement and deconfliction; assumed-breach exercise "
                 "design."],
        "h_honors": "Honors & awards",
        "honors": [
            ("Bug Bounty Hall of Fame", " - Bugcrowd",
             "20+ acknowledgments via Bugcrowd (bugcrowd.com/h/mahmoud_adel). Named programs include Verisign $1,000 "
             "CSRF leading to Account Takeover (DomainScope OAuth state, Apr 2018), DigitalOcean (Apr 2019), "
             "Pinterest & Dell (2018). Critical"),
            ("Hack The Box Top 0.55% Pro Hacker", " - Hack The Box (verified badges)", None),
            ("TryHackMe Top 1%", " - TryHackMe (@iamkernel)", None),
            ("Bastion internal CTF Top 5/100", " - Bastion Security", None),
        ],
        "h_lang": "Languages",
        "lang": "Arabic (Native) \u2022 English (C2, Proficient) \u2022 Russian (C1, Advanced)",
    },
    "ru": {
        "file": "Mahmoud_Ouf_Offensive_Security_Engineer_Resume_RU.pdf",
        "title": "Махмуд Оуф | Резюме",
        "name": "Махмуд Оуф",
        "headline": "Инженер по наступательной безопасности | Пентест и Red Teaming",
        "location": "Египет",
        "h_summary": "О себе",
        "summary": "Инженер по кибербезопасности, специализирующийся на безопасности приложений и наступательной "
                   "безопасности. Топ 0,55% на Hack The Box; 20+ отметок в Bugcrowd Hall of Fame, включая Verisign, "
                   "DigitalOcean, Pinterest и Dell, за уязвимости, найденные и устранённые в продакшене. Практический "
                   "опыт в тестировании на проникновение, исследовании уязвимостей, исследовании атак на веб-кэш и "
                   "основах SOC. Имею сертификаты CNSP, Blue Team Junior Analyst и Jr Penetration Tester.",
        "h_skills": "Навыки",
        "skills": [
            ("Наступательная безопасность:", "Тестирование на проникновение, Bug Bounty, Повышение привилегий, "
                                             "Active Directory, Kerberos, BloodHound"),
            ("Безопасность приложений:", "OWASP Top 10, Безопасность Web/API, Исследование уязвимостей, Атаки на веб-кэш"),
            ("Защита/SOC:", "Основы SOC, Threat Intelligence, Анализ покрытия детектирования, SIEM (ELK), MITRE ATT&CK"),
            ("Инструменты и платформы:", "Burp Suite, Nmap, Metasploit, Wireshark, Impacket, Linux, Windows, TCP/IP"),
            ("Языки программирования:", "Python, Bash, C/C++, Assembly"),
        ],
        "h_exp": "Опыт работы",
        "exp": [
            ("Стажёр: Тестирование на проникновение и Безопасность приложений", "Bastion Security",
             "июл. 2024 – сент. 2024 (3 мес.)",
             ["Прошёл стажировочный трек: лекции компании, CTF-задания и лабораторные работы по "
              "эксплуатации уязвимостей.",
              "Провёл исследовательский проект по анализу техник атак на кэширование веб-приложений.",
              "Занял 5-е место из 100 во внутренних соревнованиях по тестированию на проникновение и повышению "
              "привилегий."]),
            ("Стажёр — инженер-программист", "Национальный исследовательский Томский государственный университет",
             "2025 – 2026 (1 г.)",
             ["Разработал 2 MVP и 12 диаграмм (UML/SDLC) и использовал их для документирования поведения системы "
              "и воспроизводимости результатов."]),
        ],
        "h_edu": "Образование",
        "edu": ("Томский государственный университет", "Бакалавр \u2022 Программная инженерия \u2022 2022 – 2026"),
        "h_cert": "Лицензии и сертификаты",
        "certs": [
            ("Certified Network Security Practitioner (CNSP)", " — The SecOps Group", "Выдан в 2026 году",
             "ID сертификата 11896945"),
            ("Blue Team Junior Analyst", " — SecurityBlue Team", "Выдан в 2023 году", None),
            ("Cyber Threat Intelligence", " — IBM", "Выдан в 2023 году", None),
            ("Jr Penetration Tester", " — TryHackMe", "Выдан в 2024 году", None),
        ],
        "h_labs": "Обучение Red Team",
        "labs_head": "Самостоятельная подготовка оператора",
        "labs_sub": "2026",
        "labs": ["Выполнил прикладные оценки: отчёт о повторном тестировании авторизации веб/API, анализ "
                 "доказательств гибридной идентификации (AD + Entra ID), оценочная карта покрытия детектирования "
                 "Purple Team.",
                 "Отработал определение области работ Red Team, правила проведения (Rules of Engagement) и "
                 "деконфликтинг; проектирование учений с допущением компрометации (assumed breach)."],
        "h_honors": "Награды и достижения",
        "honors": [
            ("Bug Bounty Hall of Fame", " — Bugcrowd",
             "20+ отметок через Bugcrowd (bugcrowd.com/h/mahmoud_adel). Среди программ: Verisign — $1\u00a0000 "
             "за CSRF, приведший к захвату аккаунта (OAuth state в DomainScope, апр. 2018), DigitalOcean "
             "(апр. 2019), Pinterest и Dell (2018). Критично"),
            ("Топ 0,55% Pro Hacker", " — Hack The Box (подтверждённые бейджи)", None),
            ("Топ 1%", " — TryHackMe (@iamkernel)", None),
            ("Топ 5 из 100 на внутреннем CTF", " — Bastion Security", None),
        ],
        "h_lang": "Языки",
        "lang": "Арабский (родной) \u2022 Английский (C2, свободное владение) \u2022 Русский (C1, продвинутый)",
    },
}


def wrap(text, font, size, width, first_width=None):
    words, lines, cur = text.split(" "), [], ""
    limit = first_width if first_width else width
    for w in words:
        trial = w if not cur else cur + " " + w
        if pdfmetrics.stringWidth(trial, font, size) <= limit or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur, limit = w, width
    if cur:
        lines.append(cur)
    return lines


def layout_paras(paragraphs, gap=None):
    """Return ([(offset, line)], offset_of_last_line) for paragraphs starting at offset 0."""
    gap = PARA_GAP if gap is None else gap
    out, last = [], 0.0
    for i, p in enumerate(paragraphs):
        start = last + gap if i else 0.0
        for j, line in enumerate(wrap(p, "R", S_BODY, TEXT_W)):
            last = start + j * LEAD
            out.append((last, line))
    return out, last


def layout_skills(groups):
    """Return ([(offset, label_or_None, line)], last_offset). Label is drawn bold before the first line."""
    out, last, pos = [], 0.0, 0.0
    for i, (label, text) in enumerate(groups):
        pos = last + GROUP_GAP if i else 0.0
        lw = pdfmetrics.stringWidth(label + " ", "B", S_BODY)
        for j, line in enumerate(wrap(text, "R", S_BODY, TEXT_W, TEXT_W - lw)):
            last = pos + j * LEAD
            out.append((last, label if j == 0 else None, line))
    return out, last


class Doc:
    def __init__(self, path, title):
        self.c = canvas.Canvas(path, pagesize=(W, H))
        self.c.setTitle(title)
        self.c.setAuthor("Mahmoud Ouf")

    def text(self, x, top, s, font="R", size=S_BODY, color=DARK):
        self.c.setFillColorRGB(*color)
        self.c.setFont(font, size)
        self.c.drawString(x, H - top - size * BASE, s)

    def envelope(self, x, top):
        c = self.c
        c.setStrokeColorRGB(*DARK)
        c.setLineWidth(0.92)
        y = H - top
        c.rect(x + 0.7, y - 7.4, 8.6, 6.6, stroke=1, fill=0)
        p = c.beginPath()
        p.moveTo(x + 0.7, y - 0.8)
        p.lineTo(x + 5.0, y - 4.6)
        p.lineTo(x + 9.3, y - 0.8)
        c.drawPath(p, stroke=1, fill=0)

    def chain(self, x, top):
        c = self.c
        c.saveState()
        c.setStrokeColorRGB(*BLUE)
        c.setLineWidth(0.92)
        c.translate(x + 4.6, H - top - 4.2)
        c.rotate(45)
        c.roundRect(-4.6, -1.5, 5.4, 3.0, 1.5, stroke=1, fill=0)
        c.roundRect(-0.8, -1.5, 5.4, 3.0, 1.5, stroke=1, fill=0)
        c.restoreState()

    def link(self, x, top, s, url, font="B", size=S_BODY):
        w = pdfmetrics.stringWidth(s, font, size)
        self.c.linkURL(url, (x, H - top - size, x + w, H - top + 1), relative=0)

    def section_title(self, top, s):
        self.text(LM, top, s, "B", S_H2)

    def title_line(self, top, bold, suffix=""):
        self.text(LM, top, bold, "B", S_H3)
        if suffix:
            self.text(LM + pdfmetrics.stringWidth(bold, "B", S_H3), top, suffix, "R", S_H3)

    def paras(self, top, paragraphs, gap=None):
        items, last = layout_paras(paragraphs, gap)
        for off, line in items:
            self.text(LM, top + off, line)
        return top + last

    def skills(self, top, groups):
        items, last = layout_skills(groups)
        for off, label, line in items:
            x = LM
            if label:
                self.text(LM, top + off, label, "B", S_BODY)
                x = LM + pdfmetrics.stringWidth(label + " ", "B", S_BODY)
            self.text(x, top + off, line)
        return top + last


def build(lang, outdir):
    d = CONTENT[lang]
    doc = Doc(os.path.join(outdir, d["file"]), d["title"])
    state = {"y": 0.0}

    def ensure(top, extent):
        """Start a new page if a block whose last line sits `extent` below `top` would not fit."""
        if top + extent + 12.0 > BOTTOM:
            doc.c.showPage()
            return PAGE_TOP
        return top

    # ---------- header ----------
    doc.text(LM, 48.2, d["name"], "R", S_NAME)
    doc.text(LM, 86.5, d["headline"], "B", S_HEAD)
    dy = HEAD_DY - 21.1  # location line removed, so the contact block moves back up
    rows = [
        (117.9 + dy, "env", "contact@mahmoudouf.com", "mailto:contact@mahmoudouf.com", "R", DARK),
        (138.4 + dy, "lnk", "linkedin.com/in/mahmoud0x01", "https://www.linkedin.com/in/mahmoud0x01", "B", BLUE),
        (158.9 + dy, "lnk", "t.me/rdmsr", "https://t.me/rdmsr", "B", BLUE),
    ]
    for top, icon, label, url, font, col in rows:
        (doc.envelope if icon == "env" else doc.chain)(LM, top + 1)
        doc.text(70.0, top, label, font, S_BODY, col)
        doc.link(70.0, top, label, url, font)
    for top, label, url in [(117.9 + dy, "mahmoudouf.com", "https://mahmoudouf.com"),
                            (138.4 + dy, "github.com/mahmoud0x01", "https://github.com/mahmoud0x01")]:
        doc.chain(296.3, top + 1)
        doc.text(311.3, top, label, "B", S_BODY, BLUE)
        doc.link(311.3, top, label, url)

    # ---------- Summary ----------
    top = 202.6 + dy
    doc.section_title(top, d["h_summary"])
    last = doc.paras(top + 32.7, [d["summary"]])

    # ---------- Skills ----------
    top = last + 38.3
    _, ext = layout_skills(d["skills"])
    top = ensure(top, T_OFF + ext)
    doc.section_title(top, d["h_skills"])
    last = doc.skills(top + T_OFF, d["skills"])

    # ---------- Languages (spoken) ----------
    top = ensure(last + SEC_GAP, T_OFF)
    doc.section_title(top, d["h_lang"])
    last = doc.paras(top + T_OFF, [d["lang"]])

    # ---------- Experience ----------
    top = last + SEC_GAP
    _, ext0 = layout_paras(d["exp"][0][3])
    top = ensure(top, T_OFF + 52.1 + ext0)
    doc.section_title(top, d["h_exp"])
    y = top + T_OFF
    for i, (role, org, date, bullets) in enumerate(d["exp"]):
        _, ext = layout_paras(bullets)
        if i:
            y = last + 29.7
            y2 = ensure(y, 52.1 + ext)
            if y2 != y:
                y = y2
        doc.text(LM, y, role, "B", S_H3)
        doc.text(LM, y + 15.9, org, "R", S_H3)
        doc.text(LM, y + 31.6, date, "R", S_BODY, GREY)
        last = doc.paras(y + 52.1, bullets)

    # ---------- Education ----------
    top = ensure(last + SEC_GAP, T_OFF + 22.8)
    doc.section_title(top, d["h_edu"])
    doc.text(LM, top + T_OFF, d["edu"][0], "B", S_H3)
    doc.text(LM, top + (T_OFF + 22.8), d["edu"][1])
    last = top + (T_OFF + 22.8)

    # ---------- Licenses & certifications ----------
    top = ensure(last + SEC_GAP, T_OFF + 15.7)
    doc.section_title(top, d["h_cert"])
    y = top + T_OFF
    last = y
    prev_two = False
    for i, (bold, suffix, issued, extra) in enumerate(d["certs"]):
        if i:
            y = ensure(last + (BLOCK_GAP if prev_two else 19.5), 15.7)
        doc.title_line(y, bold, suffix)
        if extra:
            last = y + 15.7
            doc.text(LM, last, issued, "R", S_BODY, GREY)
            x = LM + pdfmetrics.stringWidth(issued, "R", S_BODY)
            doc.text(x, last, " \u00b7 ", "R", S_BODY, GREY)
            x += pdfmetrics.stringWidth(" \u00b7 ", "R", S_BODY)
            doc.text(x, last, extra)
        else:
            last = y
            x = LM + pdfmetrics.stringWidth(bold, "B", S_H3) + pdfmetrics.stringWidth(suffix, "R", S_H3)
            doc.text(x, y + 0.47, " \u00b7 " + issued, "R", S_BODY, GREY)
        prev_two = bool(extra)

    # ---------- Red Team training ----------
    top = last + SEC_GAP
    _, ext = layout_paras(d["labs"], LAB_GAP)
    top = ensure(top, T_OFF + 20.5 + ext)
    doc.section_title(top, d["h_labs"])
    y = top + T_OFF
    doc.text(LM, y, d["labs_head"], "B", S_H3)
    hx = LM + pdfmetrics.stringWidth(d["labs_head"], "B", S_H3)
    doc.text(hx, y + 0.47, " \u00b7 " + d["labs_sub"], "R", S_BODY, GREY)
    last = doc.paras(y + 20.5, d["labs"], LAB_GAP)

    # ---------- Honors & awards ----------
    top = ensure(last + SEC_GAP, T_OFF + 15.7)
    doc.section_title(top, d["h_honors"])
    y = top + T_OFF
    last = y
    for i, (bold, suffix, body) in enumerate(d["honors"]):
        _, ext = layout_paras([body]) if body else (None, 0.0)
        if i:
            y = ensure(last + BLOCK_GAP, 15.7 + ext if body else 0.0)
        doc.title_line(y, bold, suffix)
        last = y
        if body:
            last = doc.paras(y + 15.7, [body])

    doc.c.showPage()
    doc.c.save()
    return os.path.join(outdir, d["file"])


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "headline-build")
    os.makedirs(out, exist_ok=True)
    register_fonts()
    for lg in ("en", "ru"):
        print(build(lg, out))
