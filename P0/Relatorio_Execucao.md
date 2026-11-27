# Relatório de Execução - P0

## Projeto 
Classificador de mensagens com Python e LLM.

## Evolução por nível

 ### Nível Básico 
  Em desenvolvimento.

## Decisões principais

  ### Decisão 1 - Problema  escolhido
Desenvolver um classificador de mensagens utilizando Python e um modelo de linguagem (LLM).

  ### Público-alvo 
 Pessoas que recebem mensagens de diferentes assuntos e precisam organizá-las.

  ### Entrada 
 Uma mensagem de texto digitada pelo usuário no terminal.

  ### Saída
 Uma categoria que identifica o assunto da mensagem.

  ### Justificativa
 O uso de um LLM permite interpretar o significado das mensagens, mesmo quando são escritas de maneiras diferentes.

  ### Alternativa considerada
 Utilizar palavras-chaves para identificar as categorias.

  ### Motivo da escolha 
 O LLM pode interpretar o contexto das mensagens, enquanto uma classificação baseada apenas em palavras-chaves é mais limitada. 

## Registro de implementação - Etapa preparatória 

  ### Classificador inicial
  Foi desenvolvido um classificador de mensagens em Python, utilizando regras baseadas em palavras-chave.

  O programa recebe mensagens pelo terminal e retorna uma das seguintes classificações:
- Elogio
- Reclamação
- Dúvida 
- Solicitação 
- Ainda não identificada

### Testes automatizados 
Foram implementados 7 testes automatizados com pytest.
Resultado da execução: 7 testes aprovados.
Os testes verificam as categorias de mensagens, além de:
mensagens vazias, mensagens não identificadas e o tratamento de letras maiúsculas.

### Situação atual
O classificador baseado em palavras-chave está funcional.

A integração com uma API de modelo de linguagem (LLM) ainda não foi implementada.

O Nível Básico do P0 permanece em desenvolvimento.

#_______________________________________________________

## Integração com LLM — Teste de tratamento de exceção

**Data:** 26/11/2026

### Objetivo do teste

Verificar o comportamento da aplicação quando a variável de ambiente `OLLAMA_HOST` não estiver configurada.

### Procedimento

- Execução da aplicação pelo terminal.
- Envio da mensagem: "gostei do atendimento!".
- Verificação do tratamento da exceção.
- Encerramento da aplicação por meio do comando `sair`.

### Resultado obtido

A aplicação identificou a ausência da variável de ambiente e apresentou a seguinte mensagem:

`Erro: A variável OLLAMA_HOST não foi configurada.`

Após apresentar o erro, o programa permaneceu em execução, permitindo uma nova entrada do usuário.

**Status do teste:** Aprovado.

### Observação

Este teste valida o tratamento da ausência de configuração do servidor. A comunicação real com a LLM institucional e o tratamento de falhas HTTP ainda precisam ser validados.

#___________________________________________________________

## Containerização da aplicação com Docker

**Data:** 27/11/26

### Objetivo

Validar a execução da aplicação Python em um ambiente isolado utilizando Docker.

### Procedimento

- Criação do Dockerfile.
- Definição da imagem base Python 3.14-slim.
- Instalação das dependências do projeto.
- Construção da imagem `p0-classificador:latest`.
- Verificação da imagem criada.
- Execução do container em modo interativo.
- Teste de tratamento de exceção na ausência da variável `OLLAMA_HOST`.

### Resultado obtido

A aplicação foi executada corretamente dentro do container Docker.

Ao receber a mensagem "gostei muito do atendimento", a aplicação apresentou o seguinte retorno:

`Erro: A variável OLLAMA_HOST não foi configurada.`

Após apresentar o erro, o programa permaneceu em execução, permitindo uma nova entrada do usuário.

**Status do teste:** Aprovado.

### Observação

A execução da aplicação e o tratamento da ausência de configuração foram validados no ambiente Docker. A comunicação real com a LLM institucional ainda precisa ser testada.