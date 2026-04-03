# A_MJ03_Regulatory_patelprr

## Dimension Focus: Regulatory / Compliance

The Regulatory/Compliance dimension focuses on ensuring MoJ meets legal, ethical, and security obligations. These logs are important for audit trails, accountability, and protecting user data. They help answer questions like “who accessed what and when” and allow the system to investigate security incidents and maintain user trust.

---

## Recommended Log Events

### 1. Failed Login Attempt

**Fields:** timestamp, username_attempted, source_ip, failure_reason
**Level:** WARNING
**Why:** Helps detect suspicious login behavior and creates an audit trail for security monitoring

---

### 2. Successful Login

**Fields:** timestamp, user_id, source_ip, session_id
**Level:** INFO
**Why:** Tracks user access and ensures accountability for user sessions

---

### 3. User Data Access

**Fields:** timestamp, user_id, accessed_resource, action_type
**Level:** INFO
**Why:** Important for compliance to track who accessed system data

---

### 4. Permission Denied Event

**Fields:** timestamp, user_id, attempted_action, resource, reason
**Level:** WARNING
**Why:** Logs unauthorized access attempts for security and auditing

---

### 5. Data Modification (Create/Edit/Delete Joke)

**Fields:** timestamp, user_id, action_type, joke_id
**Level:** INFO
**Why:** Ensures traceability of changes made to system data

---

### 6. Account Creation

**Fields:** timestamp, user_id, source_ip, registration_method
**Level:** INFO
**Why:** Maintains a record of user registration for auditing purposes

---

### 7. Multiple Failed Login Attempts (Threshold Exceeded)

**Fields:** timestamp, username, attempt_count, source_ip
**Level:** CRITICAL
**Why:** Indicates a potential attack and requires immediate attention

---

## Key Risk if Logging is Absent

If regulatory logging is not implemented, MoJ will lack accountability and auditability. For example, if a user’s account is accessed without permission, there would be no record of login activity or IP addresses to investigate the issue. This could lead to security risks, unresolved incidents, and loss of user trust.

---

## AI Tools Used

ChatGPT was used to help structure the logging events and ensure alignment with compliance and security requirements.
