Contador de Cliques - projeto de teste com Selenium

O repositório contém uma página simples `index.html` que implementa um contador de cliques.

Como funciona a página
- Há um título "Contador de Cliques" e um link "Incrementador".
- A cada clique, um novo parágrafo é criado embaixo do link com o valor atual do contador, começando em 0.

Rodando os testes (Windows PowerShell)

1) Crie e ative um ambiente virtual (opcional mas recomendado):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2) Instale dependências:

```powershell
python -m pip install -r requirements.txt
```

3) Rode os testes com pytest:

```powershell
python -m pytest -q
```

Observações
- O teste usa `webdriver-manager` para baixar automaticamente o ChromeDriver. Certifique-se de ter o Google Chrome instalado.
- Se quiser ver o navegador, remova a flag `--headless=new` em `tests/test_click_counter.py`.
