# -*- coding: utf-8 -*-
"""
Formatting and parsing utilities for Oral Medicine and Radiology Pro Study Suite.
Converts markdown, tables, and formulas into semantic, responsive HTML.
Provides inline SVG icons to completely eliminate Unicode emojis.
"""

import re

# Clean inline SVG Icons (Zero Unicode Emojis)
ICONS = {
    "dashboard": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="7" height="9" x="3" y="3" rx="1"/><rect width="7" height="5" x="14" y="3" rx="1"/><rect width="7" height="9" x="14" y="12" rx="1"/><rect width="7" height="5" x="3" y="16" rx="1"/></svg>',
    "master_answer": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>',
    "layman": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 14c.2-1 .7-1.7 1.5-2.5 1-.9 1.5-2.2 1.5-3.5A6 6 0 0 0 6 8c0 1 .2 2.2 1.5 3.5.7.7 1.3 1.5 1.5 2.5"/><path d="M9 18h6"/><path d="M10 22h4"/></svg>',
    "diagrams": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect width="18" height="18" x="3" y="3" rx="2" ry="2"/><circle cx="9" cy="9" r="2"/><path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/></svg>',
    "viva": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>',
    "quiz": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 6 4 14"/><path d="M12 6v14"/><path d="M8 8v12"/><path d="M4 4v16"/></svg>',
    "check_circle": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>',
    "circle": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"/></svg>',
    "notes": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/></svg>',
    "search": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/></svg>',
    "pdf": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.5 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7.5L14.5 2z"/><polyline points="14 2 14 8 20 8"/><path d="M10 13v-2a1 1 0 0 1 1-1h1a1 1 0 0 1 1 1v2a1 1 0 0 1-1 1h-1a1 1 0 0 1-1-1z"/><path d="M10 18h4"/></svg>',
    "moon": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3a6 6 0 0 0 9 9 9 9 0 1 1-9-9Z"/></svg>',
    "sun": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="4"/><path d="M12 2v2"/><path d="M12 20v2"/><path d="m4.93 4.93 1.41 1.41"/><path d="m17.66 17.66 1.41 1.41"/><path d="M2 12h2"/><path d="M20 12h2"/><path d="m6.34 17.66-1.41 1.41"/><path d="m19.07 4.93-1.41 1.41"/></svg>',
    "medical_cross": '<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2v20M2 12h20"/></svg>',
    "modern_logo": '<svg xmlns="http://www.w3.org/2000/svg" width="30" height="30" viewBox="0 0 512 512"><defs><linearGradient id="portalBg" x1="0%" y1="0%" x2="100%" y2="100%"><stop offset="0%" stop-color="#1d4ed8"/><stop offset="100%" stop-color="#172554"/></linearGradient></defs><rect width="512" height="512" rx="112" fill="url(#portalBg)" stroke="rgba(255,255,255,0.22)" stroke-width="16"/><path d="M256 96 L392 152 V264 C392 346 336 404 256 432 C176 404 120 346 120 264 V152 Z" fill="none" stroke="#3b82f6" stroke-width="24" stroke-linejoin="round"/><path d="M208 260 H304 M256 212 V308" stroke="#bfdbfe" stroke-width="22" stroke-linecap="round"/></svg>',
    "cheat_sheet": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>',
    "chevron_down": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="6 9 12 15 18 9"/></svg>',
    "chevron_right": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"/></svg>',
    "menu": '<svg xmlns="http://www.w3.org/2000/svg" width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="4" x2="20" y1="12" y2="12"/><line x1="4" x2="20" y1="6" y2="6"/><line x1="4" x2="20" y1="18" y2="18"/></svg>',
    "close": '<svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
    "play": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><polygon points="6 4 20 12 6 20 6 4"/></svg>',
    "pause": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4" width="4" height="16" rx="1.5"/><rect x="14" y="4" width="4" height="16" rx="1.5"/></svg>',
    "prev_track": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polygon points="19 20 9 12 19 4 19 20" fill="currentColor"/><line x1="5" y1="19" x2="5" y2="5"/></svg>',
    "next_track": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.3" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 4 15 12 5 20 5 4" fill="currentColor"/><line x1="19" y1="5" x2="19" y2="19"/></svg>',
    "headphones": '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 18v-6a9 9 0 0 1 18 0v6"/><path d="M21 19a2 2 0 0 1-2 2h-1a2 2 0 0 1-2-2v-3a2 2 0 0 1 2-2h3zM3 19a2 2 0 0 0 2 2h1a2 2 0 0 0 2-2v-3a2 2 0 0 0-2-2H3z"/></svg>',
    "volume": '<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M15.54 8.46a5 5 0 0 1 0 7.07"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14"/></svg>',
    "sync": '<svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"><path d="M21.5 2v6h-6M21.34 15.57a10 10 0 1 1-.57-8.38l5.67-5.67"/></svg>',
    "close_sm": '<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round"><line x1="18" y1="6" x2="6" y2="18"/><line x1="6" y1="6" x2="18" y2="18"/></svg>',
    "play_sm": '<svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><polygon points="6 4 20 12 6 20 6 4"/></svg>',
    "pause_sm": '<svg xmlns="http://www.w3.org/2000/svg" width="13" height="13" viewBox="0 0 24 24" fill="currentColor"><rect x="6" y="4" width="4" height="16" rx="1"/><rect x="14" y="4" width="4" height="16" rx="1"/></svg>',
    "stop_sm": '<svg xmlns="http://www.w3.org/2000/svg" width="12" height="12" viewBox="0 0 24 24" fill="currentColor"><rect x="5" y="5" width="14" height="14" rx="2"/></svg>',
    "lock_sm": '<svg xmlns="http://www.w3.org/2000/svg" width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" style="vertical-align: -1px; margin-right: 3px;"><rect x="3" y="11" width="18" height="11" rx="2" ry="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/></svg>'
}

