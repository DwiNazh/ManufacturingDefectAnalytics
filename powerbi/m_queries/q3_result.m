let
    Source = Csv.Document(
        File.Contents("C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\data\q3_result.csv"),
        [Delimiter=",", Columns=5, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"productionvolume",    type number},
        {"downtimepercentage",  type number},
        {"defectrate",          type number},
        {"maintenancehours",    type number},
        {"defectstatus_label",  type text}
    }),
    // Buat label row untuk tabel (mis: "Vol 850, DT 9.99%")
    AddRowLabel = Table.AddColumn(ChangedTypes, "row_label", each
        "Vol " & Text.From([productionvolume]) & " | DT " & Text.From([downtimepercentage]) & "%",
        type text
    )
in
    AddRowLabel
