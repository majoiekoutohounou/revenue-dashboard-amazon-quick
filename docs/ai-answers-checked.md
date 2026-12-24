# Eight questions to the AI chat, checked one by one

The chat was connected to the table that joins sales, marketing and support. I compared each answer with a calculation where each deal, lead or ticket counts once. In the averages, a lost deal counts as $0.

| Question | AI answer | Counted once | Result |
|---|---|---|---|
| What is our overall win rate? | 63.13% | 63.13% | **Right** |
| How long do we take to solve critical and low-priority tickets? | 1.78 and 2.05 days | 1.79 and 1.97 days | **Close** |
| What is our total revenue from won deals? | $100,900,682 | $707,201 | **Wrong**, 143 times too high |
| What is the average deal by company size? | Small first ($1,674), then Enterprise ($1,662) | Enterprise first ($1,589), then Small ($1,486) | **Wrong**, the order is reversed |
| What is the average deal for customers with more than 3 tickets in 30 days? | $1,586 | $1,430 | **Wrong**, 11% too high |
| Which campaign source has the highest win rate? | Direct Mail, 9 points above Email | Partner Referral and Direct Mail level, 3 points between first and last | **Wrong**, the gap is mostly an effect of the copies |
| How many support tickets are negative? | 67 | 684, of which 630 from customers in the sales tool | **Wrong**, it counted customers, not tickets |
| Which channel has the highest conversion rate? | Partner Referral | Direct Mail: 49% of its leads become customers, against 31% | **Wrong**, it gave a number of customers, not a rate |

## What to remember

- **Four errors out of six come from the table.** Any total or average moves when a deal is copied.
- **Two come from the words.** The chat answered a question close to the one asked, and said nothing about it.
- **The win rate is right because the chat counted each deal once there, and not elsewhere.** Nothing in its answers shows the difference.

## Two screenshots

Before I connected the joined table, I asked for the total revenue from the dashboard page. The chat read the dashboard and answered correctly.

![The chat reads the dashboard and answers $707,201](ai-answer-before.png)

Once connected to the joined table, it puts small companies first.

![The chat uses the joined table and puts small companies first](ai-answer-ranking.png)
