# Homigo – Dataset Data Dictionary

## Purpose

This document defines the attributes used in the Homigo accommodation dataset. It ensures that all team members collect and record information consistently.

## Dataset Attributes

| Attribute | Description | Expected Format |
|---|---|---|
| Listing_ID | Unique accommodation identifier | H001, H002 |
| Location | Area of accommodation | SG Palya, BTM Layout, etc. |
| Distance_KM | Approximate distance from campus | Numeric value in km |
| Accommodation_Type | Type of accommodation | PG, Hostel, Flat |
| Room_Type | Room category | AC, Non-AC |
| Sharing_Capacity | Number of occupants sharing | Positive integer |
| Monthly_Rent_Per_Person | Monthly rent per person in INR | Numeric value |
| Deposit | Security deposit in INR | Numeric value |
| Food_Included | Whether food is included | Yes, No, Unknown |
| WiFi_Available | Whether Wi-Fi is available | Yes, No, Unknown |
| Laundry_Available | Whether laundry is available | Yes, No, Unknown |
| Attached_Bathroom | Whether an attached bathroom is available | Yes, No, Unknown |
| Electricity_Included | Whether electricity is included | Yes, No, Unknown |
| Furnished | Whether the accommodation is furnished | Yes, No, Unknown |
| Source_Type | Where the information came from | Survey, Public Listing, Provider |
| Source_Date | Date information was collected | YYYY-MM-DD |
| Last_Verified_Date | Date information was last checked | YYYY-MM-DD |

## Data Collection Rules

1. Each row must represent one accommodation option or room arrangement.
2. Every listing must have a unique Listing_ID.
3. All rental values must be recorded in Indian Rupees (INR).
4. Monthly rent must represent the amount payable per person per month.
5. Unknown information must not be guessed. Record it as Unknown or leave it blank where appropriate.
6. Duplicate listings should be identified before analysis.
7. Record the source and collection date for every listing.
8. Do not include personal contact details or sensitive personal information in the dataset.
9. Verify rental information wherever possible before treating it as current.

## Data Quality

The dataset will be checked for missing values, duplicate records, inconsistent categories and incorrect numerical entries before Machine Learning development.
