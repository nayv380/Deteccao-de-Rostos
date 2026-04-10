# 🎥 Real-Time Multi-Video Face Detection

## 📌 Descrição do Projeto
Este software foi desenvolvido para automatizar a detecção de faces em múltiplos fluxos de vídeo. Diferente de scripts básicos, este projeto implementa um pipeline de processamento em lote, percorrendo diretórios de mídia e aplicando visão computacional para monitoramento e análise de frames em tempo real.

O objetivo principal é fornecer uma base sólida para sistemas de monitoramento, permitindo que o desenvolvedor valide datasets de vídeo sem intervenção manual constante.

## 🧠 Desafios Técnicos e Soluções

### O Problema do Falso Positivo (Detecção de Mãos)
Durante o desenvolvimento inicial, o modelo apresentou alta sensibilidade, classificando padrões de contraste em mãos humanas como sendo rostos. Isso ocorre devido à natureza do algoritmo Haar Cascade, que busca por proporções de luz e sombra (Haar Features).

### Solução Aplicada:
Para mitigar esse comportamento, foi realizado um refinamento nos hiperparâmetros da função detectMultiScale:

- Ajuste de minNeighbors: Elevado para 10, exigindo que o algoritmo valide a mesma região múltiplas vezes antes de confirmar a detecção.
- Refinamento de scaleFactor: Ajustado para 1.2, permitindo uma análise mais granular da imagem.
- Filtro de minSize: Implementado para descartar objetos menores que a proporção média de um rosto no plano de captura.

## 🛠️ Guia de Instalação e Execução

### 1. Clonagem do Repositório
Para obter uma cópia local do projeto, utilize o terminal para clonar o repositório oficial:

```bash
git clone https://github.com/seu-usuario/face-detection-opencv.git
cd face-detection-opencv
```

### 2. Configuração do Ambiente (Ambiente Isolado)
É uma boa prática de engenharia isolar as dependências para evitar conflitos globais no sistema:

```bash
# Criar o ambiente virtual
python -m venv venv

# Ativar o ambiente (Windows)
.\venv\Scripts\activate

# Ativar o ambiente (Linux/Mac)
source venv/bin/activate
```

### 3. Instalação de Dependências
Com o ambiente ativo, instale os pacotes necessários listados no arquivo de requisitos:

```bash
pip install -r requirements.txt
```

### 4. Preparação dos Arquivos
Certifique-se de que seus vídeos estão no formato .mp4 e dentro da pasta /videos na raiz do projeto.

### 5. Execução do Sistema
Inicie o pipeline de processamento:

```bash
python main.py
```

## ⌨️ Comandos de Operação
Durante a execução, você pode interagir com o sistema através do teclado:

- N: Pula para o próximo vídeo da fila de processamento.
- Q: Interrompe a execução e encerra todos os processos de vídeo.

## 📂 Arquitetura do Sistema

```plaintext
├── videos/             # Dataset de entrada para processamento
├── venv/               # Dependências isoladas (ignorar no commit)
├── .gitignore          # Regras de exclusão para o controle de versão
├── main.py             # Lógica central e pipeline de detecção
├── requirements.txt    # Lista de bibliotecas (OpenCV-python)
└── README.md           # Documentação técnica
```

## 🚀 Roadmap de Melhorias
Como parte do ciclo de vida do software (SDLC), as seguintes evoluções são planejadas:

- [ ] Migração para POO: Encapsulamento da lógica em classes reutilizáveis.
- [ ] Integração com Deep Learning: Implementação de modelos SSD ou Mediapipe para eliminar 100% dos falsos positivos.
- [ ] Logging de Telemetria: Exportação de coordenadas e timestamps em arquivos .csv.

## 👤 Autora
Nayara Ventura Candido  
Graduanda em Engenharia de Software  
Focada em construir soluções robustas, escaláveis e com código limpo.
