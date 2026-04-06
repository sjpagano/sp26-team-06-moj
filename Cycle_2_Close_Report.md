# Cycle 2 Close — Security, Features & Observability
## 1. Changes This Cycle  

### Authentication & Roles (ICEX 5):    
**PR-Link:**  https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/14

**Summary:**  


### Security CI (ICEX 6):  
**PR-Link:**  https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/15

**Summary:**   


### Rating System (ICEX 7):  
**PR-Link:** https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/21

**Summary:**


### Structured Logging (ICEX 8):  
**PR-Link:**  https://github.iu.edu/csci-p465-p565/sp26-team-06-moj/pull/22

**Summary:** 


### Bug fixes / other: [Any additional PRs merged during Cycle 2]  
**PR-Link:**

**Summary:** 

-----

## 2. Design Choices  

### Idempotency Pattern (Ratings):    

&emsp;The team implemented an idempotent rating system using **POST** for creation and **PUT** for updates, enforcing the rule that each user may only submit one rating per joke. This decision was supported by a database-level `UniqueConstraint` on the combination of user ID and joke ID, which guarantees data integrity regardless of API behavior.
An alternative approach considered was allowing multiple ratings per user per joke, which would require removing the `UniqueConstraint` and introducing additional logic to aggregate or version ratings. However, this would complicate both the data model and API methods, making it harder to interpret user intent and maintain consistency.
The chosen approach simplifies both the API and database design while enforcing a clear business rule: a user has exactly one opinion per joke at any given time.  

### Logging Architecture:  

&emsp;The team implemented structured JSON logging with a custom formatter rather than plain text logging. This decision was driven by the need to support our needs around log data at the time, but theoertically including developers, operators, support personnel, and potential compliance requirements depending on the actual scale of the application.
Structured logging allows logs to be easily parsed, filtered, and analyzed programmatically, enabling better observability and debugging capabilities. The custom JSON formatter was designed to dynamically merge additional contextual fields into each log entry, such as user identifiers and request metadata.  
This design follows the Separation of Policy and Mechanism principle:  

- **Policy:** what gets logged (log calls in routes and business logic)
- **Mechanism:** how logs are formatted and emitted (central logging configuration and formatter)  

This separation allows the team to modify logging output formats without changing application logic, improving maintainability and flexibility.  

### Security CI Policy: 

&emsp;The team chose to implement `pip-audit` in the CI pipeline as an advisory check rather than a blocking requirement. This decision was made to balance security awareness with development velocity.
An alternative approach would have been to fail the CI pipeline on any detected vulnerability, but this could block development due to issues outside the team’s immediate control such as transitive dependencies.
By running `pip-audit` with a non-blocking configuration, the team was able ensure visibility into vulnerabilities while allowing development to continue, with the expectation that critical issues will be addressed eventually.

### Feature Modularity (Rating System):  

&emsp;The rating system was implemented as a separate module including its own routes and tests. This reflects a commitment to Separation of Concerns, ensuring that rating functionality is isolated from other parts of the application.
While this modular approach introduces some overhead in terms of structure and coordination between components, it improves maintainability, testability, and scalability. Future changes to the rating system can be made with minimal impact on unrelated features.

-----

## 3. Test Health  
### 3a. Coverage snapshot  


### 3b. Edge cases explicitly tested  


### 3c. What chose not to test  

&emsp;

-----

## 4. Team Retrospective  
**Start**  
- 1
- 2

**Stop**  
- 1
- 2

**Continue**  
- 1
- 2

**Cycle 3 Focus**  

&emsp;

-----

## 5. Feed-Forward  

&emsp;

-----
  
## 6. Ethical Reflection  

&emsp;
