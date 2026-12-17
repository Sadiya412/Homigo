# Homigo — Use Cases & User Flows

## Use-Case Diagram

```mermaid
flowchart LR
    S[Student / Viewer]
    O[Accommodation Owner]
    A[Admin]

    subgraph Homigo System
        UC1[Register & Login]
        UC2[Search, Filter & Compare Listings]
        UC3[View Property Details & Policies]
        UC4[Use AI Chatbot]
        UC5[Report Issue / Submit Enquiry]
        UC6[Manage Own Listings & Availability]
        UC7[Approve Listings & Manage Users]
        UC8[Handle Reports & View Stats]
    end

    S --> UC1
    S --> UC2
    S --> UC3
    S --> UC4
    S --> UC5

    O --> UC1
    O --> UC3
    O --> UC4
    O --> UC6

    A --> UC1
    A --> UC3
    A --> UC7
    A --> UC8
```

## Key User Flows
1. **Student Discovery Flow:** Open Explorer -> filter by campus, locality, budget, sharing, or facilities -> select 2 to 4 items to compare -> open Property Details -> report an issue or ask the AI Chatbot.
2. **Owner Listing Flow:** Register as Owner -> log in -> create a listing (status starts as pending/review) -> update availability or details on own listings -> view student enquiries.
3. **Admin Moderation Flow:** Log in as Admin -> review pending listings and approve/reject -> resolve reported issues -> manage users/listings and check platform stats.
