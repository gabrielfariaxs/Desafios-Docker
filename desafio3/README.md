# Desafio 3 — Docker Compose Orquestrando Serviços

## Descrição
Este projeto demonstra a orquestração de 3 serviços dependentes usando Docker Compose.
- **Web**: Aplicação Python (Flask) que conecta no Redis e no PostgreSQL.
- **DB**: Banco de dados PostgreSQL.
- **Cache**: Banco de dados Redis.

## Arquitetura
- **Rede**: `app-network` (Bridge)
- **Dependências**: O serviço `web` aguarda `db` e `redis` iniciarem (via `depends_on`).
- **Comunicação**:
  - `web` -> `redis`: Contabiliza acessos (hits).
  - `web` -> `db`: Consulta a versão do banco.

## Instruções de Execução

1. **Subir os serviços**:
   ```bash
   docker-compose up -d --build
   ```

2. **Testar a aplicação**:
   Acesse [http://localhost:5000](http://localhost:5000) no navegador ou via curl:
   ```bash
   curl http://localhost:5000
   ```
   Você verá a contagem de acessos aumentando e a versão do PostgreSQL.

3. **Parar e remover**:
   ```bash
   docker-compose down
   ```
