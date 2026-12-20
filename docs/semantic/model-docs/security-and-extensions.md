# Security and Extensions: sm_dwh_sales

## Hierarchies

| Table | Hierarchy | Levels (top to bottom) | Use |
|---|---|---|---|
| Date | Calendar | Year, Quarter, Month Name, Date | Drill from a year to its months and days |
| Product | Product Hierarchy | Category, Subcategory, Product Name | Drill from Bikes to Road Bikes to one model |

## Calculation groups

None. Sales and Orders have prior-year and YoY measures. Buyers and Sales per Order have prior-year measures.

## Perspectives

None.

## Row-level security

None. This is a learning project with public course data and one user. A real project would add a role per country manager on Customer[Country]; that is listed in [open-questions.md](./open-questions.md).
