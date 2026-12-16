# BentoPDF · Zentra Projects

[![BentoPDF](https://img.shields.io/badge/BentoPDF-2.8.12-7569DF?style=for-the-badge)](https://github.com/alam00000/bentopdf/releases/tag/v2.8.12)
[![Vercel](https://img.shields.io/badge/Vercel-Produção-171717?style=for-the-badge&logo=vercel)](https://bentopdf-simple.vercel.app/pt)
[![AGPL-3.0](https://img.shields.io/badge/Licença-AGPL--3.0-6366F1?style=for-the-badge)](LICENSE)

Instância auto-hospedada de BentoPDF Simple, com a camada visual Zentra e a distribuição oficial preservada.

**[Abrir ferramentas em português](https://bentopdf-simple.vercel.app/pt)** · [Changelog](CHANGELOG.md) · [Segurança](SECURITY.md)

## Plataforma

- Interface Material 3 inspirada no padrão Zentra, com cantos arredondados, foco acessível, navegação discreta e responsividade.
- Ferramentas originais do BentoPDF, executadas no navegador.
- Versão oficial 2.8.12 Simple fixada por tamanho e SHA-256.
- Extração em staging com validação de caminhos, tipos de arquivo, duplicatas e tamanho de expansão.
- Cabeçalhos de segurança, isolamento entre origens e cache revalidável.
- Páginas de transparência e condições de uso; licença e referência à fonte original.
- Testes automatizados sem dependências Python externas.

## Build e implantação

Requisitos: Bash, Python 3.9+, curl, sha256sum (GNU).

```bash
python3 -m unittest discover -s tests -p 'test_*.py'
bash build.sh
```

O build verifica a exata distribuição oficial, executa os testes, extrai em staging, adiciona a camada local e entrega `dist/` somente após a validação.

| Vercel | Configuração |
|---|---|
| Framework | Other |
| Install Command | Vazio |
| Build Command | `bash build.sh` |
| Output Directory | `dist` |

Os cabeçalhos de `vercel.json` preservam a compatibilidade WebAssembly, incluindo COOP/COEP. A política CSP do upstream é mantida; endurecimento adicional requer ensaios específicos. A instância Simple usa noindex para evitar duplicação do site de origem.

## Privacidade e segurança

[Transparência](https://bentopdf-simple.vercel.app/zentra/privacy.html) · [Condições de uso](https://bentopdf-simple.vercel.app/zentra/terms.html)

A hospedagem não introduz um backend próprio de upload, cadastro ou cobrança. Alguns mecanismos podem buscar recursos externos. Não há promessa de anonimato absoluto. Para reportar falhas, consulte [SECURITY.md](SECURITY.md), evitando dados privados em issues.

## Autoria e licença

O [BentoPDF original](https://github.com/alam00000/bentopdf) é um projeto de terceiros. Este repositório contém a configuração de implantação, a camada visual e os testes correspondentes. A distribuição original é obtida da release oficial; o [código-fonte correspondente](https://github.com/alam00000/bentopdf/tree/v2.8.12) permanece disponível sob [AGPL-3.0](LICENSE). Consulte também [SOURCE.txt](SOURCE.txt).
