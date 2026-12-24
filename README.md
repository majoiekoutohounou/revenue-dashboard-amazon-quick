# The AI said $100 million. The dashboard said $707,201.

**A training case in AI business analysis, built with Amazon Quick.** I made it during the AWS × Udacity program in August 2026. The company, NovaTech, and all its data are fictional.


https://github.com/user-attachments/assets/55980065-e94d-4dee-a0b6-c34842f5656c



## The question

Every Monday, the head of sales copies figures from three tools: sales, marketing and customer support. She wants one dashboard instead, and a chat where her team can ask questions in plain English.

## What happened

I built both. Then I asked the chat for the total revenue from won deals.

| Source | Total revenue |
|---|---|
| Dashboard | **$707,201** |
| AI chat, on the table that joins the three tools | **$100,900,682** |

The AI was 143 times too high, and nothing in its answer showed it.

![The AI chat answers: the total revenue from won deals is $100,900,682](docs/ai-answer-total.png)

## Why: the AI counted the photocopies

To connect the three tools, each deal is matched with the marketing leads and the support tickets of the same customer. A deal is then copied once for each pair.

- One sale to YieldMax Software is worth $25,791. This customer filed 334 tickets, so the table holds the sale 334 times. It counts for $8.6 million.
- 499 deals become 63,420 rows.

The AI added up the rows correctly. The table was wrong for the question.

The sales page of the dashboard reads the sales data alone. I built it that way because joining the three tools copies each deal.

**It can also change a decision.** Average deal by company size, the two highest out of four:

| Company size | Each deal counted once | AI answer |
|---|---|---|
| Enterprise | **$1,589** | $1,662 |
| Small | $1,486 | **$1,674** |

The AI puts small companies first. It is the other way round. Lost deals count as $0 here; on won deals alone, the order is the same.

I checked eight answers of the chat: [one was right, one was close, six were wrong](docs/ai-answers-checked.md).

## What I recommend

1. **Before you connect an AI to a table, ask what one row is.** Here, one row was not one deal.
2. Take totals and averages from the sales table alone. Keep the joined table for questions that need several tools.
3. Tell the team which questions the chat answers well, and check the others against the dashboard.

## What the dashboard shows

![Sales page of the dashboard: 499 deals, 63% won, $707,201](docs/dashboard-sales.png)

- **Sales:** 63% of deals are won. The Central region wins 70%, East 58% and West 59%.
- **Marketing:** 1,371 leads reached the "qualified" stage and 523 of them (38%) went further. It is the narrowest step on the way to a sale.
- **Campaigns:** all six cost more than the revenue they are credited with. The best one recovers 16 cents per dollar.
- **Support:** YieldMax Software is the customer to protect. It is the largest one ($40,722), with the most tickets (334) and the most unhappy ones (63).

<p>
  <img src="docs/dashboard-marketing.png" width="49%" alt="Marketing page: 2,240 leads, leads by channel, by stage, and return of each campaign">
  <img src="docs/dashboard-support.png" width="49%" alt="Support page: tickets by customer, resolution time by priority, tickets by product area">
</p>

## The trap caught me too

In my first summary, I named AlphaCore as the customer at risk, with "$2.5 million" of sales. That figure came from the joined table. Counted once, AlphaCore is worth $14,874, and the customer to protect is YieldMax. Every figure on this page was recalculated in December 2026.

## What the data does not say

- Marketing claims $1.13 million of revenue, more than the $0.71 million in the sales tool. Nothing in the files explains the gap.
- The sales file only holds closed deals. A recent deal is there only if it closed quickly, so I do not claim that sales are closing faster.

## Check the figures

The data files belong to the course, so they are not published here. With the three CSV files in a `data/` folder:

```bash
pip install -r requirements.txt
python tools/check_figures.py
```

The script recalculates every figure on this page.

*Majoie Koutohounou, AI Business Analyst. This work is not affiliated with AWS or Udacity.*
