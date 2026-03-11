# SQL vs NoSQL Decision Record

---

# 1. Decision Summary

After reviewing individual research and discussing the Ministry of Jokes system requirements, the team decided to use **PostgreSQL (SQL relational database)** as the database engine.

The first reason is that the MoJ data model is highly relational. The system stores users, jokes, ratings with three dimensions (funniness, appropriateness, originality), AI quality scores, and activity logs. These entities are strongly connected through relationships such as users submitting jokes and users rating jokes. A relational database like PostgreSQL provides foreign keys, constraints, and joins that maintain these relationships reliably.

The second reason is performance for browse queries. The Ministry Vision requires supporting **2 million jokes with sub-200ms browse queries**. SQL databases are optimized for indexed searches, aggregations, and joins, which are necessary for features like finding top-rated jokes, retrieving jokes by a user, and comparing AI scores to user ratings.

---

# 2. Strongest Counterargument

The strongest argument for choosing **a NoSQL database such as MongoDB** is flexibility and scalability. NoSQL databases allow schema-less document storage, which makes it easier to evolve the data model over time without modifying rigid table structures.

For example, jokes could be stored as documents containing metadata, tags, AI scores, and rating summaries in one place. This could reduce the need for joins and potentially improve performance for certain read operations. Additionally, NoSQL systems often support horizontal scaling more easily, which could be beneficial if the Ministry grows significantly beyond the projected **600,000 users**.

While these advantages are real, the team determined that the relational structure of the MoJ data model makes SQL a better overall fit.

---

# 3. Ethical Challenge

## Hardest Data Minimization / Right-to-Erasure Problem

The most difficult ethical challenge involves implementing **user deletion while preserving system integrity**.

User accounts connect to multiple tables, including:

- users
- ratings
- jokes
- activity_logs

Each rating connects a user to a joke and includes three rating values. If a user exercises their **right to erasure**, the system must remove the user’s identity and related records. However, removing these ratings could change the **average rating scores or rankings for jokes**, which affects how jokes appear in browse results.

Deleting a user therefore requires recalculating or updating aggregate rating statistics while ensuring the system remains consistent.

## When This Becomes Concrete

This issue becomes concrete when the team implements the **ratings system and user account management**, which will occur during **Cycle 2 of development** when database schema design and deletion rules are finalized. At that stage, the system must either properly support cascading deletion or deliberately anonymize rating records while preserving statistical calculations.

---

# 4. Synthesis Reflection

During the meeting discussion, the team realized that the **complexity of the ratings system** was more significant than initially considered during individual research. Several members originally focused on scalability arguments, but the discussion highlighted that maintaining **data integrity across users, jokes, and ratings** is the central technical challenge. The meeting helped shift the focus from general database comparisons to how each model supports the actual MoJ data relationships.

---

# 5. Individual Positions

### Affirmation — @tiffany



---

### Affirmation — @aidan
The Vision specifies a requirement for sub-200ms response times on browse queries while supporting a dataset of 2 million jokes and hundreds of thousands of users. Meeting this requirement depends heavily on efficient querying and indexing across structured data. PostgreSQL provides strong indexing strategies, query planning, and aggregation capabilities that make it well-suited for retrieving and sorting jokes by criteria such as rating averages, submission time, or topic tags. These browse queries will likely involve combining information from multiple entities, including jokes, ratings, and users. A relational database allows these relationships to be expressed directly through indexed tables and join operations, which helps maintain predictable performance as the dataset grows. Given the Vision’s emphasis on fast browse queries at scale, PostgreSQL provides a reliable and well-understood path to achieving the required response times without introducing the data duplication or query complexity that a document-oriented NoSQL system might require.


---

### Affirmation — @pratik
** PostgreSQL.**
The Vision requires three-dimensional attributed ratings linked to user identity and scale to 600,000 users with millions of jokes, and that structure is naturally relational because one user can rate many jokes and one joke can be rated by many users. PostgreSQL fits this cleanly with join tables and reliable queries across connected data, which matters for browse queries and analytics as the dataset grows. The Vision also requires right-to-erasure in every jurisdiction, and PostgreSQL makes it easier to delete a user and consistently remove linked records using enforced relationships; the hard part is not the delete itself but deciding how to recompute aggregates like joke averages and rankings after ratings are removed, which we will need to handle once we introduce rating summaries or leaderboards.

---

### Affirmation — @prakruti

One of the key requirements in the Vision is the **right-to-erasure obligation in every jurisdiction where the Ministry operates**. Implementing this requirement requires removing user data and all related records consistently. PostgreSQL supports cascading deletes and strong referential integrity, which makes it easier to remove linked data across multiple tables such as ratings and activity logs. Because the MoJ data model is highly relational, a SQL database provides the most reliable approach for implementing deletion policies correctly.

---

### Affirmation — @samuel
I recommend using PostgreSQL because its normalized relational model and ACID transactions satisfy the Vision’s requirement for three-dimensional attributed ratings linked to user identity, allowing for many-to-many and many-to-one relationships and efficient indexed joins. Its mutability and transactional guarantees are perfect for the Right-to-erasure obligation across jurisdictions, and its indexing, partitioning, materialized views and replication patterns make meeting the 2 million jokes; sub-200ms response on browse queries performance target possible.
