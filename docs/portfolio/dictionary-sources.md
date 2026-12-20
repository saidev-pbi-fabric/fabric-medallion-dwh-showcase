# Gold dictionary sources

The dictionary covers six gold tables: four core tables and two static semantic lookups. The audit log is in the audit schema and is outside this gold table count. Line ranges refer to the repository SQL files.

| Table | SQL sources and lines |
|---|---|
| `gold.dim_customers` | `sql/05_gold/01_create_gold_tables.sql` 8-22; `sql/05_gold/02_load_gold.sql` 35-36, 127-147; `sql/05_gold/03_check_gold.sql` 118-127, 161-164. |
| `gold.dim_products` | `sql/05_gold/01_create_gold_tables.sql` 24-39; `sql/05_gold/02_load_gold.sql` 35-36, 149-169; `sql/05_gold/03_check_gold.sql` 118-133, 155-157. |
| `gold.dim_date` | `sql/05_gold/01_create_gold_tables.sql` 41-53; `sql/05_gold/02_load_gold.sql` 171-211; `sql/06_semantic/02_extend_dim_date_WRITE.sql` 11-48; `sql/06_semantic/03_check_dim_date_readonly.sql` 16-31. |
| `gold.fact_sales` | `sql/05_gold/01_create_gold_tables.sql` 55-68; `sql/05_gold/02_load_gold.sql` 35, 213-230; `sql/05_gold/03_check_gold.sql` 109-113, 137-151. |
| `gold.ref_age_band` | `sql/06_semantic/01_create_reference_tables_WRITE.sql` 1-7, 16-31. |
| `gold.ref_basket_type` | `sql/06_semantic/01_create_reference_tables_WRITE.sql` 1-7, 33-45. |

## Conflicts

- The design note says the stop check covers unique surrogate keys in each dimension (section 7, item 8). The gold check checks customer and product keys, and also product numbers, but does not check date keys (`03_check_gold.sql` 118-133).
- The design note says a fact row using the unknown key fails the load (section 7, item 2). The loader commits before the separately invoked check detects unknown keys (`02_load_gold.sql` 245-257; `03_check_gold.sql` 137-140, 167-185, 215-216). The check fails, not the committed load.
- The design note describes the date dimension as the sales date range (sections 5 and 7, item 3). The core loader uses the earliest and latest order, shipping and due dates (`02_load_gold.sql` 173-184), while the later semantic extension rebuilds whole years based only on order dates and adds `month_start` (`02_extend_dim_date_WRITE.sql` 11-19, 22-46). The core loader omits that nullable column on later reloads, so it remains NULL until the extension runs again.

The design note predates the two semantic reference tables; their absence is an addition to the design rather than a conflicting definition.
