# API da Padaria (treino, local)

Uma API pequena que roda só no seu computador. Serve para treinar o caminho "documentação → CLI"
sem conta, sem internet e sem gastar nada. Com uma API de verdade o caminho é o mesmo: você aponta
a documentação dela, diz que comandos quer e onde está a chave.

## Subir

    python3 api-local/servidor.py

O endereço (porta livre, muda a cada vez) fica em `api-local/url.txt`. O arquivo é apagado ao subir
e ao parar, então nunca sobra um endereço velho.

## Parar

No terminal onde ela roda: Ctrl+C. Se subiu em segundo plano (com `&` no fim), use `kill %1`
no mesmo terminal, ou feche o terminal.

## Autenticação

Toda chamada leva o cabeçalho:

    Authorization: Bearer <PADARIA_TOKEN>

A chave de treino é `treino-123`. Sem ela, ou com outra, a resposta é `401 {"erro": "chave ausente ou errada"}`.

## Endpoints (só leitura)

| Método | Caminho | Devolve |
|---|---|---|
| GET | `/produtos` | lista de produtos: `id`, `nome`, `preco`, `estoque`, `validade` (AAAA-MM-DD) |
| GET | `/produtos/<id>` | um produto; `404` se não existir |
| GET | `/pedidos` | lista de pedidos: `id`, `cliente`, `status`, `itens` (`produto`, `preco`, `qtd`) |
| GET | `/pedidos?status=aberto` | só os pedidos com aquele status (`aberto` ou `entregue`) |

Respostas em JSON (UTF-8). Não existe rota para criar, mudar ou apagar: a API não deixa, então o CLI também não pode.
