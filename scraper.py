name: Atualizar estoque

on:
  schedule:
    - cron: "*/5 * * * *"  # roda a cada 5 minutos
  workflow_dispatch: {}     # permite rodar manualmente

jobs:
  scrape:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout do repositório
        uses: actions/checkout@v4

      - name: Configurar Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"

      - name: Instalar dependências
        run: |
          pip install requests beautifulsoup4

      - name: Executar o scraper
        run: |
          python scraper.py

      - name: Commit e push do estoque.json
        env:
          GH_TOKEN: ${{ secrets.GH_TOKEN }}
        run: |
          git config --global user.name "github-actions[bot]"
          git config --global user.email "github-actions[bot]@users.noreply.github.com"
          git add estoque.json
          git commit -m "Atualiza estoque automático" || echo "Sem mudanças para commitar"
          git push https://x-access-token:${GH_TOKEN}@github.com/gabrielricomatos/eurocar-estoque.git HEAD:main
