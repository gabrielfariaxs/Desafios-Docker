# Desafio 2 — Volumes e Persistência

## Descrição
Este projeto demonstra a persistência de dados utilizando Volumes Docker.
Utilizamos um banco de dados PostgreSQL onde os dados são salvos em um volume gerenciado pelo Docker (`pgdata`), garantindo que as informações não sejam perdidas mesmo se o container for removido.

## Arquitetura
- **Serviço**: `db` (PostgreSQL Alpine)
- **Volume**: `pgdata` montado em `/var/lib/postgresql/data`
- **Porta**: 5432 exposta para o host.

## Instruções de Execução

1. **Subir o container**:
   ```bash
   docker-compose up -d
   ```

2. **Criar dados (Exemplo)**:
   Você pode conectar no banco e criar uma tabela.
   ```bash
   docker-compose exec db psql -U postgres -d testdb -c "CREATE TABLE users (id SERIAL PRIMARY KEY, name VARCHAR(50)); INSERT INTO users (name) VALUES ('Gabriel');"
   ```

3. **Verificar dados**:
   ```bash
   docker-compose exec db psql -U postgres -d testdb -c "SELECT * FROM users;"
   ```

4. **Testar Persistência**:
   - Remova o container:
     ```bash
     docker-compose down
     ```
   - Suba novamente:
     ```bash
     docker-compose up -d
     ```
   - Verifique se os dados ainda existem:
     ```bash
     docker-compose exec db psql -U postgres -d testdb -c "SELECT * FROM users;"
     ```
