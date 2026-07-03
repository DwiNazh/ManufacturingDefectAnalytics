let
    Source = Csv.Document(
        File.Contents("C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\data\q4_result.csv"),
        [Delimiter=",", Columns=6, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"defectstatus",              type text},
        {"defectstatus_label",        type text},
        {"avg_worker_productivity",   type number},
        {"avg_energy_efficiency",     type number},
        {"avg_safety_incidents",      type number}
    })
in
    ChangedTypes
