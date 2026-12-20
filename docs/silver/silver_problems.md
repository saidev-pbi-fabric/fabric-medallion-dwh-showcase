# Silver problem list

Evidence comes from the [bronze snapshot](bronze_snapshot_2026-12-07.md) and [source profile](../profile/profile_facts.json). Rules and checks come from the course loader (not included in this repo) and course tests (not included in this repo). Where the course suite has no direct test, the silver check describes what to verify.

## `bronze.crm_cust_info`

| Mark | Problem | Evidence | Silver fix | Silver check |
| --- | --- | --- | --- | --- |
| COURSE | Some customers have no ID. | 4 rows have a null `cst_id`. | Drop rows with a null `cst_id`. | The customer key check finds zero null IDs. |
| COURSE | Some customer IDs repeat. | 5 IDs repeat across 11 rows in the profile. | Keep the row with the latest `cst_create_date` per ID. | Each ID appears once, and its date matches the latest source date. |
| COURSE | Customer names have extra spaces. | 26 rows in the snapshot have a padded name. | Trim first and last names. | Both name columns have zero values with leading or trailing spaces. |
| COURSE | Marital status uses codes or is missing. | `S` 8,474, `M` 10,013, null 7. | Trim and uppercase the codes. Map `S` to `Single`, `M` to `Married`, and other values to `n/a`. | The distinct status check returns only `Single`, `Married`, and `n/a`. |
| COURSE | Gender uses codes or is missing. | `F` 6,848, `M` 7,068, null 4,578. | Trim and uppercase the codes. Map `F` to `Female`, `M` to `Male`, and other values to `n/a`. | The distinct gender check returns only `Female`, `Male`, and `n/a`. |

## `bronze.crm_prd_info`

| Mark | Problem | Evidence | Silver fix | Silver check |
| --- | --- | --- | --- | --- |
| COURSE | The product key includes a category prefix, so raw keys fail to match sales. | All 60,398 sales rows miss the raw product key. The profile reports zero misses after dropping the first 6 characters. | Take the first 5 characters for `cat_id` and replace the dash with an underscore. Use character 7 onward for `prd_key`. | Verify both parts against the source key. Every sales product key matches at least one silver product row. |
| COURSE | Some product costs are missing. | 2 null costs. The profile has 0 negative costs. | Replace null costs with `0`. | The cost check finds zero null or negative costs. Both affected rows have cost `0`. |
| COURSE | Product line codes have trailing spaces or are missing. | 380 padded codes and 17 nulls. | Trim and uppercase the codes. Map `M` to `Mountain`, `R` to `Road`, `S` to `Other Sales`, `T` to `Touring`, and other values to `n/a`. | The distinct line check returns only the five mapped values. |
| COURSE | Product history has end dates before start dates. | 200 reversed date ranges across 397 rows and 295 distinct source product keys. | For each source product key, end each version one day before the next start date. Leave the last end date null. | No end date precedes its start. Compare each end date with the next start, and confirm one open version per source key. |
| OURS | Some extracted categories have no lookup row. | 7 product rows miss the ERP category after applying the course key rule. | Keep the extracted `cat_id` as the course does. The course has no fallback for these rows. See question 1. | Check that all 7 source product rows survive. Compare their category IDs and lookup results with the policy agreed in question 1. |

## `bronze.crm_sales_details`

| Mark | Problem | Evidence | Silver fix | Silver check |
| --- | --- | --- | --- | --- |
| COURSE | Order dates include invalid values. All three sales dates arrive as numbers. | 19 bad order dates. The profile counts 17 zeros, 2 with the wrong length, and 0 bad ship or due dates. | Set zero or non-eight-digit order, ship, and due dates to null. Convert the rest to dates. | Check that the 19 bad order dates become null and valid values match their source dates. The course date order check finds zero orders after shipping or due dates. |
| COURSE | Some sales amounts are missing, nonpositive, or disagree with quantity times price. | 23 rows meet the snapshot's sales amount test. | Recalculate missing, nonpositive, or mismatched sales as quantity times the absolute source price. | The course sales check flags any null or nonpositive amount, quantity, or price, or any amount that differs from quantity times price. Expect zero failures, subject to question 2. |
| COURSE | Some unit prices are missing or nonpositive. | 12 rows have a null, zero, or negative price. | Derive the price from source sales divided by quantity. Return null if quantity is zero. | Compare the 12 derived prices with the course formula and run the same sales check. See question 2 if any row still fails. |

## `bronze.erp_cust_az12`

