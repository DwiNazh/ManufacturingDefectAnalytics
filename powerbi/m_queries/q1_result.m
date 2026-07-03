let
    Source = Csv.Document(
        File.Contents("C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\data\q1_result.csv"),
        [Delimiter=",", Columns=5, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"defectstatus",         type text},
        {"defectstatus_label",   type text},
        {"avg_defect_rate",      type number},
        {"avg_quality_score",    type number},
        {"jumlah_record",        Int64.Type}
    })
in
    ChangedTypes
