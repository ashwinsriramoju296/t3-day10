# Track 3 dataset register

Ashwin said "Use 26 datasets only" but the list has not been sent. Until it arrives, use only datasets in this register. Every dataset here is real and was checked by search on 2026-12-20. No fake numbers. Cite dataset name in every PRD.

| # | Dataset | Source / author | What it is | Used by | Checked |
|---|---|---|---|---|---|
| 1 | Turbofan Engine Degradation Simulation Data Set (C-MAPSS) | NASA Ames PCoE; A. Saxena and K. Goebel (2008), NASA Prognostics Data Repository | 4 subsets, 21 sensor channels, run-to-failure trajectories, RUL test values | RIGPULSE (FDC T3 D1 P1) | Tavily: nasa.gov PCoE datasets page |
| 2 | Chest X-Ray Images (Pneumonia) | Kaggle, Paul Mooney; 5,856 images, 2 GB, NORMAL / PNEUMONIA, pediatric, Guangzhou Women and Children's Medical Center | binary chest X-ray image set | PNEUMOFLAG (FDC T3 D1 P2) | Tavily: kaggle.com/datasets/paultimothymooney/chest-xray-pneumonia |
| 3 | Telco Customer Churn (IBM sample) | Kaggle, blastchar; IBM sample; 7,043 records, 21 columns; fictional telco | customer tenure, contract, monthly charges, services, churn flag | FDAIPM Bahrain telecom prototype (T4 D1 P2) | Tavily: kaggle.com/datasets/blastchar/telco-customer-churn |
| 4 | Hotel Booking Demand | Kaggle, posted by Jesse Mostipak; original Antonio, Almeida, Nunes, Data in Brief Vol 22, Feb 2019 | city hotel and resort hotel bookings, lead time, deposit type, ADR, cancellation flag | RATEKEEPER (FDC T3 D1 P3) | Tavily: kaggle.com Hotel Booking Demand |
| 5 | Solar Power Generation Data | Kaggle, Ani Kannal; 2 solar plants in India, 34 days, inverter-level power generation plus plant-level sensor data, 4 CSV files | inverter DC/AC power, daily yield, total yield per source key | HELIOSCOPE (FDC T3 D10 P1) | Kaggle metadata API: anikannal/solar-power-generation-data (84,344 downloads, CC copyright-authors) |
| 6 | Water chemistry analysis at Carlsbad Desalination Plant (BCO-DMO 564132) | Adina Paytan, Donald Potts, Brent Haddad (UC Santa Cruz); BCO-DMO dataset 564132, NSF OCE-1325649 | 248 rows, 15 params: salinity, temp, pH, chlorophyll-a, DOC, NO3, PO4, SiO, intake/outfall, 2014-2016 | DESALIQ (FDC T3 D10 P2) | Firecrawl: bco-dmo.org/dataset/564132 (CC-BY-4.0) |
| 7 | Flight Delay Dataset 2024 | Kaggle, Hrishit Patil; sourced from BTS TranStats; ~7M rows, 35 columns, CC0-1.0 | on-time performance, delays by cause, cancellations, diversions, 2024 domestic US flights | SKYFLOW (FDC T3 D10 P3) | Kaggle metadata API: hrishitpatil/flight-data-2024 (10,228 downloads, CC0-1.0) |

To add: verify the dataset page first, then add a row here.