# Precision Sky (#3b82f6) SVG Favicon Data URL
FAVICON_SVG = """data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%20512%20512%22%3E%3Cdefs%3E%3ClinearGradient%20id%3D%22portalBg%22%20x1%3D%220%25%22%20y1%3D%220%25%22%20x2%3D%22100%25%22%20y2%3D%22100%25%22%3E%3Cstop%20offset%3D%220%25%22%20stop-color%3D%22%231d4ed8%22%2F%3E%3Cstop%20offset%3D%22100%25%22%20stop-color%3D%22%23172554%22%2F%3E%3C%2FlinearGradient%3E%3C%2Fdefs%3E%3Crect%20width%3D%22512%22%20height%3D%22512%22%20rx%3D%22112%22%20fill%3D%22url%28%23portalBg%29%22%20stroke%3D%22rgba%28255%2C255%2C255%2C0.22%29%22%20stroke-width%3D%2216%22%2F%3E%3Cpath%20d%3D%22M256%2096%20L392%20152%20V264%20C392%20346%20336%20404%20256%20432%20C176%20404%20120%20346%20120%20264%20V152%20Z%22%20fill%3D%22none%22%20stroke%3D%22%233b82f6%22%20stroke-width%3D%2224%22%20stroke-linejoin%3D%22round%22%2F%3E%3Cpath%20d%3D%22M208%20260%20H304%20M256%20212%20V308%22%20stroke%3D%22%23bfdbfe%22%20stroke-width%3D%2222%22%20stroke-linecap%3D%22round%22%2F%3E%3C%2Fsvg%3E"""


