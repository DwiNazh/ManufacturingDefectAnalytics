# DAX Measures — Manufacturing Defect Analytics Dashboard

> Copy-paste measures ini ke Power BI Desktop.  
> **Cara**: Klik kanan tabel `manufacturing_clean` di panel Fields → **New Measure**

---

## 📌 Cara Import DAX ke Power BI

1. Klik tab **Model view** (ikon diagram di kiri)
2. Klik tabel **`manufacturing_clean`** di diagram
3. Klik **Home → New Measure** (atau klik kanan tabel → New Measure)
4. Paste formula DAX di bawah → Enter

---

## KPI Card Measures

### 1. Total Records
```dax
Total Records = 
COUNTROWS('manufacturing_clean')
```

### 2. Avg Defect Rate
```dax
Avg Defect Rate = 
ROUND(AVERAGE('manufacturing_clean'[defectrate]), 2)
```

### 3. Avg Quality Score
```dax
Avg Quality Score = 
ROUND(AVERAGE('manufacturing_clean'[qualityscore]), 2)
```

### 4. Avg Downtime %
```dax
Avg Downtime % = 
ROUND(AVERAGE('manufacturing_clean'[downtimepercentage]), 2)
```

---

## Comparative / Insight Measures

### 5. % High Defect Records
```dax
% High Defect = 
DIVIDE(
    CALCULATE(COUNTROWS('manufacturing_clean'), 'manufacturing_clean'[defectstatus] = "1"),
    COUNTROWS('manufacturing_clean')
) * 100
```
> Format sebagai: **Percentage**, Decimal places: 1

### 6. Defect Rate — High vs Low (selisih)
```dax
Defect Rate Delta = 
VAR high_rate = CALCULATE(
    AVERAGE('manufacturing_clean'[defectrate]),
    'manufacturing_clean'[defectstatus] = "1"
)
VAR low_rate = CALCULATE(
    AVERAGE('manufacturing_clean'[defectrate]),
    'manufacturing_clean'[defectstatus] = "0"
)
RETURN ROUND(high_rate - low_rate, 4)
```
> Hasil: **0.879** (High defect 43.7% lebih tinggi dari Low defect)

### 7. Avg Maintenance Hours
```dax
Avg Maintenance Hours = 
ROUND(AVERAGE('manufacturing_clean'[maintenancehours]), 1)
```

### 8. High Defect Avg Defect Rate
```dax
High Defect Rate = 
CALCULATE(
    ROUND(AVERAGE('manufacturing_clean'[defectrate]), 4),
    'manufacturing_clean'[defectstatus] = "1"
)
```

### 9. Low Defect Avg Defect Rate
```dax
Low Defect Rate = 
CALCULATE(
    ROUND(AVERAGE('manufacturing_clean'[defectrate]), 4),
    'manufacturing_clean'[defectstatus] = "0"
)
```

### 10. Safety Incidents (Avg)
```dax
Avg Safety Incidents = 
ROUND(AVERAGE('manufacturing_clean'[safetyincidents]), 2)
```

---

## Formatting Tips

| Measure | Format | Decimal |
|---|---|---|
| Total Records | Whole Number | 0 |
| Avg Defect Rate | Decimal | 2 |
| Avg Quality Score | Decimal | 2 |
| Avg Downtime % | Decimal | 2 |
| % High Defect | Percentage | 1 |
| Defect Rate Delta | Decimal | 4 |

---

## Cara Apply Format di Power BI

1. Klik measure di panel **Fields**
2. Di ribbon **Measure Tools** → **Format** dropdown → pilih format
3. Set **Decimal Places** sesuai tabel di atas

---

## Referensi Nilai Aktual

Berdasarkan data `manufacturing.db` (3.240 records):

| Metric | Nilai |
|---|---|
| Total Records | 3,240 |
| Avg Defect Rate | 2.76% |
| % High Defect | 84.0% |
| High Defect Rate | 2.8894% |
| Low Defect Rate | 2.0103% |
| Defect Rate Delta | +0.8791% |
