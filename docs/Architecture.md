 Overall Architecture
 ---------------------
                    User
                     │
             Streamlit Web UI
                     │
               FastAPI Backend
                     │
      ┌──────────────┼──────────────┐
      │              │              │
 SQL Intelligence   RAG Engine   Agent Engine
      │              │              │
      └──────────────┼──────────────┘
                     │
              Database Service
                     │
             SQLAlchemy ORM
                     │
         SQLite / PostgreSQL

AI Pipeline (Future) - AI Pipeline (Future)
--------------------

Question
   │
Intent Detection
   │
Schema Retrieval
   │
Business Glossary Lookup
   │
SQL Planning
   │
SQL Generation
   │
Validation
   │
Execution
   │
Business Insights
   │
Visualization


Database Strategy
------------------
Development: SQLite
Enterprise Target: PostgreSQL
ORM: SQLAlchemy
Migration Tool: Alembic