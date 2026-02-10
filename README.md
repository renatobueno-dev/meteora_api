   # Meteora API

   ![Python Version](https://img.shields.io/badge/python-3.14-blue)
   ![Django Version](https://img.shields.io/badge/django-6.0.2-green)
   ![DRF Version](https://img.shields.io/badge/djangorestframework-3.16.1-red)

   Projeto de estudo em Django Rest Framework para uma API simples de catálogo de produtos.

   ## 📚 Propósito

   Este é um projeto educacional desenvolvido para consolidar conceitos fundamentais do Django REST Framework. O foco está em demonstrar:
   - Construção de APIs RESTful bem estruturadas
   - Implementação de filtros, busca e paginação
   - Aplicação de autenticação e controle de permissões
   - Documentação automática com Swagger
   - Boas práticas de organização de código

   Este projeto serve como base de aprendizado para quem está iniciando no desenvolvimento de APIs com Django.

   > 💡 **Quer entender o processo de desenvolvimento?** Consulte o arquivo [`como_foi_meu_processo.md`](como_foi_meu_processo.md) para ver o raciocínio, decisões e aprendizados durante a construção deste projeto.

   ## Tecnologias

   - Python 3.14
   - Django 6.0.2
   - Django Rest Framework 3.16.1
   - django-filter 25.2
   - drf-yasg 1.21.14 (Swagger)

   ## ⚠️ Aviso de Segurança

   **Este projeto é para fins educacionais.** A `SECRET_KEY` no arquivo `settings.py` está exposta propositalmente para facilitar o aprendizado. **Nunca faça isso em produção!**

   Para uso em produção:
   - Use variáveis de ambiente para armazenar `SECRET_KEY`
   - Configure `DEBUG = False`
   - Ajuste `ALLOWED_HOSTS` adequadamente
   - Use um banco de dados robusto (PostgreSQL, MySQL)
   - Configure HTTPS e outras medidas de segurança

   ## Como o Código Está Organizado

   ```
   meteora_api/
   ├── setup/                      # Configuração do projeto Django
   │   ├── settings.py            # Configurações gerais e do DRF
   │   ├── urls.py                # Roteamento principal (admin, API, Swagger)
   │   ├── wsgi.py / asgi.py      # Pontos de entrada do servidor
   │   └── __init__.py
   │
   ├── meteora/                    # Aplicação principal
   │   ├── models.py              # Categoria e Produto (esquema do banco)
   │   ├── serializers.py         # Conversão entre models e JSON
   │   ├── views.py               # ViewSets (lógica dos endpoints)
   │   ├── admin.py               # Configuração do admin (vazio por enquanto)
   │   ├── apps.py                # Metadados da aplicação
   │   ├── tests.py               # Testes (a serem implementados)
   │   └── migrations/            # Histórico de mudanças no banco
   │
   ├── manage.py                   # Ferramenta de linha de comando do Django
   ├── requirements.txt            # Dependências Python
   ├── db.sqlite3                  # Banco de dados (desenvolvimento)
   ├── README.md                   # Instruções básicas de uso
   └── como_foi_meu_processo.md    # Reflexão do desenvolvimento
   ```

   ## Como rodar localmente

   1. Crie e ative um ambiente virtual na pasta do projeto:
      ```bash
      python -m venv .venv
      source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
      ```
   2. Instale as dependências:
      ```bash
      pip install -r requirements.txt
      ```
   3. Aplique as migrações e suba o servidor:
      ```bash
      python manage.py migrate
      python manage.py runserver
      ```

   ## Endpoints principais

   - `GET /categorias/` lista categorias
   - `GET /produtos/` lista produtos
   - `GET /swagger/` documentação interativa

   ## Credenciais de admin (dev)

   Crie um superusuário para acessar `/admin/`:

   ```bash
   python manage.py createsuperuser
   ```

   ## Testes

   ```bash
   python manage.py test
   ```
