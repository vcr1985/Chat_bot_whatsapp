# Chatbot de WhatsApp com Respostas Automáticas

Este projeto contém um chatbot simples em Python que pode ser integrado ao WhatsApp para responder a mensagens com base em palavras-chave.

## Arquivos

*   `chatbot.py`: Contém a lógica principal do chatbot. Aqui você pode adicionar, remover ou modificar as palavras-chave e as respostas.
*   `app.py`: Um exemplo de como expor o chatbot na internet usando o framework Flask. Este arquivo cria um *webhook* que o WhatsApp pode usar para enviar mensagens para o seu chatbot.

## Próximos Passos

Para que este chatbot funcione com o seu WhatsApp, você precisará seguir estes passos gerais:

### 1. Hospedagem

Você precisará hospedar o código (os arquivos `chatbot.py` e `app.py`) em um servidor para que ele possa ser acessado pela internet. Algumas opções populares são:

*   **Heroku:** Uma plataforma de nuvem que oferece um plano gratuito e é relativamente simples de usar.
*   **PythonAnywhere:** Outra opção focada em Python com um plano gratuito.
*   **Servidores VPS (DigitalOcean, AWS, Google Cloud):** Para usuários mais avançados, um servidor privado virtual oferece mais controle, mas também exige mais configuração.

### 2. Configuração do WhatsApp Business API

Para conectar seu chatbot ao WhatsApp, você precisará de acesso à **API do WhatsApp Business**. Você pode obter isso através de:

*   **Provedores de Soluções para Negócios (BSPs):** Empresas como Twilio, MessageBird e Zendesk oferecem acesso à API e facilitam a integração.
*   **API do WhatsApp Business via Meta for Developers:** Você pode se inscrever diretamente com a Meta, mas o processo pode ser mais complexo.

### 3. Conectando o Webhook

Depois de ter acesso à API e hospedar seu código, você precisará configurar um *webhook*. O webhook é o que permite que o WhatsApp envie as mensagens do usuário para o seu chatbot.

1.  **Encontre a URL do seu servidor:** Quando você hospedar o `app.py`, ele terá um endereço público (por exemplo, `https://seu-chatbot.herokuapp.com/webhook`).
2.  **Configure o webhook no painel do seu provedor da API:** No painel do seu BSP (como a Twilio) ou no painel da Meta for Developers, você encontrará uma seção para configurar o "Webhook URL". Cole a URL do seu servidor lá.

### Resumo do Fluxo

1.  O usuário envia uma mensagem para o seu número do WhatsApp.
2.  O WhatsApp encaminha essa mensagem para a URL do seu webhook.
3.  Seu servidor (executando `app.py`) recebe a mensagem.
4.  O `app.py` usa a função `chatbot_response` do `chatbot.py` para encontrar uma resposta.
5.  A resposta é enviada de volta para o WhatsApp, que a entrega ao usuário.

Este é um resumo geral do processo. Cada provedor de API e plataforma de hospedagem terá sua própria documentação detalhada para guiá-lo em cada etapa.
