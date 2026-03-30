# A_MJ03_Client_User_AidanTison
## Dimension Focus: Client / User

The Client/User dimension focuses on logging events that directly impact the user experience, transparency, and accountability of actions taken within MoJ. 
These logs should support user-facing needs such as tracking account activity, resolving disputes (“what happened to my joke?”), and providing a clear audit 
trail of user interactions with the system.

## Recommended Log Events
### 1. User Login (Successful)
**Fields:** `timestamp`, `user_id`, `username`, `source_ip`, `device/browser_info`  
**Level:** INFO  
**Why:** Provides users with a visible record of account access and helps identify unauthorized logins  

### 2. User Logout
**Fields:** `timestamp`, `user_id`, `session_id`    
**Level:** INFO  
**Why:** Tracks session lifecycle and ensures users can verify when their session ended  

### 3. Joke Submission
**Fields:** `timestamp`, `user_id`, `joke_id`, `joke_text` (or hash), `submission_status`  
**Level:** INFO  
**Why:** Enables users to confirm their content was successfully submitted and stored  

### 4. Joke Deletion (User-Initiated)
**Fields:** `timestamp`, `user_id`, `joke_id`, `deletion_reason` (optional)  
**Level:** INFO  
**Why:** Maintains a record of content removal for user accountability and support inquiries  

### 5. Joke Rating Action
**Fields:** `timestamp`, `user_id`, `joke_id`, `rating_value`  
**Level:** INFO  
**Why:** Tracks user engagement and allows users to verify their interactions with content  

### 6. Failed User Action (Permission Denied)
**Fields:** `timestamp`, `user_id`, `attempted_action`, `resource_id`, `failure_reason`  
**Level:** WARNING  
**Why:** Helps users understand why an action failed (e.g., trying to delete another user’s joke)  

### 7. Profile Update
**Fields:** `timestamp`, `user_id`, `fields_changed` (e.g., email, password), `change_status`  
**Level:** INFO  
**Why:** Provides transparency for account changes and helps detect unauthorized modifications  

## Key Risk if Logging is Absent

If user-facing logs are not implemented, MoJ loses the ability to provide transparency and accountability for user actions. For example if a user submits 
a joke and it does not appear in the system, there would be no record to confirm whether the submission either failed, was rejected, or was lost due to a system 
error. This lack of understanding would lead to a poor user experience, increased support requests, and an inability to resolve disputes or debug user-reported issues.

## AI Tools Used

ChatGPT was used to help structure log events, define appropriate fields, and align logging practices with user-facing audit requirements.
