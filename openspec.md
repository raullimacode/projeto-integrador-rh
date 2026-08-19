# Especificação do MVP - Sistema Web de Gestão de RH

## 1. Módulos do Sistema
- **Autenticação:** Tela de Login com email/senha integrando com JWT do Xano.
- **Prontuário Digital (`/employees`):** Listagem e cadastro de colaboradores vinculados a departamentos.
- **Gestão de Férias (`/vacations`):** Formulário de solicitação e painel de aprovação de férias.
- **Dashboard (`/dashboard`):** Métricas gerais (total de funcionários, orçamento de departamentos e férias pendentes).

## 2. Contratos de API (Xano Integration)
- `POST /auth/login` -> Recebe email/senha, retorna JWT token.
- `GET /employees` -> Lista colaboradores com detalhes do departamento.
- `POST /employees` -> Cadastra novo colaborador.
- `GET /vacation_requests` -> Lista solicitações de férias.
- `POST /vacation_requests` -> Cria novo pedido de férias.