let
    Source = Csv.Document(
        File.Contents("C:\Users\ADVAN\AnalytixProjects\ManufacturingDefectAnalytics\data\q2_result.csv"),
        [Delimiter=",", Columns=3, Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    PromotedHeaders = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    ChangedTypes = Table.TransformColumnTypes(PromotedHeaders, {
        {"volume_segment",   type text},
        {"avg_defect_rate",  type number},
        {"jumlah_record",    Int64.Type}
    }),
    // Tambah kolom sort order agar Low → Medium → High tampil urut di chart
    AddSortOrder = Table.AddColumn(ChangedTypes, "sort_order", each
        if [volume_segment] = "Low"    then 1
        else if [volume_segment] = "Medium" then 2
        else 3,
        type number
    ),
    SortedRows = Table.Sort(AddSortOrder, {{"sort_order", Order.Ascending}})
in
    SortedRows
