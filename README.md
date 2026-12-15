\# ⚡ SSD Optimizer Pro + Agente IA



Ferramenta desktop para Windows 11 desenvolvida em Python para mapear uso físico em SSDs (com suporte nativo a arquivos sob demanda do OneDrive), detectar duplicatas por hash SHA-256, aplicar otimizações do sistema e diagnosticar armazenamento com IA (Google Gemini).



\## Funcionalidades



\- \*\*Explorador por Matrizes:\*\* Agrupa pastas e arquivos em 5 categorias principais sem duplicidade de contagem, exibindo data de criação, último uso e tamanho real ocupado no SSD.

\- \*\*Integração OneDrive:\*\* Identifica arquivos locais vs. somente nuvem e libera espaço físico com 1 clique (`attrib +U -P`).

\- \*\*Caçador de Duplicatas:\*\* Compara tamanho e hash SHA-256 para encontrar cópias idênticas.

\- \*\*Agente IA Híbrido (Gemini):\*\* Executa comandos locais instantâneos sem gastar cota da API e gera botões de ação direta no chat para diagnósticos personalizados.

\- \*\*Otimização Windows (1-Clique):\*\* Limpeza permanente de `%TEMP%`, `Windows\\Temp` e `Prefetch`, cache do Windows Update, ajustes visuais, Modo de Jogo/HAGS e plano de energia Desempenho Máximo.



\## Como Executar



1\. Instale as dependências:

&#x20;  ```bash

&#x20;  pip install -r requirements.txt



2\. Execute o aplicativo:

&#x20;  Bash



&#x20;  python ssd\_optimizer\_pro.py



(Opcional) Para gerar o executável .exe standalone, rode python instalar.py





