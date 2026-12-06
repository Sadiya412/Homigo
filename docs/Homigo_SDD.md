# HOMIGO
## Your Campus, Your Comfort, Your Stay.

# Software Design Document (SDD)

**Project Title:** Homigo – Student Accommodation Discovery, Comparison and Rent Prediction System

**Project Domain:** Data Science, Machine Learning and Web Development

**Project Location:** SG Palya and nearby areas, Bengaluru, Karnataka

**Institution:** Christ University, Bengaluru

**Programme:** B.Sc. Data Science and Mathematics

**Project Status:** Planning and Development

---

# 1. INTRODUCTION

## 1.1 Project Overview

Homigo is a student-focused web application designed to help students discover, compare and understand accommodation options near their college.

The project focuses on SG Palya and nearby areas around Christ University Central Campus, Bengaluru.

Students moving to a new city often face difficulties finding suitable accommodation within their budget. Information about Paying Guest (PG) accommodations, hostels and shared flats is available across different platforms and sources, making it difficult to compare rental prices, facilities and locations.

Homigo aims to simplify this process by providing a centralised platform where students can explore accommodation options, compare facilities, understand locality-wise rental trends and obtain estimated monthly rent using Machine Learning.

The system will consider factors such as location, accommodation type, room type, sharing capacity, available facilities and distance from campus to estimate monthly rent per person.

Machine Learning algorithms such as Linear Regression and Random Forest Regression will be explored and evaluated to identify a suitable prediction model.

Homigo will also provide budget-based filtering and data visualisations to help students make informed accommodation decisions.

## 1.2 Problem Statement

Students searching for accommodation near colleges often face difficulties finding organised and comparable information about rental prices, facilities and nearby locations.

The lack of a centralised comparison platform makes it difficult to identify affordable accommodation and understand whether the quoted rent is reasonable.

Homigo aims to address this problem by combining accommodation information, rental price estimation, locality comparisons and budget-based filtering in a single web application.

## 1.3 Purpose of the Project

The purpose of Homigo is to develop an accessible and student-friendly platform that supports accommodation discovery and rental price understanding.

The project combines Data Science, Machine Learning, database management and web development to provide useful information for students looking for accommodation near their college.

---

# 2. OBJECTIVES AND SCOPE

## 2.1 Objectives

The main objectives of Homigo are:

1. To collect and organise student accommodation data from SG Palya and nearby areas in Bengaluru.
2. To develop a centralised platform for exploring PGs, hostels and shared flats.
3. To predict approximate monthly accommodation rent using Machine Learning techniques.
4. To analyse how location, room type, sharing capacity and facilities influence rental prices.
5. To compare average rental prices across different localities.
6. To provide budget-based filtering for students.
7. To present rental trends through charts and visualisations.
8. To develop a user-friendly web application integrating the prediction model with a database.

## 2.2 Project Scope

Homigo will initially focus on student accommodation around Christ University Central Campus, Bengaluru.

The geographical areas under consideration include:

- SG Palya
- Tavarekere
- BTM Layout
- Madiwala
- Adugodi
- Nearby parts of Koramangala

The final geographical coverage will depend on the availability and quality of collected accommodation data.

The system will include:

- Accommodation exploration.
- Monthly rent prediction.
- Locality-wise rental comparison.
- Budget-based filtering.
- Facility-based comparison.
- Rental data visualisation.
- Accommodation listing management.

## 2.3 Scope Limitations

The project will not initially include:

- Online accommodation booking.
- Online rent payments.
- Rental agreement generation.
- Guaranteed real-time accommodation availability.
- A complete Bengaluru-wide accommodation database.

The system will provide estimates and comparisons based on the available dataset. Predictions will not be treated as guaranteed rental prices.

---

# 3. SYSTEM REQUIREMENTS AND ARCHITECTURE

## 3.1 Functional Requirements

The system should allow users to:

1. View accommodation listings.
2. Filter accommodation based on location, type and budget.
3. View details such as rent, sharing capacity and available facilities.
4. Enter accommodation details to receive an estimated monthly rent.
5. Compare rental prices across different localities.
6. View charts showing rental trends and facility-based price differences.
7. Access the application through a simple web interface.

