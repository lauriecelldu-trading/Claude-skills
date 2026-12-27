---
name: "dashboard-planner"
description: "Use when planning, building or fixing a business dashboard or Power BI report: KPIs, data model, DAX measures, layout, checks against trusted totals and AI-written insights."
---

# Dashboard planner

A good dashboard changes what someone does on Monday morning. Begin with that action, not the chart.

## 1. Ask what it is for

> **Who:** one role
> **Question:** what they ask every week
> **Action:** what they do when the number is bad
> **How often:** daily, weekly, monthly

If no action follows from a number, leave it out.

## 2. Define each number once

| KPI | Plain meaning | Formula | One row equals | Source | Owner | Good / worry |
|---|---|---|---|---|---|---|

"One row equals" matters most. Mixing one row per client with one row per trade is how totals double.

## 3. Shape the data

- Facts in the middle: sales, flows, visits. Descriptions around them: client, product, date, region.
- One proper date table
- One-to-many links, filtering one way unless there is a clear reason
- Balances such as assets under management are not added across dates. Use the last date.

An example measure for a closing balance:

```dax
Closing AUM =
CALCULATE ( SUM ( Holdings[AUM] ), LASTDATE ( 'Date'[Date] ) )
```

`LASTDATE` returns blank if the final calendar day has no data. If so, use the last date that has holdings instead.

Use `DIVIDE` for ratios, so a zero does not break the page.

## 4. Lay out the page

1. Top: three to five numbers, each with its target or change
2. Middle: why it moved
3. Bottom: the list of items that need action

Give leaders, managers and operators their own view. Say the finding in the chart title. Pair colour with a word or arrow. Show when the data was last refreshed.

## 5. Prove it

- Match the totals to a source people trust, for three different periods
- Test a zero, a blank, a new client and a leaver
- Check that each role sees only what it should
- Write down any gap and its cause

## 6. Add AI summaries carefully

Give the AI the calculated numbers, not raw tables to add up. Ask what changed, where and what to check next. "Happened together" is not "caused by". Link each sentence to its number.

## Check

- The main message is clear in ten seconds
- Each number has one owner
- Somebody has agreed to use it in a real meeting
- There is a date to remove pages that nobody opens
