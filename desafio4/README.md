# Desafio 4 — Microsserviços Independentes

## Descrição
Este projeto demonstra dois microsserviços independentes que se comunicam via HTTP.
- **Service A**: Retorna uma lista de usuários em formato JSON.
- **Service B**: Consome o Service A e exibe as informações em uma página HTML simples.

## Arquitetura
- **Service A**: Python/Flask rodando na porta 5000 (exposta como 5001).
- **Service B**: Python/Flask rodando na porta 5000 (exposta como 5002).
- **Comunicação**: Service B faz uma requisição HTTP GET para `http://service_a:5000/users`.

## Instruções de Execução

1. **Subir os serviços**:
   ```bash
   docker-compose up -d --build
   ```

2. **Testar**:
   - Acesse [http://localhost:5002](http://localhost:5002) para ver a lista de usuários formatada (Service B).
   - Acesse [http://localhost:5001/users](http://localhost:5001/users) para ver o JSON cru (Service A).

3. **Parar**:
   ```bash
   docker-compose down
   ```