The administrator should be able to:

1. Add accommodation records.
2. Update existing accommodation details.
3. Delete outdated or incorrect records.
4. Maintain the accommodation dataset.
5. Review prediction records where required.

## 3.2 Non-Functional Requirements

**Usability:** The interface should be simple and easy to navigate.

**Performance:** Searches and predictions should return results within a reasonable time.

**Reliability:** The system should process valid inputs consistently.

**Maintainability:** The application should have a modular structure.

**Data Accuracy:** The system should use cleaned and verified data wherever possible.

**Scalability:** The system should allow additional localities and accommodation records to be added.

## 3.3 System Architecture

Homigo will follow a client-server architecture.

The frontend will collect user inputs and display accommodation information. The Flask backend will process requests, communicate with the SQLite database and interact with the trained Machine Learning model.

The system will consist of four main layers:

1. Presentation Layer – HTML, CSS and JavaScript.
2. Application Layer – Python and Flask.
3. Data Layer – SQLite database.
4. Machine Learning Layer – Scikit-learn prediction model.

### System Workflow

User → Web Interface → Flask Backend → Database / ML Model → Processed Result → User Interface

---

# 4. MODULE DESIGN

Homigo will consist of the following modules.

## 4.1 Accommodation Explorer

This module will allow students to browse accommodation records.

It will display:

- Accommodation name or listing ID.
- Location.
- Accommodation type.
- Monthly rent.
- Sharing capacity.
- Room type.
- Available facilities.

## 4.2 Rent Prediction Module

This is one of the main modules of Homigo.

Users will enter details such as:

- Location.
- Accommodation type.
- Room type.
- Number of people sharing.
- Food availability.
- Wi-Fi availability.
- Laundry facilities.
- Distance from campus.

The trained Machine Learning model will process these inputs and estimate the approximate monthly rent per person.

## 4.3 Locality Comparison Module

This module will compare rental trends across different localities.

It will display:

- Average monthly rent by locality.
- Rent differences between accommodation types.
- Price comparisons based on sharing arrangements.
- Facility-based rental comparisons.

## 4.4 Budget Filter Module

This module will allow users to specify a preferred monthly budget.

The system will filter accommodation records and display matching options from the available dataset.

## 4.5 Data Visualisation Module

This module will present rental information through charts and graphs.

Possible visualisations include:

- Average rent by locality.
- Rent distribution.
- Rent by accommodation type.
- Rent based on sharing capacity.
- Comparison of facilities and rental prices.

## 4.6 Admin Module

The administrator will manage accommodation records and maintain the database.

This will include adding, updating and removing accommodation information.

---

# 5. DATASET DESIGN AND DATABASE DESIGN

## 5.1 Dataset Description

The dataset will contain information about student accommodation in SG Palya and nearby areas.

Each row will represent one accommodation listing or room option.

Data collection may involve:

- Public accommodation listings, subject to their terms.
- Voluntary student surveys.
- Direct information from accommodation providers.

The collected data will be cleaned and processed before being used for analysis and Machine Learning.

## 5.2 Proposed Dataset Attributes

| Attribute | Description |
|---|---|
| Listing_ID | Unique identification number |
| Location | Area where accommodation is situated |
| Distance_KM | Distance from campus |
| Accommodation_Type | PG, Hostel or Flat |
| Room_Type | AC or Non-AC |
| Sharing | Number of occupants sharing |
| Monthly_Rent | Monthly rent per person |
| Deposit | Security deposit |
| Food | Whether food is included |
| WiFi | Whether Wi-Fi is available |
| Laundry | Whether laundry is available |
| Attached_Bathroom | Whether an attached bathroom is available |
| Electricity_Included | Whether electricity is included |
| Furnished | Whether accommodation is furnished |
| Source_Date | Date information was collected |

Additional fields may be introduced depending on data availability.

The dataset should retain source and verification dates so that outdated rental information can be identified.

