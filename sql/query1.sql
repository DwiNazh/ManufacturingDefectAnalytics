-- Query 1: Rata-rata Defect Rate & Quality Score berdasarkan Defect Status
-- Insight: Bandingkan performa kualitas antara produk cacat vs non-cacat

SELECT
    defectstatus,
    ROUND(AVG(defectrate), 4)    AS avg_defect_rate,
    ROUND(AVG(qualityscore), 4)  AS avg_quality_score,
    COUNT(*)                      AS jumlah_record
FROM production
GROUP BY defectstatus
ORDER BY defectstatus;
