# Homigo — ER Diagram & Data Dictionary

## ER Diagram

```mermaid
erDiagram
    USERS ||--o{ LISTINGS : owns
    CAMPUSES ||--o{ LISTINGS : near
    USERS ||--o{ ENQUIRIES : sends
    LISTINGS ||--o{ ENQUIRIES : receives
    USERS ||--o{ REPORTS : submits
    LISTINGS ||--o{ REPORTS : flagged_in

    USERS {
        int user_id PK
        string name
        string email
        string password_hash
        string role
        datetime created_at
    }

    CAMPUSES {
        int campus_id PK
        string campus_name
        string area
    }

    LISTINGS {
        int listing_id PK
        int owner_id FK
        int campus_id FK
        string property_name
        string locality
        float distance_km
        string accommodation_type
        string room_type
        int sharing_capacity
        int monthly_rent
        int deposit
        string food_available
        string wifi_available
        string laundry_available
        string attached_bathroom
        string electricity_included
        string furnishing
        string source
        string verification_status
        string availability_status
        string approval_status
    }

    ENQUIRIES {
        int enquiry_id PK
        int listing_id FK
        int student_id FK
        string message
        datetime created_at
    }

    REPORTS {
        int report_id PK
        int listing_id FK
        int user_id FK
        string reason
        string status
        datetime created_at
    }
```

## Simple Data Dictionary (`listings` Table)

| Column | Type | Description |
| :--- | :--- | :--- |
| `listing_id` | Integer (PK) | Unique ID for each accommodation |
| `owner_id` | Integer (FK) | Links to `users.user_id` (the owner) |
| `campus_id` | Integer (FK) | Links to `campuses.campus_id` (nearest campus) |
| `property_name` | Text | Name of the PG, hostel, or shared flat |
| `locality` | Text | Neighborhood/area (e.g., SG Palya, Hulimavu) |
| `distance_km` | Float | Approximate distance from the associated campus |
| `accommodation_type` | Text | `PG`, `Hostel`, or `Shared Flat` |
| `room_type` | Text | `Single`, `Double`, `Triple`, etc. |
| `sharing_capacity` | Integer | Number of students sharing the room |
| `monthly_rent` | Integer | Monthly rent per person (in ₹) |
| `deposit` | Integer | Security deposit (in ₹) |
| `food_available` | Text | `Yes` / `No` |
| `wifi_available` | Text | `Yes` / `No` |
| `laundry_available` | Text | `Yes` / `No` |
| `attached_bathroom` | Text | `Yes` / `No` |
| `electricity_included` | Text | `Yes` / `No` |
| `furnishing` | Text | `Furnished`, `Semi-Furnished`, or `Unfurnished` |
| `source` | Text | Where the record came from (`Researched` or `Simulated`) |
| `verification_status` | Text | `Verified`, `Pending`, or `Simulated` |
| `availability_status` | Text | `Available` or `Full` |
| `approval_status` | Text | `Pending`, `Approved`, or `Rejected` (for Admin control) |
