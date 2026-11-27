# E-Commerce Sales Analytics — My Summary & Key Takeaways

## Overview

![sales_overview](../images/sales_overview.png)

After going through our 2025–2026 E-Commerce Sales Analytics Dashboard, the numbers look solid overall. We brought in **\$5.87M** in total delivered revenue from about **1.2k** delivered orders (**3.65k** units sold), which puts our Average Order Value (AOV) at a healthy **\$4.87k**.

What stands out most is how well our revenue is spread across both big metros and emerging tier-2 cities—especially with **Mumbai** and **Nanded** leading the pack. On the product side, **Furniture** and **Fashion** are doing the heavy lifting, largely thanks to big-ticket items like the **Office Chair** and **Coffee Maker**. Digital payments are also performing really well, with **Net Banking** bringing in the most revenue, though **Cash on Delivery (COD)** is still a strong favorite in several regions.

## Key Numbers at a Glance

![orders_and_payment](../images/orders_and_payments.png)

* **Total Delivered Revenue:** \$5.87M

* **Delivered Orders:** \~1.2k

* **Total Units Sold:** \~3.65k

* **Average Order Value (AOV):** \$4.87k

* **Average Basket Size:** \~3.04 units per order

## What the Data is Telling Us

![ranking orders](../images/ranking%20orders.png)

### 1. Products & Categories

* **How the categories stack up:**

  * **Furniture:** \$1,727,927.34 (\~29.4% of revenue) — *Interestingly, this entire category is being carried by a single product: the Office Chair.*

  * **Fashion:** \$1,513,836.63 (\~25.8%)

  * **Home & Kitchen:** \$1,489,653.88 (\~25.4%)

  * **Electronics:** \$1,107,858.24 (\~18.9%)

  * **Stationery:** \$27,722.71 (\~0.5%)

* **Our bestsellers:**

  1. **Office Chair** (\$1.73M)

  2. **Coffee Maker** (\$1.10M)

  3. **Running Shoes** (\$951.4k)

  4. **Bluetooth Headphones** (\$503.6k)

  5. **Backpack** (\$390.4k)

* **Price vs. Revenue:** Looking at the scatter plot, there's a clear pattern—our higher-priced items (like Office Chairs selling above \$5,000 and Coffee Makers around \$3,300) drive way more total revenue than high-volume, cheaper items like Notebooks or USB-C cables.

### 2. City-Wise Performance

* **Top Markets:**

  1. **Mumbai:** \$828,261.47

  2. **Nanded:** \$816,638.03

  3. **Delhi:** \$792,178.61

  4. **Kolkata:** \$764,168.15

  5. **Pune:** \$726,384.15

  6. **Hyderabad:** \$676,029.51

  7. **Bengaluru:** \$649,520.22

  8. **Chennai:** \$613,818.68

* **The Nanded Surprise:** Seeing **Nanded** rank #2 right behind Mumbai—ahead of major metros like Delhi, Kolkata, and Bengaluru—is a huge takeaway. It shows there's serious demand and purchasing power in tier-2 cities that we shouldn't overlook.

### 3. How Customers Are Paying

* **Revenue by Payment Mode:**

  * **Net Banking:** \$1,367,901.59 (23.3%) — *Also has our highest average transaction value.*

  * **Cash on Delivery (COD):** \$1,227,526.41 (20.9%)

  * **UPI:** \$1,171,392.86 (20.0%)

  * **Credit Card:** \$1,125,021.80 (19.2%)

  * **Debit Card:** \$975,156.14 (16.6%)

* **Regional Habits:**

  * **Mumbai** and **Nanded** rely heavily on Net Banking (\$234.9k and $223.6k), though COD is still huge in Nanded ($210.5k) and Kolkata (\$193.5k).

  * **Delhi** is much more card- and UPI-driven, with **Credit Cards** (\$218.5k) and **UPI** (\$203.5k) way ahead of COD ($105.8k).

### 4. Fulfillment & Monthly Trends

* **Order Funnel:** Most of our orders are making it smoothly to **Delivered** status. Cancellations and returns are staying relatively low compared to shipped and delivered volumes, which tells me our fulfillment pipeline is holding up well.

* **Seasonality (2025):**

  * **Furniture** had two massive spikes in **February** (\~\$225k) and **August** (\~\$260k), before dropping off in October.

  * **Fashion** peaked right around **October** (\~\$185k), which makes sense with the festive season.

  * **Home & Kitchen** had strong runs in **April** and again in **August–September** (\~\$185k).

  * **Stationery** stayed pretty flat at the bottom all year.

## Next Steps & Recommendations

1. **Double down on Tier-2 cities:** Whatever is working for us in **Nanded**, we should try replicating in similar tier-2 markets. There's clearly a strong appetite there for higher-value Furniture and Home & Kitchen products.

2. **Plan ahead for Furniture spikes:** Since Furniture surges in February and August, we need to make sure our **Office Chair** inventory is stocked up ahead of time—and maybe run a targeted promo in Q4 to smooth out that October dip.

3. **Nudge COD users toward prepaid:** In COD-heavy cities like Nanded, Kolkata, and Bengaluru, offering a small instant discount or perk for paying via **UPI** or **Net Banking** could help cut down on COD handling costs and return risks.

4. **Bundle Stationery instead of selling it solo:** Since Stationery makes up less than 0.5% of sales, it might perform better bundled into "Work-From-Home" combos alongside Office Chairs or Electronics.

5. **Quick data cleanup:** While checking the *Delivered Order Details* table, I noticed a couple of duplicate-looking rows (for example, `ORD01969` on `2025-12-28` for `CUST0473`). It's worth having the data team double-check the pipeline to make sure we aren't double-counting order lines.

