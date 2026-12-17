# Homigo — System Architecture & Design Overview

## High-Level Architecture
Homigo uses a simple, modular architecture suited for a beginner-friendly academic Data Science and web project:

1. **Presentation Layer (Frontend):** HTML, CSS, and basic JavaScript rendered via Flask templates for discovery, comparison, dashboards, policy reading, and chat.
2. **Application Layer (Backend — Flask):** Manages routing, authentication, role-based access control (Student, Owner, Admin), database queries, and chatbot orchestration.
3. **Data Layer (SQLite):** Stores structured records for users, campuses, localities, accommodations, enquiries, and reported issues.
4. **AI & Data Science Layer:**
   - **Data Science:** Pandas, NumPy, Matplotlib, and Seaborn for data cleaning, exploratory data analysis (EDA), and optional rent modeling if dataset size/quality supports it.
   - **AI Chatbot:** Queries the database first for matching accommodations, then passes only those results to an LLM API so responses stay grounded in real data.

## Text Architecture Diagram
[User Browser (Student / Owner / Admin)]
                  |
                  v
         [Flask Web Server]
          /       |        \
         v        v         v
   [SQLite DB] [DS / EDA] [DB Search -> LLM API]