def clean_latex(text: str) -> str:
    """Converts any LaTeX math symbols and backslashes into clean readable Unicode."""
    if not text:
        return ""

    text = re.sub(r'([0-9\.\-\–]+)\^\\circ\\text\{C\}', r'\1°C', text)
    text = re.sub(r'([0-9\.\-\–]+)\^\\circ\s*C', r'\1°C', text)
    text = re.sub(r'([0-9\.\-\–]+)\^\\circ', r'\1°', text)
    text = text.replace(r'^\circ', '°')
    text = text.replace(r'\circ', '°')

    text = text.replace(r'\to', '→')
    text = text.replace(r'\rightarrow', '→')
    text = text.replace(r'\leftarrow', '←')
    text = text.replace(r'\uparrow', '↑')
    text = text.replace(r'\downarrow', '↓')
    text = text.replace(r'\Delta', 'Δ')
    text = text.replace(r'\delta', 'δ')
    text = text.replace(r'\ge', '≥')
    text = text.replace(r'\le', '≤')
    text = text.replace(r'\pm', '±')
    text = text.replace(r'\mu', 'µ')
    text = text.replace(r'\%', '%')
    text = text.replace(r'\_', '_')
    text = text.replace(r'\times', '×')
    text = text.replace(r'\alpha', 'α')
    text = text.replace(r'\beta', 'β')
    text = text.replace(r'\gamma', 'γ')

    text = re.sub(r'\\text\{\s*([^\}]+)\s*\}', r' \1', text)
    text = text.replace('$$', '')
    text = text.replace('$', '')

    text = re.sub(r'(?<![a-zA-Z0-9_\<\>])([<>=≤≥])(\d)', r'\1 \2', text)
    text = re.sub(r'(\d+)(weeks|week|days|day|hours|hour|mins|min|months|month|years|year|mg|mL|mmol|mEq|mmHg|cm|mm|kg|gm)\b', r'\1 \2', text)
    text = re.sub(r'[ \t]{2,}', ' ', text)

    return text.strip()


