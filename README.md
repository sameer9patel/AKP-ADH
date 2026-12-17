# AKP-ADH

AKP-ADH is an isolated application platform.

## Services
- Backend API: FastAPI
- Frontend: React
- Database: PostgreSQL
- Cache and Queue: Redis
- Workers: Dedicated background execution
- Orchestrator: Workflow orchestration
- Execution: Isolated task execution

## Security
- Never commit .env files or credentials.
- Keep production secrets outside Git.
- Run application services in isolated Docker networks.
