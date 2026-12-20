# Build `pl_dwh_full_load` in Fabric

Before you build: the Warehouse `wh_dwh_medallion` holds scripts `01` to `05` from `sql/03_bronze` (done 2026-12-06). Use a Warehouse connection whose identity can read the landing files and run both procedures.

Create a Data pipeline named `pl_dwh_full_load`. Connect top-level steps with the green **On success** connectors. Enter expressions through **Add dynamic content**. Run one instance at a time because runs share the bronze tables and use the same landing paths on the same UTC date. [Pipeline canvas](https://learn.microsoft.com/en-us/fabric/data-factory/pipeline-canvas-experience), [Pipeline expressions](https://learn.microsoft.com/en-us/fabric/data-factory/expression-language)

Run date (changed 2026-12-06, Saidev: keep it simpler): there is no Set Variable step. Every place that needs the run date uses this expression. `@pipeline().TriggerTime` is the UTC time the run started, and it is the same for every activity in one run. [Pipeline scope variables](https://learn.microsoft.com/en-us/fabric/data-factory/expression-language#pipeline-scope-variables)

```
@formatDateTime(pipeline().TriggerTime, 'yyyy-MM-dd')
```

1. Add **Lookup**. On **General**, set **Name** to `LookupLoadConfig`.
   - On **Settings**, set **Connection** to `wh_dwh_medallion`, choose **Query** under **Use query**, and clear **First row only**.
   - In **Query**, enter `SELECT * FROM audit.load_config WHERE is_active = 1 ORDER BY load_order, config_id`. [Warehouse Lookup](https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse#configure-a-pipeline-for-incremental-copy)

2. Add **ForEach**. On **General**, set **Name** to `LandSourceFiles`.
   - On **Settings**, select **Sequential** and set **Items** to `@activity('LookupLoadConfig').output.value`.
   - Add step 3 in the ForEach **Activities** pane. [ForEach activity](https://learn.microsoft.com/en-us/fabric/data-factory/foreach-activity)

3. Add **Copy data** inside `LandSourceFiles`. On **General**, set **Name** to `CopySourceFile`.
   - On **Source**, set **Connection type** to **HTTP** and choose a **Connection** with **URL** `https://raw.githubusercontent.com` and **Authentication method** `Anonymous`.
   - Set **Relative URL** to `@replace(item().source_url, 'https://raw.githubusercontent.com/', '')`. Under **Advanced**, set **Request method** to **Get**. Select **Binary** in **File settings**. [HTTP connection](https://learn.microsoft.com/en-us/fabric/data-factory/connector-http), [HTTP source](https://learn.microsoft.com/en-us/fabric/data-factory/connector-http-copy-activity), [Binary format](https://learn.microsoft.com/en-us/fabric/data-factory/format-binary)
   - On **Destination**, set **Connection** to `lh_dwh_landing`, **Root folder** to **Files**, and **File format** to **Binary**.
   - In **File path**, use `@concat(replace(item().landing_folder, 'Files/', ''), '/', formatDateTime(pipeline().TriggerTime, 'yyyy-MM-dd'))` for the folder and `@item().file_name` for the filename. [Lakehouse destination](https://learn.microsoft.com/en-us/fabric/data-factory/connector-lakehouse-copy-activity#destination), [Warehouse-to-Lakehouse example](https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse#configure-a-pipeline-for-incremental-copy)

4. Add **Stored procedure** after `LandSourceFiles`. On **General**, set **Name** to `LoadBronze`.
   - On **Settings**, pick `wh_dwh_medallion` in **Data Warehouse** and `[bronze].[load_bronze]` in **Stored procedure name**.
   - Under **Stored procedure parameters**, select **Import**. In **Value**, set `run_id` to `@pipeline().RunId` and `run_date` to `@formatDateTime(pipeline().TriggerTime, 'yyyy-MM-dd')`. [Warehouse stored procedure example](https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse#step-5-add-a-stored-procedure-activity), [Pipeline expression example](https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse#configure-a-pipeline-for-incremental-copy)

5. Add **Stored procedure** after `LoadBronze`. On **General**, set **Name** to `CheckBronze`.
   - On **Settings**, pick `wh_dwh_medallion` in **Data Warehouse** and `[bronze].[check_bronze]` in **Stored procedure name**.
   - Under **Stored procedure parameters**, select **Import**. In **Value**, set `run_id` to `@pipeline().RunId`. Warning counts are recorded in `audit.dq_results`. [Stored procedure parameters](https://learn.microsoft.com/en-us/fabric/data-factory/stored-procedure-activity#step-3-choose-a-stored-procedure-and-configure-parameters), [Pipeline expression example](https://learn.microsoft.com/en-us/fabric/data-factory/tutorial-incremental-copy-data-warehouse-lakehouse#configure-a-pipeline-for-incremental-copy)

6. Add a **Web** activity after `CheckBronze` as the alert placeholder. On **General**, set **Name** to `BronzeAlert`, **Activity state** to **Deactivated**, and **Mark activity as** to **Succeeded**. Leave **Settings** empty until there is an alert endpoint. [Deactivate an activity](https://learn.microsoft.com/en-us/fabric/data-factory/activity-overview#deactivate-an-activity)
