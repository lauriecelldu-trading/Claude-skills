#!/usr/bin/env python3
"""Turn one brief.json into brief.html (email), brief.txt and whatsapp.txt.

Usage: python3 build_brief.py brief.json output_folder
Risk per contract, reward to risk, position size and verdict are calculated here,
never typed in. Standard library only.
"""
import json
import math
import sys
from html import escape as e
from pathlib import Path

GOLD, TEXT, SOFT, LINE = "#C9A961", "#F5F5F5", "#A3A3A3", "#262626"
GAIN, LOSS, WATCH = "#5A9B7A", "#D07A7A", "#D9963A"
MONO = "font-family:'Courier New',monospace;"


def num(x):
    return f"{x:,.2f}".rstrip("0").rstrip(".") if x % 1 else f"{x:,.0f}"


def price(x):
    return f"{x:,.2f}" if x % 1 or abs(x) < 1000 else f"{x:,.0f}"


def score_idea(i, limits):
    """Check the levels make sense, then add the calculated fields."""
    side = {"LONG": 1, "SHORT": -1}[i["dir"].upper()]
    risk_pts = (i["entry"] - i["stop"]) * side
    reward_pts = (i["target"] - i["entry"]) * side
    if risk_pts <= 0 or reward_pts <= 0:
        raise ValueError(f"{i['ticker']}: stop or target is on the wrong side of entry")
    if "target1" in i and not 0 < (i["target1"] - i["entry"]) * side <= reward_pts:
        raise ValueError(f"{i['ticker']}: target 1 must sit between entry and target 2")
    i["points"] = round(risk_pts, 4)
    i["risk_each"] = round(risk_pts * i["point_value"], 2)
    i["rr"] = round(reward_pts / risk_pts, 4)
    i["max_contracts"] = math.floor(limits["max_risk"] / i["risk_each"] + 1e-9)
    size = i.get("contracts", i["max_contracts"])
    if size > i["max_contracts"]:
        raise ValueError(f"{i['ticker']}: {size} contracts is over the risk limit")
    i["size"], i["risk"] = size, round(size * i["risk_each"], 2)
    if i["max_contracts"] < 1:
        i["verdict"] = "SKIP"
    elif i["score"] >= limits["min_score"] and i["rr"] >= limits["min_rr"]:
        i["verdict"] = "SET LIMIT"
    else:
        i["verdict"] = "WATCH ONLY"
    return i


def section(title, body, colour=GOLD):
    return (f'<tr><td style="padding:26px 24px;border-bottom:1px solid {LINE};">'
            f'<h2 style="margin:0 0 16px;font-size:12px;line-height:1.4;font-weight:700;letter-spacing:.12em;'
            f'text-transform:uppercase;color:{colour};">{e(title)}</h2>{body}</td></tr>')


def table(rows):
    return f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0">{rows}</table>'


def para(text, colour=TEXT, size=16):
    return f'<p style="margin:0 0 14px;font-size:{size}px;line-height:1.65;color:{colour};">{e(text)}</p>'


def pair(label, value, colour=TEXT):
    return (f'<tr><td style="padding:10px 8px 10px 0;border-bottom:1px solid {LINE};font-size:14px;color:{SOFT};">{e(label)}</td>'
            f'<td align="right" style="padding:10px 0;border-bottom:1px solid {LINE};font-size:15px;font-weight:700;'
            f'color:{colour};">{e(value)}</td></tr>')