## 5.3 Data Preprocessing

The following preprocessing steps will be performed:

1. Removing duplicate records.
2. Handling missing values.
3. Correcting inconsistent entries.
4. Encoding categorical variables.
5. Checking for unusual rental values.
6. Selecting relevant features.
7. Splitting the dataset into training and testing sets.

## 5.4 Database Design

Homigo will use SQLite to store accommodation details and prediction history.

### Table 1: Accommodation

| Field | Description |
|---|---|
| accommodation_id | Primary Key |
| location | Accommodation location |
| distance_km | Distance from campus |
| accommodation_type | PG, Hostel or Flat |
| room_type | Room category |
| sharing_capacity | Number of occupants |
| monthly_rent | Monthly rent per person |
| deposit | Security deposit |
| food_included | Food availability |
| wifi_available | Wi-Fi availability |
| laundry_available | Laundry availability |
| furnished | Furnishing status |

### Table 2: Prediction_History

| Field | Description |
|---|---|
| prediction_id | Primary Key |
| accommodation_id | Foreign Key, nullable |
| location | Selected location |
| accommodation_type | Selected accommodation type |
| sharing_capacity | Selected sharing capacity |
| predicted_rent | Estimated monthly rent |
| prediction_date | Date of prediction |

### Database Relationship

One accommodation record can be associated with multiple prediction records.

The accommodation_id in Prediction_History will reference the Accommodation table. It may be NULL when a prediction is generated using custom user inputs rather than an existing accommodation listing.

---

# 6. UI/UX DESIGN

Homigo will have a simple, modern and student-friendly interface.

The design will follow a youthful, friendly and colourful visual identity.

**Project Name:** Homigo

**Tagline:** Your campus, your comfort, your stay.

## 6.1 Proposed Colour Palette

- Coral: #F07850
- Yellow: #F6C85F
- Sage Green: #82BFA0
- Blue: #7598D5
- Soft Pink: #F2A9B8

The interface will use these colours consistently while maintaining readability and a clean layout.

## 6.2 Proposed Application Screens

### 1. Home Page
- Homigo logo and tagline.
- Introduction to the platform.
- Quick access to accommodation search.
- Rent prediction section.
- Overview of key features.

### 2. Accommodation Explorer
- List of accommodation options.
- Location and budget filters.
- Accommodation type filters.
- Facility information.

### 3. Rent Prediction Page
- Input form for accommodation details.
- Prediction button.
- Estimated monthly rent result.

### 4. Locality Comparison Page
- Comparison of nearby localities.
- Average rent charts.
- Accommodation-type comparisons.

### 5. Budget Page
- Budget input or selection.
- Matching accommodation records.
- Rent and facility details.

### 6. About Page
- Project introduction.
- Project objectives.
- Information about the system.

---

# 7. BACKEND DESIGN AND TECHNOLOGIES USED

## 7.1 Frontend Technologies

**HTML:** Used to structure the web pages.

**CSS:** Used for styling, layout and responsive design.

**JavaScript:** Used for client-side interactions, form handling and dynamic page behaviour.

## 7.2 Backend Technologies

**Python:** Main programming language used for application development and Machine Learning.

**Flask:** Python web framework used to handle user requests and connect the frontend, database and prediction model.

## 7.3 Database

**SQLite:** Used to store accommodation details and prediction history.

## 7.4 Data Processing

**Pandas:** Used for dataset handling, cleaning and analysis.

**NumPy:** Used for numerical operations and data processing.

## 7.5 Machine Learning

**Scikit-learn:** Used to build, train and evaluate the rent prediction models.

The proposed algorithms are:

- Linear Regression.
- Random Forest Regression.

Both models will be trained and evaluated using the collected dataset. A suitable model will be selected based on its performance and reliability.

## 7.6 Data Visualisation

**Matplotlib and Seaborn:** Used to create charts and graphs for rental analysis and locality comparisons.

## 7.7 Development Tools

- Visual Studio Code.
- Jupyter Notebook.
- Python environment.
- Web browser for application testing.

