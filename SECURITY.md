# Segurança

## Reporte privado

Não publique documentos, chaves, dados pessoais ou detalhes exploráveis em issues públicas.

- Falhas na implantação ou na camada Zentra: https://github.com/jarodofc/BentoPDF/security/advisories/new
- Falhas no aplicativo original: https://github.com/alam00000/bentopdf/security/advisories/new

Informe a versão, a página afetada, a condição e uma reprodução segura com dados sintéticos. Testes devem ser realizados apenas em instâncias autorizadas de prévia ou ambiente isolado.

## Controles

O pacote oficial é fixado por versão, tamanho e SHA-256; o extrator valida caminhos, tipos, duplicatas e tamanho dos membros antes de escrever em staging. A configuração preserva CSP e isolamento entre origens exigidos por módulos WebAssembly. A aplicação de regras mais restritivas depende de testes de compatibilidade.

Em caso de incidente: preservar registros, retirar a implantação afetada (ou reverter para a última íntegra), analisar causa e escopo, rotacionar credenciais que tenham sido comprometidas, validar a correção em preview e registrar a decisão de comunicação/notificação. O relatório técnico detalhado permanece privado.
