# Week 1 - Data Source Inventory and Quality Assessment

## 1. Appointment dataset
File: da_healthcare_appointments.csv
Records: 2,000
Columns: 15
Missing cells: 0
Duplicate rows: 0
Duplicate appointment IDs: 0
No-show appointments: 324 (16.2%)

Available information:
Appointment and booking dates, specialty, department, patient ID, doctor ID, no-show status, waiting time, consultation duration, insurance type and age group.

Assessment:
The dataset is complete with no missing cells or duplicate appointment IDs. It can support appointment and no-show analysis. It does not independently establish the complete patient journey from advertisement to surgery.

## 2. Patient satisfaction dataset
File: sunrise_patient_satisfaction.csv
Records: 600
Columns: 13
Missing cells: 163
Duplicate rows: 0
Duplicate survey IDs: 0

Missing information:
All 163 missing cells are in feedback_comment. This represents 27.2% of feedback comments.

Available information:
Hospital, department, survey date, patient type, doctor, nurse, cleanliness, waiting-time and billing ratings, overall satisfaction and recommendation responses.

Assessment:
The structured rating fields have no missing values. The missing comments limit qualitative feedback analysis but do not prevent analysis of the available ratings.

## 3. Resource utilisation dataset
File: sunrise_resource_utilisation.csv
Records: 400
Columns: 14
Missing cells: 0
Duplicate rows: 0
Duplicate record IDs: 0

Available information:
Hospital, department, date, bed capacity, occupied beds, ICU capacity, ICU occupancy, scheduled and completed surgeries, staff attendance, average waiting time and readmissions.

Data quality warnings:
- Occupied beds exceed total beds in 175 records.
- ICU beds occupied exceed ICU beds total in 175 records.
- Completed surgeries exceed scheduled surgeries in 182 records.

Assessment:
There are no missing cells or duplicate record IDs, but the capacity and surgery-count inconsistencies make some operational metrics unreliable until clarified.

## 4. Overall data completeness and reliability

The three datasets provide useful information about appointments, patient satisfaction and hospital resource utilisation.

However, they do not provide all information required to measure the complete funnel:
Advertisement click -> Enquiry -> Consultation -> Diagnostics -> Booking -> Surgery -> Follow-up.

The following information is missing or not available in a linkable form:
- Advertisement clicks and campaign details.
- Patient enquiries and enquiry dates.
- Diagnostic completion and outcomes.
- Patient-level links between appointments and completed surgeries.
- Follow-up completion.
- Revenue or average revenue per surgery.

## 5. Questions for the stakeholder

1. Can the organisation provide advertisement click and campaign data?
2. Is there an enquiry register with patient IDs and enquiry dates?
3. Can diagnostic records be linked to patient IDs?
4. Can appointment records be linked to surgery and follow-up records?
5. Can the organisation provide revenue or average surgery value?
6. Why do some resource records show occupied beds above capacity and completed surgeries above scheduled surgeries?

## 6. Conclusion

The available datasets are suitable for initial appointment, satisfaction and resource-utilisation analysis, subject to the identified quality issues.

A complete funnel conversion analysis, statistically supported leakage ranking and revenue-impact model cannot yet be calculated reliably. Additional linked funnel-stage and financial data are required.
