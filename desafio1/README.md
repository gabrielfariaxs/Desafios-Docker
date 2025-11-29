# Desafio 1 — Containers em Rede

## Descrição
Este projeto demonstra a comunicação entre dois containers Docker utilizando uma rede customizada (bridge).
- **Server**: Um servidor HTTP simples (Python) rodando na porta 8080.
- **Client**: Um container que executa requisições `curl` periódicas para o servidor.

## Arquitetura
- **Rede**: `custom-network` (Driver: Bridge)
- **Serviços**:
  - `server`: Python 3.9 Alpine, expõe porta 8080.
  - `client`: Curl image, depende do `server`.

## Instruções de Execução

1. **Subir os containers**:
   ```bash
   docker-compose up -d
   ```

2. **Verificar logs (Comunicação)**:
   ```bash
   docker-compose logs -f
   ```
   Você verá o `client` fazendo requisições e o `server` respondendo com código 200.

3. **Parar e remover**:
   ```bash
   docker-compose down
   ```
