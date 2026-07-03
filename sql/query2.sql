-- Query 2: Segmentasi Volume Produksi (Low/Medium/High) vs Defect Rate
-- Insight: Apakah volume produksi tinggi berdampak pada peningkatan defect?
-- Catatan: batas 300/700 disesuaikan dengan Q1/Q3 dari describe() di cleaning.py

SELECT
    CASE
        WHEN productionvolume < 300  THEN 'Low'
        WHEN productionvolume BETWEEN 300 AND 700 THEN 'Medium'
        ELSE 'High'
    END AS volume_segment,
    ROUND(AVG(defectrate), 4) AS avg_defect_rate,
    COUNT(*) AS jumlah_record
FROM production
GROUP BY volume_segment
ORDER BY avg_defect_rate DESC;