def format_inline_markdown(text: str) -> str:
    """Parses inline markdown (**bold**, *italics*, subscripts) into clean semantic HTML."""
    if not text:
        return ""
    text = clean_latex(text)
    text = re.sub(r'\*\*(.*?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\*)\*([^\*\n\r]+?)\*(?!\*)', r'<em>\1</em>', text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    return text


def parse_markdown_to_html(md_text: str) -> str:
    """Parses markdown text into clean semantic HTML with responsive tables, preserved numbering, blockquotes, and nested lists."""
    if not md_text:
        return ""

    text = clean_latex(md_text.strip())

    # Pre-process and protect code blocks (``` ... ```)
    code_blocks = {}

    def save_code_block(match):
        raw_code = match.group(1).strip()
        esc = raw_code.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
        key = f"__CODE_BLOCK_{len(code_blocks)}__"
        card = (
            '<div class="clinical-flowchart-card" style="margin: 16px 0; border: 1.5px solid #bae6fd; '
            'border-left: 5px solid #3b82f6; border-radius: 10px; background: #f0f9ff; '
            'padding: 14px 18px; break-inside: avoid; page-break-inside: avoid;">'
            '<div class="flowchart-header" style="font-size: 8pt; font-weight: 700; text-transform: uppercase; '
            'letter-spacing: 1.2px; color: #1d4ed8; margin-bottom: 8px; display: flex; align-items: center; gap: 6px;">'
            '<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M12 2v20M2 12h20"/></svg>'
            'CLINICAL ALGORITHM / SCHEMATIC FLOWCHART</div>'
            f'<pre class="flowchart-pre" style="margin: 0; font-family: \'JetBrains Mono\', monospace; font-size: 8pt; '
            f'line-height: 1.45; overflow-x: auto; color: #172554; white-space: pre; background: transparent; border: none; padding: 0;"><code>{esc}</code></pre>'
            '</div>'
        )
        code_blocks[key] = card
        return f"\n\n{key}\n\n"

    text = re.sub(r'```(?:[a-zA-Z0-9_\-]+)?\n?([\s\S]*?)```', save_code_block, text)

    lines = text.split("\n")
    output = []

    in_table = False
    table_lines = []
    in_ul = False
    in_ol = False
    in_nested_ul = False

    def close_lists():
        nonlocal in_ul, in_ol, in_nested_ul
        res = []
        if in_nested_ul:
            res.append("</ul>")
            in_nested_ul = False
        if in_ul:
            res.append("</ul>")
            in_ul = False
        if in_ol:
            res.append("</ol>")
            in_ol = False
        return res

    def flush_table():
        nonlocal table_lines
        if len(table_lines) < 2:
            table_lines = []
            return ""

        headers = [c.strip() for c in table_lines[0].split("|")[1:-1]]
        start_row = 1
        if len(table_lines) > 1 and "---" in table_lines[1]:
            start_row = 2

        t_html = ['<div class="table-responsive"><table class="data-table"><thead><tr>']
        for h in headers:
            t_html.append(f'<th>{format_inline_markdown(h)}</th>')
        t_html.append('</tr></thead><tbody>')

        for r_line in table_lines[start_row:]:
            if not r_line.strip() or "|" not in r_line:
                continue
            cols = [c.strip() for c in r_line.split("|")[1:-1]]
            t_html.append('<tr>')
            for c in cols:
                t_html.append(f'<td>{format_inline_markdown(c)}</td>')
            t_html.append('</tr>')

        t_html.append('</tbody></table></div>')
        table_lines = []
        return "".join(t_html)

    for line in lines:
        s_line = line.strip()

        if s_line.startswith("__CODE_BLOCK_") and s_line.endswith("__"):
            if in_table:
                in_table = False
                output.append(flush_table())
            output.extend(close_lists())
            output.append(code_blocks.get(s_line, ""))
            continue

        if s_line.startswith("|") and s_line.endswith("|"):
            output.extend(close_lists())
            in_table = True
            table_lines.append(s_line)
            continue
        elif in_table:
            in_table = False
            output.append(flush_table())

        if not s_line:
            continue

        # Blockquote (verbatim textbook/GPT definition box)
        if s_line.startswith("> "):
            output.extend(close_lists())
            q_text = format_inline_markdown(s_line[2:].strip())
            output.append(
                '<blockquote style="margin: 10px 0; padding: 10px 14px; background: #f0f9ff; '
                f'border-left: 4px solid #3b82f6; border-radius: 0 6px 6px 0; color: #172554;">{q_text}</blockquote>'
            )
            continue

        ol_match = re.match(r'^(\d+)\.\s+(.*)$', s_line)
        if ol_match:
            num = ol_match.group(1)
            if in_nested_ul:
                output.append("</ul>")
                in_nested_ul = False
            if in_ul:
                output.append("</ul>")
                in_ul = False
            if not in_ol:
                output.append(f'<ol class="content-list-ordered" start="{num}">')
                in_ol = True
            content = format_inline_markdown(ol_match.group(2).strip())
            output.append(f'<li value="{num}">{content}</li>')
            continue

        if s_line.startswith("- ") or s_line.startswith("* "):
            content = format_inline_markdown(s_line[2:].strip())
            if in_ol:
                if not in_nested_ul:
                    output.append('<ul class="content-list nested-list" style="margin-top: 4px; margin-bottom: 8px; padding-left: 20px;">')
                    in_nested_ul = True
                output.append(f'<li>{content}</li>')
                continue
            else:
                if not in_ul:
                    output.append('<ul class="content-list">')
                    in_ul = True
                output.append(f'<li>{content}</li>')
                continue

        output.extend(close_lists())

        if s_line.startswith("#### "):
            h_text = format_inline_markdown(s_line[5:].strip())
            output.append(f'<h5 class="sub-heading">{h_text}</h5>')
            continue
        elif s_line.startswith("### "):
            h_text = format_inline_markdown(s_line[4:].strip())
            output.append(f'<h4 class="sub-heading">{h_text}</h4>')
            continue
        elif s_line.startswith("## "):
            h_text = format_inline_markdown(s_line[3:].strip())
            output.append(f'<h3 class="section-title">{h_text}</h3>')
            continue

        p_text = format_inline_markdown(s_line)
        output.append(f'<p class="content-para">{p_text}</p>')

    if in_table:
        output.append(flush_table())
    output.extend(close_lists())

    return "\n".join(output)
