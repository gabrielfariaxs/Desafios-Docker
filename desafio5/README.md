# Desafio 5 — Microsserviços com API Gateway

## Descrição
Este projeto demonstra uma arquitetura de microsserviços onde o acesso é centralizado por um API Gateway (Nginx).
- **Users Service**: Retorna dados de usuários.
- **Orders Service**: Retorna dados de pedidos.
- **Gateway**: Nginx configurado como reverse proxy para rotear requisições.

## Arquitetura
- **Users Service**: Python/Flask na porta 5000 (interna).
- **Orders Service**: Python/Flask na porta 5000 (interna).
- **Gateway**: Nginx na porta 8080 (exposta).
- **Roteamento**:
  - `http://localhost:8080/users` -> `users_service:5000/users`
  - `http://localhost:8080/orders` -> `orders_service:5000/orders`

## Instruções de Execução

1. **Subir os serviços**:
   ```bash
   docker-compose up -d --build
   ```

2. **Testar**:
   - **Usuários**:
     ```bash
     curl http://localhost:8080/users
     ```
   - **Pedidos**:
     ```bash
     curl http://localhost:8080/orders
     ```

3. **Parar**:
   ```bash
   docker-compose down
   ```
