# Como foi meu processo — Projeto Meteora (Django Rest Framework)

Este documento descreve **o raciocínio e as decisões tomadas ao longo do desafio**, seguindo a **orientação proposta na atividade**, explicando **o que foi feito e por quê**, incluindo **dúvidas e erros que surgiram durante o caminho**.

---

## Entendimento inicial do desafio

O desafio propunha a criação de uma API para um e-commerce simples, com foco em:
- organização dos recursos (produtos e categorias),
- segurança de acesso,
- boa experiência de navegação (filtros, busca e paginação),
- proteção contra abusos (throttling),
- e documentação clara da API.

Desde o início, ficou claro que o objetivo **não era complexidade**, mas sim aplicar corretamente os conceitos básicos do Django Rest Framework vistos até aqui.

---

## Models: estrutura e regras de negócio básicas

A criação dos models foi guiada diretamente pela descrição do desafio.

### Por que separar Categoria e Produto
O desafio exigia que produtos fossem organizados por categorias, então foi necessário:
- criar um model específico para `Categoria`,
- relacionar `Produto` a `Categoria` usando `ForeignKey`.

Isso refletiu uma regra básica de negócio:  
> um produto **sempre** pertence a uma categoria existente.

### Dúvida e correção: preço positivo
Inicialmente, o campo `preco` aceitava qualquer valor decimal.  
Ao revisar o enunciado (“número decimal positivo”), surgiu a dúvida:

- **Zero é positivo ou não?**

Para evitar ambiguidades e garantir aderência ao requisito, foi aplicada uma validação mínima de `0.01`, garantindo que:
- preços negativos não sejam aceitos,
- preço zero também não seja permitido.

Essa correção ajudou a alinhar o model com a regra do domínio.

---

## Serializers: expor os dados corretamente

O desafio pedia explicitamente que **todos os campos** fossem incluídos nas respostas da API.

Por isso, a escolha por `ModelSerializer` com `fields = '__all__'` foi natural:
- reduz código repetitivo,
- mantém a serialização alinhada com os models,
- atende exatamente ao que o enunciado solicitava.

Não houve necessidade de validações adicionais neste ponto, pois a lógica principal já estava no model.

---

## ViewSets: centralizar o comportamento da API

O uso de `ModelViewSet` foi orientado pelo próprio desafio, que pedia:
- listagem,
- criação,
- recuperação,
- atualização,
- exclusão.

Com isso, foi possível:
- expor todos os métodos HTTP necessários,
- manter o código simples e consistente.

### Dúvida comum: erro ao criar Produto
Durante os testes, surgiu o erro:

> `Invalid pk "0" - object does not exist`

Isso aconteceu ao tentar criar um produto usando `"categoria": 0`.

Esse erro deixou claro um ponto importante do processo:
- **não é possível criar um produto sem antes criar uma categoria válida**.

A partir disso, o fluxo ficou bem definido:
1. criar categorias,
2. usar o `id` real da categoria ao criar produtos.

Esse foi um aprendizado importante sobre relacionamento entre models e integridade de dados.

---

## Rotas e API Root

O uso do `DefaultRouter` foi escolhido para:
- gerar automaticamente as rotas dos ViewSets,
- fornecer um **API Root**, facilitando a navegação e testes.

Houve um momento de confusão ao acessar `/` e receber erro 404.  
Isso ajudou a entender que:
- o Django **não cria rotas automaticamente**,
- o API Root só existe quando o router está incluído corretamente nas URLs.

Após incluir o router na raiz, o problema foi resolvido.

---

## Autenticação e permissões: segurança básica

O desafio exigia que:
- qualquer pessoa pudesse **visualizar** produtos,
- apenas usuários autenticados pudessem **criar, atualizar ou deletar**.

Para isso, a configuração global foi feita com:
- `BasicAuthentication`
- `IsAuthenticatedOrReadOnly`

Essa decisão evitou complexidade desnecessária e atendeu exatamente ao requisito de segurança pedido.

---

## Filtros, busca e paginação: experiência de navegação

### Paginação
A paginação com 20 itens por página foi configurada globalmente para:
- evitar respostas muito grandes,
- melhorar a experiência de navegação.

### Busca e filtros — dúvida importante
Ao configurar:
- `search_fields = ["nome"]`
- `filterset_fields = ["categoria", "preco"]`

surgiu uma dúvida ao testar:
- **por que o campo “Search” não mostrava explicitamente que buscava por `nome`?**

Isso levou ao entendimento de que:
- o parâmetro `search` é genérico,
- `search_fields` define internamente **em quais campos** a busca será aplicada,
- a interface (Browsable API e Swagger) não detalha isso automaticamente.

Essa dúvida reforçou a importância da **documentação textual**, não apenas da configuração técnica.

---

## Throttling: proteção da API

Para evitar sobrecarga, o desafio pediu limitação de requisições.

A escolha por:
- `AnonRateThrottle`
- `UserRateThrottle`

permitiu aplicar regras claras:
- usuários anônimos: 20 requisições/dia,
- usuários autenticados: 50 requisições/dia.

Essa configuração foi feita globalmente, garantindo consistência em toda a API.

---

## Documentação: docstrings + Swagger

Inicialmente, a documentação estava técnica demais e pouco explicativa.

Ao revisar o requisito, ficou claro que não bastava:
- “ter Swagger funcionando”.

Era necessário:
- **explicar como usar a API**.

Por isso, os docstrings dos ViewSets foram aprimorados para incluir:
- quais filtros existem,
- como funciona a busca,
- como usar paginação,
- exemplos de parâmetros de query.

O Swagger passou a cumprir seu papel real:
- mostrar os endpoints,
- enquanto os docstrings explicam o comportamento.

---

## Conclusão do processo

Ao longo do desafio, o foco foi:
- seguir fielmente o que o enunciado pedia,
- evitar soluções avançadas que ainda não foram estudadas,
- entender os erros e dúvidas como parte natural do aprendizado.

O resultado final foi uma API:
- funcional,
- segura,
- documentada,
- e alinhada com os conceitos básicos do Django Rest Framework.

Mais importante do que “terminar” o desafio foi entender **por que cada parte existe** e **como elas se conectam**.
