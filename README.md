# Projeto de Teste de Automação de Formulário

## Ideia Central do Projeto

Este projeto tem como objetivo principal automatizar o processo de interação com formulários web para validar as mensagens de erro retornadas pelo servidor (backend) e garantir que a aplicação se comporta corretamente em cenários de falha de autenticação.

### O que o Projeto Faz

O script simula o preenchimento de campos de login e senha com credenciais incorretas, utilizando técnicas para desabilitar a validação nativa do navegador (HTML5) e forçar a requisição a chegar ao servidor (backend). Em seguida, ele verifica a presença e o conteúdo da mensagem de erro retornada pela aplicação, documentando a falha com um screenshot completo da tela, que é salvo em uma pasta local (screenshots_erros).

### Instalação e Dependências

Para executar este projeto, você precisa ter o Python instalado e as seguintes bibliotecas Python no seu ambiente.

Você pode instalar todas as dependências necessárias usando o pip:

```pip install selenium webdriver-manager```


### Bibliotecas Utilizadas:

selenium: A biblioteca principal para controle do navegador (Chrome neste caso) e interação com elementos da página (cliques, preenchimento de campos, captura de texto).

webdriver-manager: Essencial para gerenciar o ChromeDriver, instalando e configurando-o automaticamente. Isso elimina a necessidade de baixar o executável do driver manualmente.

os: (Módulo padrão do Python) Usado para manipulação de caminhos de arquivos e criação da pasta de screenshots.

time: (Módulo padrão do Python) Usado para gerar timestamps únicos nos nomes dos arquivos de screenshot e para pausas no script.

---
### Como Executar o Script

- Configuração Inicial: Certifique-se de que o seu navegador Chrome está instalado e atualizado.

- Ajuste o Seletor de Erro: Antes de executar, você DEVE inspecionar a página da web real após uma tentativa de login falha e substituir o seletor fictício mensagem-de-erro-do-sistema pelo seletor (ID, Classe, ou XPath) do elemento onde a mensagem de erro da aplicação aparece.

- Execute o Arquivo:

``python selenium_exemplo.py``


### Resultados Esperados

Ao final da execução, se o seletor de erro estiver correto, você encontrará uma pasta chamada screenshots_erros criada no diretório do projeto, contendo uma imagem PNG da tela no momento exato em que a mensagem de erro do backend foi capturada.
