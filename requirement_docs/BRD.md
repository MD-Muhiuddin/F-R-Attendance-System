# Business Requirements Document (BRD)
## Project Name: AI-Driven Biometric Attendance System 
### Objective:
 To eliminate "buddy punching" (time-theft) and automate personnel tracking by deploying a high-speed, 128-dimensional facial recognition system. This solution replaces manual entry with a "frictionless" biometric walk-by experience.
### Business OverviewGoal: 
- Administrative Efficiency: Reduce manual attendance processing time by 90%.

- Verification Accuracy: Achieve a 99% accuracy rate in identity verification using HOG-based feature extraction.

- Data Integrity: Maintain a 100% audit trail of employee timestamps with zero orphaned records through relational database constraints.verification.
### In-Scope: 
- Biometric Enrollment: Capturing and storing 128-D face embeddings for staff.

- Real-time Recognition: Sub-second face detection and matching against known encodings.

- Automated Logging: Instantaneous database entry of "On-Time," "Late," or "Cooldown" statuses  based on custom shift logic.

- Shift Management: Configuration of office hours, grace periods, and detection cooldowns.

### Out-of-Scope (Future Increments)
- Payroll integration (automated salary calculation).
- Mobile application for remote check-ins.
- liveness detection . only image recognigition 

## Stakeholders
### SystemAdmin (HR/Manager):
Secure dashboard access (ID/Password), user management (CRUD), and generation of weekly/monthly attendance reports.
### Employees: 
A "frictionless" experience that requires no physical contact or manual input during check-in.
##  Success Metrics (KPIs)Speed:
- Recognition Speed: Identity verification must be completed in $<1.5$ seconds per face.Enrollment
- Speed: Admins must be able to enroll a new user (image capture + database save) in $<60$ seconds.
- System Reliability: 99.9% uptime for the backend API service on the local Linux Mint environment.


 ##  BRD answers 
 
 "Why?" It is high-level and focused on business goals.

- Goal : Reduce manual attendance errors and save time.

- scope: A system that recognizes faces and logs timestamps automatically.

- User Personas: Admin (manages users) and Employees (provide the face).