---
name: "daily-market-brief"
description: "Use when making the designed daily market brief: a dark, phone-friendly email with outlook, scorecard and trade idea, plus a WhatsApp message and a visual card deck."
---

# Daily market brief

The short, designed version of the morning. A reader should understand the day in two minutes on a phone.

It works on its own, or after `macro-markets-daily`. It makes:

1. An HTML email and a plain text copy
2. A WhatsApp message
3. A visual deck of eight portrait cards

## 1. Start from one set of facts

If today's long letter exists, reuse its prices, story and calendar, then recheck every price. If a number has moved, change it in every output, with the new time.

Before building, compare the outputs:

- Same price for each market, and the same type: index, spot or futures. Never mix them without a label.
- Same explanation. If the letter says money is leaving big tech, the brief cannot say big tech is leading.
- Same calendar, including the smaller events
- One time zone first, with a second in brackets if readers need it

If sources disagree, pick the better source or show the range everywhere.

## 2. Fill in the brief

Copy `example.json` and replace every value. Set `limits` to the author's own rules. Ask for them if you do not know.

- **Macro context:** two short paragraphs. What happened, then what it means.
- **Outlook:** bias, price, key levels and one reason for each market
- **Scorecard:** every market gets a score, even when the answer is "watch only"
- **Trade idea:** one, only if it meets the author's rules. Otherwise leave out `featured` and explain in `no_trade`.
- **Wrong if:** an exact price or event
- **Biggest risk:** one thing

Confirm each `point_value` on the exchange's contract page.

To use a smaller size, set `contracts` and say it plainly: "2 contracts, below the maximum of 3". Only write "half size" when it is half.

## 3. Build it

```bash
python3 scripts/build_brief.py brief.json out
```

This writes `brief.html`, `brief.txt` and `whatsapp.txt`. It calculates risk, size, reward to risk and the verdict. It stops if a stop is on the wrong side, the size breaks the limit or the featured idea misses the bar. Fix the idea, never the check.

Look at the email at phone width before sending. Nothing should touch, overlap or scroll sideways.

## 4. Make the visual deck

Use Gamma if it is connected, or any slide tool. Portrait 4:5, eight cards, one idea each:

| Card | Shows |
|---|---|
| 1 | Date, title, the mood in a few words |
| 2 | The big picture, with three key numbers |
| 3 to 7 | One market each: a four-word headline, the price, one sentence |
| 8 | Stance, the key event and its time, "Education only, not financial advice" |

Dark background, one or two accent colours, abstract art behind large text. No more than 25 words a card. Use the same numbers as the email. Put the finished link in `links` and build again.

## 5. Deliver

Show the author the email, the WhatsApp text and the deck link together. Send or post only where the author has asked for it.

When pasting into WhatsApp, check that the line breaks survived. One market per line is what makes it readable.

## Check

- All outputs agree on price, story, event times and stance
- Day and date match. Closed markets are described as closed.
- Every level says whether it is futures, spot or index
- Year-to-date and "from the high" are not mixed up
- Sources are named and the disclaimer is on every output, including the deck
- No invented memories or years of experience
