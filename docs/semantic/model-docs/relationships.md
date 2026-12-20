# Relationships and Modeling Review: sm_dwh_sales

## Model shape

Sales joins directly to Customer, Product and Date. Age Band, Basket Type and Buyer Rank are disconnected tables that supply selections to specific measures.

## Relationships

| From | To | Cardinality | Cross-filter | Active? |
|---|---|---|---|---|
| Sales[order_date] | Date[Date] | Many to one (*:1) | Single (Date filters Sales) | Yes |
| Sales[customer_key] | Customer[customer_key] | Many to one (*:1) | Single (Customer filters Sales) | Yes |
| Sales[product_key] | Product[product_key] | Many to one (*:1) | Single (Product filters Sales) | Yes |

## Diagram

Plain text diagram (this project draws real diagrams with the Archify skill, not Mermaid).

```text
 Customer          Date            Product
 customer_key      Date            product_key
     |  1            |  1              |  1
     |               |                 |
     +------*--------*--------*--------+
                    Sales
        customer_key, order_date, product_key

 Age Band      (no relationship, read by Age Band measures)
 Basket Type   (no relationship, read by Basket measures)
 Buyer Rank    (no relationship, read by Cumulative Sales Share by Buyer Rank)
```

## Date table

Date is marked as the date table on its Date column. Prior-year measures, YoY measures and New Buyers all use the order date relationship. Sales also holds shipping and due dates, which have no relationship. Shipping time is exactly 7 days on every dated line.

The calendar covers full years from 2010-01-01 through 2014-12-31. Month Start sorts chronologically across years. YoY eligibility uses the first and last dated sale across the fact table.

## Findings

### Worth knowing

- 19 sales lines (4,992 in sales) have no order date. They match no Date row, so they count in totals and in product, customer and country views, but not under any year or month.
- Customer and Product each hold an Unknown row (key -1). The gold stop check makes sure no sales line uses it, so it never shows sales.
- Age Band and Basket Type are disconnected on purpose. Set Age Band slicer interactions only on visuals for Age Band Sales and Age Band Buyers. Set Basket Type slicer interactions only on visuals for Basket Orders, Basket Sales and Basket Sales per Order. Disable the interactions with other visuals, including cards using base measures and visuals for the other lookup.

### Worth a second look

- The keys in Customer and Product come from ROW_NUMBER in the gold load, so they change between loads. The model is safe because fact and dimensions reload together in one transaction, but a key map table (Phase 2) is the real fix.
- No many-to-many and no bidirectional relationships. Nothing to flag.