## 7.8 Machine Learning Workflow

1. Collect accommodation data.
2. Clean and preprocess the dataset.
3. Perform Exploratory Data Analysis (EDA).
4. Select relevant input features.
5. Split the dataset into training and testing sets.
6. Train Linear Regression and Random Forest Regression models.
7. Evaluate both models.
8. Select a suitable model.
9. Save the trained model.
10. Integrate the model with the Flask backend.

The target variable will be **Monthly_Rent per person**.

## 7.9 Model Evaluation

The models will be evaluated using:

**Mean Absolute Error (MAE):** Measures the average absolute difference between actual and predicted rent.

**Root Mean Squared Error (RMSE):** Measures prediction error while giving greater weight to larger errors.

**R-squared (R²):** Indicates how much variation in rent is explained by the model.

A baseline prediction will also be considered to understand whether the trained models provide a meaningful improvement.

---

# 8. TESTING AND EXPECTED OUTCOMES

## 8.1 Testing

### Unit Testing
Individual modules such as filtering, prediction and database operations will be tested separately.

### Integration Testing
The frontend, Flask backend, SQLite database and Machine Learning model will be tested together.

### Functional Testing
The system will be checked to ensure that all features work according to the requirements.

### Model Testing
The prediction model will be evaluated using MAE, RMSE and R².

### Usability Testing
The application will be tested to ensure that students can navigate the platform and understand the results easily.

## 8.2 Expected Outcomes

The completed Homigo system is expected to:

1. Provide a centralised platform for exploring student accommodation.
2. Display accommodation information from SG Palya and nearby areas.
3. Estimate monthly rent using Machine Learning.
4. Help students compare accommodation options.
5. Provide locality-wise rental comparisons.
6. Allow students to filter accommodation based on budget.
7. Display rental trends through charts and graphs.
8. Demonstrate the practical application of Data Science and Machine Learning in solving a student-related problem.

---

# 9. PROJECT TIMELINE

The project is planned to be completed over six weeks.

| Week | Planned Activities |
|---|---|
| Week 1 | Requirement analysis, project planning and system design |
| Week 2 | Dataset collection, cleaning and preprocessing |
| Week 3 | Exploratory Data Analysis and Machine Learning model development |
| Week 4 | Frontend development using HTML, CSS and JavaScript |
| Week 5 | Backend development, database integration and model integration |
| Week 6 | Testing, evaluation, documentation and final presentation |

The timeline may be adjusted based on project progress and data availability.

---

# 10. TEAM PLAN

The project tasks will be divided among team members according to their responsibilities.

| Team Member | Responsibility |
|---|---|
| Member 1 | Frontend development and UI/UX design |
| Member 2 | Backend development and database management |
| Member 3 | Data collection, cleaning and exploratory analysis |
| Member 4 | Machine Learning model development and evaluation |

All team members will contribute to system integration, testing, documentation and the final presentation.

Actual team-member names and assigned responsibilities will be added once finalised.

---

# 11. REFERENCES

The following official documentation and learning resources will be referred to during project development:

1. Python Documentation – https://docs.python.org/3/
2. Flask Documentation – https://flask.palletsprojects.com/
3. Pandas Documentation – https://pandas.pydata.org/docs/
4. NumPy Documentation – https://numpy.org/doc/
5. Scikit-learn Documentation – https://scikit-learn.org/stable/
6. SQLite Documentation – https://www.sqlite.org/docs.html
7. Matplotlib Documentation – https://matplotlib.org/stable/
8. Seaborn Documentation – https://seaborn.pydata.org/

Additional research papers and relevant sources on rental price prediction, regression techniques and student accommodation will be included as they are consulted.

---

# 12. CONCLUSION

Homigo aims to make student accommodation discovery simpler by combining accommodation information, rental price prediction and locality-based analysis in one platform.

By using Data Science, Machine Learning and web development technologies, the system will help students explore accommodation options, understand approximate rental costs and compare available choices based on their requirements.

The project demonstrates how data-driven solutions can be applied to a practical problem faced by students moving to a new city.