| Mark | Problem | Evidence | Silver fix | Silver check |
| --- | --- | --- | --- | --- |
| COURSE | Some ERP customer IDs have an extra prefix. | 11,042 IDs start with `NAS`. The profile reports zero misses against the CRM customer key after removal. | Strip `NAS` from the start of `cid` when present. | Verify the affected IDs lost the prefix and every `cid` matches a silver CRM customer key. |
| COURSE | Some birth dates are in the future. | 16 future dates. | Set birth dates after the load date to null. | The course birth date check finds zero future dates. With 2026-12-07 as the reference date, verify that all 16 become null. |
| OURS | Some birth dates are earlier than the course test allows. | 15 dates precede 1924-01-01. | The course loader keeps these dates, and its test flags them. Apply the decision in question 3. | Reconcile all 15 rows with the agreed rule. Require zero early dates if the rule clears them, or report the 15 exceptions if it keeps them. |
| COURSE | Gender mixes full words, padded codes, and missing values. | 8,391 `Female`, 8,608 `Male`, 5 padded `F`, 4 padded `M`, 1,472 nulls, and 4 blanks. | Trim and uppercase. Map `F` and `FEMALE` to `Female`, `M` and `MALE` to `Male`, and other values to `n/a`. | The distinct gender check returns only `Female`, `Male`, and `n/a`. |

## `bronze.erp_loc_a101`

| Mark | Problem | Evidence | Silver fix | Silver check |
| --- | --- | --- | --- | --- |
| COURSE | Dashes in location customer IDs prevent CRM matches. | All 18,484 IDs contain a dash. The profile reports zero misses after removal. | Remove dashes from `cid`. | No ID contains a dash, and every `cid` matches a silver CRM customer key. |
| COURSE | Some countries have both codes and full names. | `US` 1,500, `USA` 2,591, `DE` 566. | Trim country values. Map `US` and `USA` to `United States` and `DE` to `Germany`. Keep other country names. | The distinct country check finds no `US`, `USA`, or `DE`. Compare the mapped rows with their expected country names. |
| COURSE | Some countries are blank or missing. | 332 nulls and 5 blanks. | Map nulls and values that are blank after trimming to `n/a`. | The distinct country check finds no nulls or blanks. The 337 affected rows all have `n/a`. |

## `bronze.erp_px_cat_g1v2`

| Mark | Problem | Evidence | Silver fix | Silver check |
| --- | --- | --- | --- | --- |
| COURSE | The category lookup needs no cleanup. | 37 rows with 37 distinct IDs. Maintenance is `Yes` on 20 rows and `No` on 17. The profile reports 0 padded category, subcategory, or maintenance values. | Copy ID, category, subcategory, and maintenance as-is. | All 37 rows match bronze. The course spacing check finds zero padded values, and the maintenance check returns only `Yes` and `No`. |

## Open questions for Saidev

1. Should the 7 product rows keep their extracted category IDs as the course does, or use an explicit unknown category?
2. If the course formulas leave sales or price invalid, should the load fail or should those rows be set aside? The formulas each use the original bronze values, so a repair to one field cannot feed the other.
3. Should silver keep the 15 birth dates before 1924-01-01 and report them, or set them to null to pass the course date check?

## Order of the silver procedure

1. `silver.crm_cust_info`
2. `silver.crm_prd_info`
3. `silver.crm_sales_details`
4. `silver.erp_cust_az12`
5. `silver.erp_loc_a101`
6. `silver.erp_px_cat_g1v2`

Use the course order because all six inserts read directly from bronze. Run checks that compare silver tables after all six loads finish.

## Decisions (Saidev, acting as business owner)

| Date | Question | Decision | Owner |
| --- | --- | --- | --- |
| 2026-12-07 | Q1: 7 products with no ERP category row | Keep the course rule. The rows load with the extracted category id. A silver check lists these 7 rows. Saidev: "q1 yes". | Saidev |
| 2026-12-07 | Q2: sales rows still wrong after the course repairs | Set the rows aside in a separate table and log the count. The load goes on, so good rows are not blocked. Saidev: "yes this makes sense". | Saidev |
| 2026-12-07 | Q3: 15 birth dates before 1924-01-01 | Keep the value and report the 15 rows as a warning check (not a stop). Future dates still become null, as in the course. Saidev: "yes keep and report". | Saidev |
| 2026-12-07 | Design: all six silver tables in one transaction | All or nothing. If any table fails, all six stay at the last good run. Saidev: "yes" to adding it to the fix list. Done in fix round 1 (commit fc526ee). | Saidev |
| 2026-12-07 | Design: silver load log keeps or deletes old attempts | Append only (option B). Never delete earlier attempts. Read the newest line as the current state. Saidev: "yes". To do in fix round 2. | Saidev |
