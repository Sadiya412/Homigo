# Homigo — Dataset Collection Strategy

## Target Scope
- Cover all four Bengaluru Christ University campuses: **Central Campus**, **Bannerghatta Road Campus**, **Kengeri Campus**, and **Yeshwanthpur Campus**.
- Include a mix of **PG**, **Hostel**, and **Shared Flat** records across the confirmed localities.
- Collect a clean, manageable dataset of real researched records (for example, as many verified public listings as practical across the four campus areas, even if counts vary by campus).

## Real Data Only Policy
- **Researched (`source = Researched`):** All records in the dataset will come from real, publicly available student housing listings or information gathered during research around the target localities.
- **No Simulated Data:** We will not generate fake or simulated property records. If a certain detail (such as deposit or exact distance) is not listed publicly, we will leave it blank/unknown rather than inventing a number.
- **Transparency Rule:** Every row will record its `source` and `verification_status` (`Verified` or `Unverified` / `Pending`), and we will be transparent about dataset size and any missing fields during EDA and modeling.

## Data Quality Checks Before Analysis
- Consistent spelling for campuses, localities, accommodation types, and `Yes`/`No` amenity columns.
- No negative or impossible rents, deposits, distances, or sharing counts.
- Honest handling of missing values (keeping `NaN`/blank where not publicly stated rather than guessing).
