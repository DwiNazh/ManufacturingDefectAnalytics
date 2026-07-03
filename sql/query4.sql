-- Query 4: Worker Productivity, Energy Efficiency & Safety by Defect Status
-- Insight: Apakah produktivitas pekerja & efisiensi energi berbeda pada unit defect vs non-defect?

SELECT
    defectstatus,
    ROUND(AVG(workerproductivity), 4)  AS avg_worker_productivity,
    ROUND(AVG(energyefficiency), 4)    AS avg_energy_efficiency,
    ROUND(AVG(safetyincidents), 4)     AS avg_safety_incidents
FROM production
GROUP BY defectstatus
ORDER BY defectstatus;
