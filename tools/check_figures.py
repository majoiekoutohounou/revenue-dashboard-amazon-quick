"""Recalculates every figure of the README from the three course files placed in data/."""
from pathlib import Path

import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"
sales = pd.read_csv(DATA / "novatech_crm_deals.csv")
leads = pd.read_csv(DATA / "novatech_marketing_campaigns.csv")
tickets = pd.read_csv(DATA / "novatech_support_tickets.csv")
won = sales.deal_stage == "Won"
failed = []


def check(label, found, expected, digits=0):
    """compare a recalculated figure with the one printed in the README"""
    ok = round(float(found), digits) == expected
    print(("ok   " if ok else "DIFF ") + f"{label}: {round(float(found), digits):,}")
    if not ok:
        failed.append(label)


# --- the total: each sale once, then with one copy per lead and per ticket of the same customer
n_leads = sales.account_id.map(leads.groupby("account_id").size()).fillna(0).clip(lower=1)
n_tickets = sales.account_id.map(tickets.groupby("account_id").size()).fillna(0).clip(lower=1)
copies = n_leads * n_tickets
check("sales", len(sales), 499)
check("revenue, each sale once", sales.deal_value.sum(), 707201)
check("rows of the joined table", copies.sum(), 63420)
check("revenue, with the copies", (sales.deal_value * copies).sum(), 100900682)
check("how many times too high", (sales.deal_value * copies).sum() / sales.deal_value.sum(), 143)
biggest = sales[sales.company_name == "YieldMax Software"].deal_value.idxmax()
check("largest YieldMax sale", sales.deal_value[biggest], 25791)
check("its copies", copies[biggest], 334)
check("its weight in the wrong total, million", sales.deal_value[biggest] * copies[biggest] / 1e6, 8.6, 1)

# --- average deal by company size, a lost deal counts as $0
for size, once, copied in (("Enterprise", 1589, 1662), ("Small", 1486, 1674)):
    k = sales.company_size_tier == size
    check(f"average deal, {size}, once", sales.deal_value[k].mean(), once)
    check(f"average deal, {size}, with copies", (sales.deal_value * copies)[k].sum() / copies[k].sum(), copied)
for label, value in (("each deal once", sales.deal_value), ("won deals alone", sales.deal_value[won])):
    order = value.groupby(sales.company_size_tier).mean().sort_values(ascending=False).index.tolist()
    check(f"two highest, {label}: {order[0]}, {order[1]}", order[:2] == ["Enterprise", "Small"], 1)

# --- the dashboard
check("win rate %", won.mean() * 100, 63.13, 2)
for region, rate in (("Central", 70), ("East", 58), ("West", 59)):
    check(f"win rate %, {region}", won[sales.sales_region == region].mean() * 100, rate)
stage = leads.funnel_stage.value_counts()
further = stage["Opportunity"] + stage["Closed Won"]
reached = stage["Qualified Lead"] + further
check("leads that reached the qualified stage", reached, 1371)
check("of which went further", further, 523)
check("share that went further %", further / reached * 100, 38)
campaigns = leads.groupby("campaign_name")[["campaign_spend", "revenue_attributed"]].sum()
recovered = campaigns.revenue_attributed / campaigns.campaign_spend
check("best campaign, cents recovered per dollar", recovered.max() * 100, 16)
check("campaigns that recover their cost", (recovered >= 1).sum(), 0)
check("revenue claimed by marketing, million", leads.revenue_attributed.sum() / 1e6, 1.13, 2)

# --- customers
revenue = sales.groupby("company_name").deal_value.sum()
name = sales.drop_duplicates("account_id").set_index("account_id").company_name
count = tickets.account_id.map(name).value_counts()
unhappy = tickets[tickets.customer_sentiment == "negative"].account_id.map(name).value_counts()
for label, series, top in (("revenue", revenue, 40722), ("tickets", count, 334), ("negative tickets", unhappy, 63)):
    check(f"YieldMax, {label}", series["YieldMax Software"], top)
    check(f"YieldMax is first for {label}", series.idxmax() == "YieldMax Software", 1)
check("AlphaCore, revenue counted once", revenue["AlphaCore Technologies"], 14874)

# --- the other answers of the chat
check("negative tickets", (tickets.customer_sentiment == "negative").sum(), 684)
known = tickets.account_id.isin(sales.account_id)
check("negative tickets of customers in the sales tool", ((tickets.customer_sentiment == "negative") & known).sum(), 630)
busy = tickets[tickets.tickets_last_30_days > 3].account_id.unique()
check("average deal, more than 3 tickets in 30 days", sales.deal_value[sales.account_id.isin(busy)].mean(), 1430)
rate = (leads.funnel_stage == "Closed Won").groupby(leads.campaign_channel).mean() * 100
check("conversion %, Direct Mail", rate["Direct Mail"], 49)
check("conversion %, Partner Referral", rate["Partner Referral"], 31)
pairs = sales.merge(leads[["account_id", "campaign_channel"]].drop_duplicates(), on="account_id")
by_source = (pairs.deal_stage == "Won").groupby(pairs.campaign_channel).mean() * 100
check("win rate by source, gap in points", by_source.max() - by_source.min(), 3)
days = (pd.to_datetime(tickets.ticket_resolved_date).dt.normalize() - pd.to_datetime(tickets.ticket_created_date)).dt.days
check("days to solve, critical", days[tickets.priority == "critical"].mean(), 1.79, 2)
check("days to solve, low priority", days[tickets.priority == "low"].mean(), 1.97, 2)

print(f"\n{len(failed)} difference(s)" + (": " + ", ".join(failed) if failed else ""))
raise SystemExit(bool(failed))
