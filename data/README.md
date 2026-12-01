# Dados do Projeto (`data/`)

Arquivos em `data/raw/` são ignorados pelo Git para proteger dados pesados ou restritos. Nunca versione microdados identificados ou credenciais.

## Instruções de Reprodução de Dados Brutos
1. Documente aqui os links públicos, APIs oficiais (IBGE, BCB, Ipeadata, RAIS/CAGED públicos, World Bank, FRED, etc.), versão/data de extração e hashes SHA-256 dos arquivos colocados em `data/raw/`.
2. Toda transformação entre `data/raw/` e as tabelas/modelos finais deve ser integralmente executada via scripts versionados em `code/scripts/` e registrada em `artifacts/04_data_lineage.md`.
