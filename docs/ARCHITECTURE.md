# Arquitetura Técnica — hortus_innocentiae

> **Versão:** `1.0.0` | **Stack Principal:** `Python`

## 1. Visão Topológica

```mermaid
flowchart TB
    USER["Usuário / Cliente / API"]
    subgraph CORE["hortus_innocentiae (Python)"]
        design["design (1 arq.)"]
        src["src (12 arq.)"]
    end
    USER --> design
    design --> src
```

## 2. Responsabilidade dos Módulos

### `design/`
- **Arquivos mapeados:** 1
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `design`

### `src/`
- **Arquivos mapeados:** 12
- **Container próprio (Dockerfile):** Não
- **Propósito identificado:** Módulo `src`

## 3. Superfícies de Integração

- **Rotas HTTP mapeadas:** 0
- **Subcomandos CLI mapeados:** 0
- **Variáveis de ambiente detectadas:** 0

*Mantido pelo Agente CLIO (`Pantheon IO · penta-spec-cli`).*
