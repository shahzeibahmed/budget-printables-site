#!/usr/bin/env python3
"""Generate the static blog post pages from POSTS and rebuild index.html."""

from pathlib import Path

SITE_DIR = Path(__file__).parent
SITE_URL = "https://shahzeibahmed.github.io/budget-printables-site"

POSTS = [
    {
        "slug": "monthly-budget-printable",
        "title": "Free Monthly Budget Printable",
        "meta": "Download a free monthly budget printable to track your income, expenses, and savings in one simple page.",
        "intro": "If you've ever gotten to the end of the month and had no idea where your money went, a monthly budget printable fixes that in about ten minutes. This free template gives you one page to plan the month before it starts, and check yourself against it as bills come in.",
        "how_to": [
            "Write your total income for the month at the top.",
            "Fill in a budgeted amount for each category before the month begins.",
            "As you spend, log the actual amount next to it.",
            "At the end of the month, the Difference column shows exactly where you overspent or came in under budget.",
        ],
        "pdf": "monthly-budget-printable.pdf",
    },
    {
        "slug": "debt-snowball-tracker",
        "title": "Debt Snowball Tracker (Free Printable)",
        "meta": "A free debt snowball tracker printable to help you pay off debt fastest by tackling your smallest balance first.",
        "intro": "The debt snowball method works because it's simple: list every debt smallest to largest, pay minimums on everything, and throw every extra dollar at the smallest balance. This tracker gives you one page to see the whole payoff plan and check debts off as they disappear.",
        "how_to": [
            "List every debt from smallest balance to largest — ignore interest rate for now.",
            "Pay the minimum on all of them except the smallest.",
            "Put every extra dollar you can find toward that smallest debt.",
            "Once it's paid off, roll its payment into the next smallest debt, and repeat.",
        ],
        "pdf": "debt-snowball-tracker.pdf",
    },
    {
        "slug": "savings-challenge",
        "title": "52-Week Savings Challenge Printable",
        "meta": "Free printable 52-week savings challenge — save $1,378 by the end of the year without feeling it, one small weekly deposit at a time.",
        "intro": "The 52-week savings challenge turns saving into a game: Week 1 you save $1, Week 2 you save $2, and so on up to Week 52. By the end of the year you've saved $1,378 without ever having to find a big lump sum at once. Print this, stick it on the fridge, and check off each week.",
        "how_to": [
            "Pick a start date and commit to one deposit per week.",
            "Each week, save the dollar amount listed and check it off.",
            "If a week is tight, save what you can and catch up the next slower week — the order doesn't have to be strict.",
            "Watch the running total build toward $1,378 by Week 52.",
        ],
        "pdf": "savings-challenge.pdf",
    },
    {
        "slug": "envelope-budgeting-system",
        "title": "Envelope Budgeting System Printable",
        "meta": "Free envelope budgeting system printable — give every dollar a job with this cash-envelope method tracker.",
        "intro": "The envelope method is one of the oldest budgeting tricks that still works: divide your spending money into categories (envelopes) at the start of the month, and once an envelope is empty, spending in that category stops. This printable adapts it whether you use real cash envelopes or just want to track it on paper.",
        "how_to": [
            "List your flexible spending categories — groceries, dining out, fun money, etc.",
            "Decide how much to allocate to each envelope for the month.",
            "Track what you spend from each envelope as the month goes on.",
            "When an envelope hits zero, that category is done spending until next month.",
        ],
        "pdf": "envelope-budgeting-system.pdf",
    },
    {
        "slug": "bill-tracker-printable",
        "title": "Free Bill Tracker Printable",
        "meta": "Free printable bill tracker to log due dates, amounts, and payment status so you never miss a bill again.",
        "intro": "Missing a bill due date costs you a late fee and a credit score ding for something completely avoidable. This one-page bill tracker gives you a place to log every recurring bill, its due date, and whether it's been paid — perfect for the fridge or the front of a budget binder.",
        "how_to": [
            "List every recurring bill you pay each month.",
            "Fill in the due date and amount for each one.",
            "Mark which bills are on auto-pay so you know which ones need a manual payment.",
            "Check off each bill as you pay it during the month.",
        ],
        "pdf": "bill-tracker-printable.pdf",
    },
]

POST_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Budget Printables</title>
<meta name="description" content="{meta}">
<style>
  body {{ font-family: -apple-system, Helvetica, Arial, sans-serif; max-width: 680px; margin: 60px auto; padding: 0 20px; color: #222; line-height: 1.7; }}
  h1 {{ color: #1e3a38; margin-bottom: 8px; }}
  .download-btn {{ display: inline-block; background: #1e3a38; color: #fff; padding: 14px 28px; border-radius: 6px; text-decoration: none; font-weight: bold; margin: 24px 0; }}
  .download-btn:hover {{ background: #142826; }}
  ol {{ padding-left: 20px; }}
  li {{ margin-bottom: 8px; }}
  nav a {{ color: #1e3a38; text-decoration: none; font-size: 14px; }}
  footer {{ margin-top: 60px; font-size: 13px; color: #888; }}
  footer a {{ color: #888; }}
</style>
</head>
<body>
  <nav><a href="../index.html">&larr; Budget Printables</a></nav>
  <h1>{title}</h1>
  <p>{intro}</p>

  <a class="download-btn" href="../downloads/{pdf}" download>Download the Free Printable (PDF)</a>

  <h2>How to use it</h2>
  <ol>
{how_to_items}
  </ol>

  <footer>
    <a href="../index.html">More free printables</a> &middot; <a href="../privacy.html">Privacy Policy</a>
  </footer>
</body>
</html>
"""

INDEX_TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Budget Printables</title>
<meta name="description" content="Free budgeting, debt payoff, and savings printables to help you take control of your money.">
<style>
  body {{ font-family: -apple-system, Helvetica, Arial, sans-serif; max-width: 680px; margin: 80px auto; padding: 0 20px; color: #222; line-height: 1.6; }}
  h1 {{ margin-bottom: 4px; color: #1e3a38; }}
  .tagline {{ color: #666; margin-top: 0; }}
  ul {{ list-style: none; padding: 0; }}
  li {{ margin-bottom: 14px; }}
  a.post {{ color: #1e3a38; font-weight: bold; text-decoration: none; font-size: 18px; }}
  a.post:hover {{ text-decoration: underline; }}
  footer {{ margin-top: 60px; font-size: 14px; color: #888; }}
  footer a {{ color: #888; }}
</style>
</head>
<body>
  <h1>Budget Printables</h1>
  <p class="tagline">Free budgeting & savings printables to help you take control of your money.</p>

  <ul>
{post_items}
  </ul>

  <footer>
    <a href="privacy.html">Privacy Policy</a>
  </footer>
</body>
</html>
"""

def build():
    post_items = []
    for post in POSTS:
        out_dir = SITE_DIR / post["slug"]
        out_dir.mkdir(exist_ok=True)
        how_to_items = "\n".join(f"    <li>{step}</li>" for step in post["how_to"])
        html = POST_TEMPLATE.format(
            title=post["title"], meta=post["meta"], intro=post["intro"],
            pdf=post["pdf"], how_to_items=how_to_items,
        )
        (out_dir / "index.html").write_text(html)
        post_items.append(f'    <li><a class="post" href="{post["slug"]}/">{post["title"]}</a></li>')
        print(f"Built {post['slug']}/index.html")

    index_html = INDEX_TEMPLATE.format(post_items="\n".join(post_items))
    (SITE_DIR / "index.html").write_text(index_html)
    print("Rebuilt index.html")

if __name__ == "__main__":
    build()
