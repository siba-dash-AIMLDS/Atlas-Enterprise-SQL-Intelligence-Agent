Atlas-Enterprise-SQL-Intelligence-Agent/
│
├── app/
│   │
│   ├── __init__.py
│   │
│   ├── agents/
│   │   ├── __init__.py
│   │   ├── planner_agent.py
│   │   ├── schema_agent.py
│   │   ├── sql_generator_agent.py
│   │   ├── validator_agent.py
│   │   ├── execution_agent.py
│   │   └── insight_agent.py
│   │
│   ├── analytics/
│   │   ├── __init__.py
│   │   ├── customer_analytics.py
│   │   ├── sales_analytics.py
│   │   ├── inventory_analytics.py
│   │   ├── supplier_analytics.py
│   │   ├── employee_analytics.py
│   │   └── dashboard_metrics.py
│   │
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py
│   │   ├── sql_api.py
│   │   ├── analytics_api.py
│   │   └── health.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   └── settings.py
│   │
│   ├── database/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── connection.py
│   │   ├── session.py
│   │   ├── create_database.py
│   │   ├── seed_data.py
│   │   └── database_utils.py
│   │
│   ├── llm/
│   │   ├── __init__.py
│   │   ├── llm_factory.py
│   │   ├── azure_openai.py
│   │   ├── openai_client.py
│   │   ├── prompt_manager.py
│   │   └── response_parser.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── base_model.py
│   │   ├── region.py
│   │   ├── employee.py
│   │   ├── customer.py
│   │   ├── category.py
│   │   ├── supplier.py
│   │   ├── product.py
│   │   ├── inventory.py
│   │   ├── order.py
│   │   ├── order_item.py
│   │   └── payment.py
│   │
│   ├── prompts/
│   │   ├── __init__.py
│   │   ├── system_prompt.txt
│   │   ├── sql_generation_prompt.txt
│   │   ├── sql_validation_prompt.txt
│   │   ├── sql_explanation_prompt.txt
│   │   └── insight_prompt.txt
│   │
│   ├── rag/
│   │   ├── __init__.py
│   │   ├── document_loader.py
│   │   ├── schema_loader.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   └── rag_pipeline.py
│   │
│   ├── repositories/
│   │   ├── __init__.py
│   │   ├── customer_repository.py
│   │   ├── order_repository.py
│   │   ├── product_repository.py
│   │   ├── supplier_repository.py
│   │   └── analytics_repository.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   ├── customer_service.py
│   │   ├── product_service.py
│   │   ├── order_service.py
│   │   ├── inventory_service.py
│   │   ├── analytics_service.py
│   │   └── sql_service.py
│   │
│   ├── sql/
│   │   ├── __init__.py
│   │   ├── schema_introspection.py
│   │   ├── sql_generator.py
│   │   ├── sql_validator.py
│   │   ├── sql_executor.py
│   │   ├── query_optimizer.py
│   │   └── business_glossary.py
│   │
│   ├── ui/
│   │   ├── __init__.py
│   │   ├── app.py
│   │   ├── pages.py
│   │   ├── charts.py
│   │   └── components.py
│   │
│   └── utils/
│       ├── __init__.py
│       ├── constants.py
│       ├── helpers.py
│       ├── logger.py
│       ├── exceptions.py
│       └── validators.py
│
├── data/
│   ├── atlas.db
│   ├── business_glossary.json
│   ├── schema_metadata.json
│   ├── sample_queries.json
│   └── vector_store/
│
├── docs/
│   ├── architecture/
│   │   ├── architecture.md
│   │   ├── sequence_diagram.md
│   │   └── component_diagram.md
│   │
│   ├── diagrams/
│   │   ├── er_diagram.png
│   │   ├── solution_architecture.png
│   │   └── langgraph_flow.png
│   │
│   ├── adr/
│   │   ├── ADR-001-Technology-Stack.md
│   │   ├── ADR-002-Database-Design.md
│   │   ├── ADR-003-RAG-Architecture.md
│   │   └── ADR-004-Agent-Architecture.md
│   │
│   ├── api_reference.md
│   ├── database_dictionary.md
│   └── user_guide.md
│
├── logs/
│   ├── application.log
│   └── sql_execution.log
│
├── scripts/
│   ├── initialize_project.py
│   ├── reset_database.py
│   ├── generate_sample_data.py
│   └── backup_database.py
│
├── tests/
│   ├── __init__.py
│   ├── test_settings.py
│   ├── test_database.py
│   ├── test_models.py
│   ├── test_services.py
│   ├── test_sql_generator.py
│   ├── test_rag_pipeline.py
│   └── test_agents.py
│
├── .env
├── .gitignore
├── CHANGELOG.md
├── DEVELOPMENT_LOG.md
├── README.md
├── requirements.txt
├── main.py
└── LICENSE