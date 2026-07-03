-- Query 3: Top 5 Record dengan Downtime Tertinggi
-- Insight: Kandidat prioritas investigasi maintenance

SELECT
    productionvolume,
    downtimepercentage,
    defectrate,
    maintenancehours
FROM production
ORDER BY downtimepercentage DESC
LIMIT 5;
