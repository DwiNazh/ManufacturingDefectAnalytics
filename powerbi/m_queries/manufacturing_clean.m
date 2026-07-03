let
    Source = Csv.Document(
        File.Contents("C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\data\manufacturing_clean.csv"),
        [Delimiter=",", Columns=19, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),

    // ── Ubah tipe data ──────────────────────────────────────────────────────
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"productionvolume",      type number},
        {"productioncost",        type number},
        {"supplierquality",       type number},
        {"deliverydelay",         type number},
        {"defectrate",            type number},
        {"qualityscore",          type number},
        {"maintenancehours",      type number},
        {"downtimepercentage",    type number},
        {"inventoryturnover",     type number},
        {"stockoutrate",          type number},
        {"workerproductivity",    type number},
        {"safetyincidents",       type number},
        {"energyconsumption",     type number},
        {"energyefficiency",      type number},
        {"additiveprocesstime",   type number},
        {"additivematerialcost",  type number},
        {"defectstatus",          type text},
        {"volume_segment",        type text},
        {"defectstatus_label",    type text}
    }),

    // ── Pastikan urutan volume_segment (untuk sort di visual) ───────────────
    AddSegmentOrder = Table.AddColumn(ChangedTypes, "segment_sort", each
        if [volume_segment] = "Low"    then 1
        else if [volume_segment] = "Medium" then 2
        else 3,
        type number
    )

in
    AddSegmentOrder
