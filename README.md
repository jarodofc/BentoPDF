# BentoPDF Simple

[![Versão](https://img.shields.io/badge/BentoPDF-2.8.12-5850ec)](https://github.com/alam00000/bentopdf/releases/tag/v2.8.12)
[![Hospedagem](https://img.shields.io/badge/Vercel-Produ%C3%A7%C3%A3o-black?logo=vercel)](https://bentopdf-simple.vercel.app/pt)
[![Licença](https://img.shields.io/badge/licen%C3%A7a-AGPL--3.0-blue)](LICENSE)

Implantação reproduzível da versão oficial **BentoPDF Simple v2.8.12**, auto-hospedada na Vercel. A distribuição mantém as ferramentas de PDF do projeto original e dispensa a página de marketing.

**[Abrir BentoPDF em português](https://bentopdf-simple.vercel.app/pt)**

## Ambiente

- HTML, CSS, JavaScript e WebAssembly, com processamento de PDFs no navegador.
- Pacote oficial da release, fixado na versão 2.8.12.
- Validação SHA-256 antes da extração.
- Cabeçalhos e redirecionamentos oficiais para Vercel (CSP, COOP, COEP, entre outros).
- Nenhuma credencial ou token necessário.

## Build local

Requisitos: Bash, curl, sha256sum e unzip (Linux, macOS com ferramentas GNU ou WSL).

```bash
bash build.sh
```

O resultado fica em `dist/`. Sirva essa pasta usando um servidor HTTP local. Para preservar as funções que dependem de isolamento entre origens, use um servidor com os cabeçalhos de segurança definidos em `vercel.json`.

## Deploy na Vercel

- Framework: Other (nenhum).
- Install Command: vazio.
- Build Command: `bash build.sh`.
- Output Directory: `dist`.

O script baixa exclusivamente a distribuição Simple oficial e confere seu SHA-256. O arquivo ZIP e os arquivos gerados em `dist/` não são versionados neste repositório.

## Origem e licença

BentoPDF é um projeto de terceiros, mantido em [alam00000/bentopdf](https://github.com/alam00000/bentopdf).
Este repositório contém os arquivos de implantação, não um fork integral do código-fonte do aplicativo. O código-fonte correspondente ao pacote publicado está na [tag oficial v2.8.12](https://github.com/alam00000/bentopdf/tree/v2.8.12).

A licença original AGPL-3.0 é preservada em [LICENSE](LICENSE); consulte [SOURCE.txt](SOURCE.txt).

## Changelog

### 2026-12-16 — implantação v2.8.12 Simple

- Distribuição oficial fixada com checksum SHA-256.
- Deploy de produção concluído; páginas inicial, português, mesclagem, compressão e PDF para Word responderam HTTP 200.
- Mantidos a licença original e o link ao código-fonte.
- Testes funcionais de cada operação com documentos reais ainda não realizados.