def build_html(b):
    lim, ideas = b["limits"], b["ideas"]
    arrows = {"LONG": ("↑", GAIN), "SHORT": ("↓", LOSS), "NEUTRAL": ("→", SOFT)}
    vcol = {"SET LIMIT": GOLD, "WATCH ONLY": WATCH, "SKIP": LOSS}
    out = [f'<tr><td style="padding:30px 24px 24px;border-bottom:1px solid {LINE};">'
           f'<p style="margin:0 0 8px;font-size:12px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{GOLD};">'
           f'{e(b["brand"])} &nbsp;·&nbsp; <span style="white-space:nowrap;">{e(b["label"])}</span></p>'
           f'<h1 style="margin:0;font-size:28px;line-height:1.2;color:{TEXT};">{e(b["title"])}</h1>'
           f'<p style="margin:8px 0 0;font-size:14px;color:{SOFT};">{e(b["date"])}<br>Prices checked {e(b["checked"])}</p></td></tr>']
    out.append(section("🌍 Macro context", "".join(para(p) for p in b["macro"])))
    cal = "".join(
        f'<tr><td style="padding:12px 0;border-bottom:1px solid {LINE};">'
        f'<span style="font-size:13px;color:{SOFT};">{e(t)}</span><br>'
        f'<span style="font-size:15px;line-height:1.5;color:{TEXT};">{e(ev)}</span></td>'
        f'<td align="right" width="92" style="padding:12px 0 12px 10px;border-bottom:1px solid {LINE};font-size:13px;'
        f'font-weight:700;color:{GOLD};">{e(tag)}</td></tr>' for t, ev, tag in b["calendar"])
    out.append(section("📅 Calendar", table(cal)))
    look = ""
    for o in b["outlook"]:
        a, c = arrows[o["bias"].upper()]
        look += (f'<tr><td style="padding:14px 0;border-bottom:1px solid {LINE};">'
                 f'<p style="margin:0 0 4px;font-size:16px;font-weight:700;color:{TEXT};"><span style="color:{GOLD};">{e(o["ticker"])}</span>'
                 f' &nbsp;<span style="color:{c};">{a} {e(o["bias"].upper())}</span> &nbsp;{e(o["price"])}</p>'
                 f'<p style="margin:0;font-size:14px;line-height:1.55;color:{SOFT};">{e(o["note"])}</p></td></tr>')
    out.append(section("🎯 Instrument outlook", table(look)))
    cards = ""
    for i in ideas:
        d = GAIN if i["dir"].upper() == "LONG" else LOSS
        cells = "".join(
            f'<td width="25%" style="padding-top:8px;"><span style="font-size:12px;color:{SOFT};">{k}</span><br>'
            f'<span style="font-size:14px;font-weight:700;color:{c};{MONO}">{e(v)}</span></td>'
            for k, v, c in (("Entry", price(i["entry"]), TEXT), ("Stop", price(i["stop"]), LOSS),
                            ("Target", price(i["target"]), GAIN), ("R:R", f'{i["rr"]:.1f}:1', GOLD)))
        cards += (f'<tr><td style="padding:14px 0;border-bottom:1px solid {LINE};">'
                  + table(f'<tr><td style="font-size:15px;font-weight:700;color:{GOLD};">{e(i["ticker"])} '
                          f'<span style="color:{d};">{e(i["dir"].upper())}</span> '
                          f'<span style="color:{TEXT};">{i["score"]:.1f}/10</span></td>'
                          f'<td align="right" style="font-size:13px;font-weight:700;color:{vcol[i["verdict"]]};">{i["verdict"]}</td></tr>')
                  + table(f"<tr>{cells}</tr>") + "</td></tr>")
    rule = (f'Below {lim["min_score"]:.1f} means no trade. Most to risk per trade: ${num(lim["max_risk"])}. '
            f'Reward to risk of at least {num(lim["min_rr"])}:1. {b.get("price_note", "")}').strip()
    out.append(section("📊 Trade scorecard", table(cards) + f'<p style="margin:14px 0 0;font-size:13px;line-height:1.6;color:{SOFT};">{e(rule)}</p>'))
    f = b.get("featured")
    if f:
        i = next(x for x in ideas if x["ticker"] == f["ticker"])
        targets = " / ".join(price(i[k]) for k in ("target1", "target") if k in i)
        unit = "contract" if i["size"] == 1 else "contracts"
        rows = (pair("Entry", price(i["entry"])) + pair("Stop loss", price(i["stop"]), LOSS) + pair("Targets", targets, GAIN)
                + pair("Size", f'{i["size"]} {unit}') + pair("Risk", f'${num(i["risk"])}')
                + pair("Reward to risk", f'{i["rr"]:.1f}:1 at final target', GOLD))
        out.append(section("⚡ Trade idea of the day",
                           f'<h3 style="margin:0 0 10px;font-size:20px;line-height:1.3;color:{TEXT};">{e(f["title"])}</h3>'
                           + para(f["thesis"], SOFT, 15) + table(rows)
                           + f'<div style="margin-top:18px;padding:14px 16px;background:#1F1414;border:1px solid #4A2A2A;border-radius:10px;">'
                             f'<p style="margin:0 0 4px;font-size:12px;font-weight:700;letter-spacing:.08em;color:{LOSS};">WRONG IF</p>'
                             f'<p style="margin:0;font-size:14px;line-height:1.55;color:{TEXT};">{e(f["wrong_if"])}</p></div>'))
    else:
        out.append(section("⚡ Trade idea of the day", para(b["no_trade"])))
    out.append(section("🔬 Strategy insight", f'<h3 style="margin:0 0 10px;font-size:18px;color:{TEXT};">{e(b["insight"][0])}</h3>' + para(b["insight"][1], SOFT, 15)))
    out.append(section("⚠️ Biggest risk", para(b["biggest_risk"]), LOSS))
    link = "".join(f'<p style="margin:0 0 10px;font-size:14px;"><a href="{e(u, quote=True)}" style="color:{GOLD};">{e(t)}</a></p>'
                   for t, u in b.get("links", []))
    out.append(f'<tr><td style="padding:24px;background:#0F0F0F;">{link}<p style="margin:0;font-size:13px;line-height:1.6;color:{SOFT};">'
               f'{e(b["disclaimer"])}<br>Sources: {e(b["sources"])}</p></td></tr>')
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{e(b["title"])}, {e(b["date"])}</title></head><body style="margin:0;background:#0A0A0A;font-family:\'Helvetica Neue\',Helvetica,Arial,sans-serif;">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#0A0A0A"><tr><td align="center" style="padding:16px 8px;">'
            f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#141414" style="max-width:600px;text-align:left;border:1px solid {LINE};">'
            + "".join(out) + "</table></td></tr></table></body></html>")


