A\_MJ03\_Operational\_sjpagano

Dimension Focus: Operational



The Operational dimension focuses on logging events that help MoJ stay reliable, measurable, and easy to diagnose. These logs should support system health monitoring, incident response, performance analysis, and troubleshooting when endpoints fail or slow down.



Recommended Log Events



1\. API Request Received

Fields: timestamp, request\_id, endpoint, HTTP method, user\_id if authenticated, source\_ip, user\_agent

Level: INFO

Why: Creates a baseline record of traffic across routes like /register, /login, /logout, /jokes, and /admin/users. This helps measure usage patterns and trace requests during incidents.



2\. Login Failure

Fields: timestamp, request\_id, attempted\_username, source\_ip, failure\_reason, endpoint

Level: WARNING

Why: Helps detect authentication problems, brute-force attempts, and repeated invalid credential use. This is important for distinguishing normal user mistakes from suspicious activity.



3\. Unhandled Exception in Route Handler

Fields: timestamp, request\_id, endpoint, exception\_type, stack\_trace, server\_instance

Level: ERROR

Why: Captures crashes or unexpected code paths in routes such as submit\_joke() or list\_users(). This gives developers the exact failure point for debugging.



4\. Validation Failure

Fields: timestamp, request\_id, endpoint, validation\_rule\_failed, field\_name, received\_value\_summary, user\_id if available

Level: INFO

Why: Tracks predictable client-side or input errors, such as missing joke text or overly long submissions. This helps separate bad requests from real system failures.



5\. Database Write Failure

Fields: timestamp, request\_id, operation, model\_name, error\_message, transaction\_status

Level: ERROR

Why: Records when inserts or updates fail, such as failing to save a new user or joke. Database issues are a major operational risk and need clear visibility.



6\. Slow Request Threshold Exceeded

Fields: timestamp, request\_id, endpoint, latency\_ms, threshold\_ms, server\_instance

Level: WARNING

Why: Flags performance degradation before users report a full outage. If /jokes or /login becomes slow, this log helps detect it early.



7\. Unauthorized or Forbidden Access Attempt

Fields: timestamp, request\_id, endpoint, user\_id if authenticated, source\_ip, response\_code, access\_result

Level: WARNING

Why: Shows when a user tries to access restricted routes like /admin/users without permission. This helps identify misconfiguration, role issues, or suspicious access patterns.



8\. Application Startup / Shutdown

Fields: timestamp, event\_type, app\_version, environment, server\_instance, database\_connection\_status

Level: INFO

Why: Confirms when the app starts successfully, when it restarts, and whether the database connection is healthy. This is useful for incident timelines and deployment verification.



Key Risk if Logging is Absent



If operational logging is missing, MoJ may experience outages or performance problems without any clear evidence of what caused them. For example, if the /jokes endpoint starts timing out after deployment, the team would not know whether the cause was a database write failure, a bad code path, or resource exhaustion. That would slow down recovery, make debugging harder, and increase downtime for users.



AI Tools Used



ChatGPT was used to organize the operational logging requirements, map them to the provided Flask routes, and make the document a more readable format.