def build_whatsapp(b):
    w = b["whatsapp"]
    lines = [f'☀️ *{b["title"]}*', b["date"], "", f'🌍 *Mood:* {w["mood"]}', ""]
    for ticker, text in w["markets"]:
        lines += [f"*{ticker}:* {text}", ""]
    lines += [f'📅 *Key event:* {w["event"]}', "", f'💭 *Mindset:* {w["mindset"]}']
    for text, url in b.get("links", []):
        lines += ["", f"🔗 {text}:", url]
    return "\n".join(lines + ["", "Education only, not financial advice.", ""])


def build_text(b):
    t = [b["title"], b["date"], f'Prices checked {b["checked"]}', "", "MACRO CONTEXT", *b["macro"], "", "CALENDAR"]
    t += [f"{a}: {x} ({y})" for a, x, y in b["calendar"]] + ["", "OUTLOOK"]
    t += [f'{o["ticker"]} {o["bias"]} {o["price"]}: {o["note"]}' for o in b["outlook"]] + ["", "SCORECARD"]
    t += [f'{i["ticker"]} {i["dir"]} {i["score"]:.1f}/10, entry {price(i["entry"])}, stop {price(i["stop"])}, '
          f'target {price(i["target"])}, {i["rr"]:.1f}:1, {i["verdict"]}' for i in b["ideas"]]
    f = b.get("featured")
    t += ["", "TRADE IDEA", *([f["title"], f["thesis"], "Wrong if: " + f["wrong_if"]] if f else [b["no_trade"]])]
    t += ["", "BIGGEST RISK", b["biggest_risk"], "", b["disclaimer"], "Sources: " + b["sources"], ""]
    return "\n".join(t)


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    b = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    b["ideas"] = [score_idea(i, b["limits"]) for i in b["ideas"]]
    f = b.get("featured")
    if f:
        match = [i for i in b["ideas"] if i["ticker"] == f["ticker"]]
        if not match or match[0]["verdict"] != "SET LIMIT":
            sys.exit("The featured idea does not meet the bar. Remove it and fill in no_trade.")
    elif not b.get("no_trade"):
        sys.exit("Add a featured idea, or say why there is no trade in no_trade.")
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    for name, make in (("brief.html", build_html), ("brief.txt", build_text), ("whatsapp.txt", build_whatsapp)):
        (out / name).write_text(make(b), encoding="utf-8")
    for i in b["ideas"]:
        print(f'{i["ticker"]}: {i["points"]:g} pts x ${i["point_value"]:g} = ${num(i["risk_each"])} each, '
              f'{i["rr"]:.2f}:1, size {i["size"]} of {i["max_contracts"]}, {i["verdict"]}')


if __name__ == "__main__":
    main()
