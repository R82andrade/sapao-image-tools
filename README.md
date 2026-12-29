# sapao-image-tools 🐸

Pacote Python simples e direto para **processamento de imagens**, criado por
**Rodrigo Andrade** no projeto DIO *"Descomplicando a criação de pacotes de
processamento de imagens em Python"* (trilha **Suzano Python Developer**).

A ideia: as operações mais comuns do dia a dia — redimensionar, converter
para tons de cinza, desfocar, ajustar brilho/contraste, rotacionar, recortar
e binarizar — em funções curtas, com nomes em português, usando
[Pillow](https://python-pillow.org/) e [NumPy](https://numpy.org/).

![Antes e depois das transformações](imagens/antes_depois.png)

## Instalação

Quando publicado no PyPI:

```bash
pip install sapao-image-tools
```

A partir do código-fonte (clonando este repositório):

```bash
git clone https://github.com/R82andrade/sapao-image-tools.git
cd sapao-image-tools
pip install .
```

## Uso rápido

```python
from sapao_image_tools import (
    ler_imagem,
    converter_para_cinza,
    reducao_dimensionalidade,
    salvar_imagem,
    informacoes_imagem,
)

imagem = ler_imagem("foto.png")
print(informacoes_imagem(imagem))
# {'largura': 480, 'altura': 360, 'tamanho': (480, 360), 'modo': 'RGB', 'formato': 'PNG'}

cinza = converter_para_cinza(imagem)
salvar_imagem(cinza, "foto_cinza.png")

preto_e_branco = reducao_dimensionalidade(imagem, limiar=128)
salvar_imagem(preto_e_branco, "foto_pb.png")
```

Todas as transformações aceitam um **caminho** (`str`/`Path`) ou um objeto
`PIL.Image.Image` e retornam uma **nova** imagem, sem alterar a original.

## Funções

### Transformações (`sapao_image_tools.processamento`)

| Função | O que faz |
| --- | --- |
| `redimensionar(img, largura, altura)` | Redimensiona com filtro LANCZOS |
| `converter_para_cinza(img)` | Converte para tons de cinza (modo `L`) |
| `aplicar_blur(img, raio=2.0)` | Desfoque gaussiano |
| `ajustar_brilho_contraste(img, brilho=1.0, contraste=1.0)` | Ajusta brilho e contraste |
| `rotacionar(img, angulo, expandir=True)` | Rotaciona em graus, sem cortar cantos |
| `recortar_quadrado(img)` | Recorta o maior quadrado central |
| `reducao_dimensionalidade(img, limiar=128)` | Binariza em preto e branco por limiar |

A `reducao_dimensionalidade` segue a ideia do artigo de referência da DIO:
a imagem vira tons de cinza e cada pixel é reduzido a preto (0) ou branco
(255) conforme o limiar — de 256 níveis por canal para 1 bit por pixel.

### Utilidades (`sapao_image_tools.utilidades`)

| Função | O que faz |
| --- | --- |
| `ler_imagem(caminho)` | Lê a imagem do disco já carregada em memória |
| `salvar_imagem(img, caminho)` | Salva criando as pastas se preciso |
| `informacoes_imagem(img_ou_caminho)` | Largura, altura, tamanho, modo e formato |

## Exemplo completo

O arquivo [`teste.py`](teste.py) gera uma imagem sintética por código e
aplica todas as transformações, salvando os resultados em `exemplos/` e a
montagem comparativa em `imagens/antes_depois.png`:

```bash
python teste.py
```

## Estrutura do projeto

```
sapao-image-tools/
├── pyproject.toml                  # metadados e build (setuptools)
├── setup.py                        # compatibilidade com ferramentas antigas
├── requirements.txt                # Pillow e numpy
├── README.md
├── LICENSE                         # MIT
├── teste.py                        # uso prático / gera os exemplos
├── sapao_image_tools/
│   ├── __init__.py                 # exporta as funções e __version__
│   ├── processamento/
│   │   ├── __init__.py
│   │   └── transformacoes.py       # as 7 transformações
│   └── utilidades/
│       ├── __init__.py
│       └── io_imagem.py            # ler, salvar, informações
├── tests/
│   └── test_pacote.py              # testes com pytest
├── exemplos/                       # imagens geradas pelo teste.py
└── imagens/
    └── antes_depois.png            # montagem para este README
```

## Testes

```bash
pip install pytest
pytest
```

## Como publicar no PyPI (passo a passo)

> Este pacote ainda **não** foi publicado; os passos abaixo são o roteiro
> para quando o autor decidir publicar. É preciso ter conta no
> [PyPI](https://pypi.org/) (e, para testar antes, no
> [TestPyPI](https://test.pypi.org/)).

1. Instale as ferramentas de build e publicação:

   ```bash
   pip install build twine
   ```

2. Gere as distribuições (wheel `.whl` e fonte `.tar.gz`) na pasta `dist/`:

   ```bash
   python -m build
   ```

3. Confira os metadados dos arquivos gerados:

   ```bash
   twine check dist/*
   ```

4. (Recomendado) Publique primeiro no TestPyPI e teste a instalação:

   ```bash
   twine upload --repository testpypi dist/*
   pip install --index-url https://test.pypi.org/simple/ sapao-image-tools
   ```

5. Publique no PyPI oficial:

   ```bash
   twine upload dist/*
   ```

6. A partir daí, qualquer pessoa instala com:

   ```bash
   pip install sapao-image-tools
   ```

Dica: use um *API token* do PyPI em vez da senha da conta
(`__token__` como usuário e o token como senha, ou configure o
`~/.pypirc`). Nunca versione tokens no repositório.

## Autor

**Rodrigo Andrade** — [github.com/R82andrade](https://github.com/R82andrade)

## Licença

[MIT](LICENSE)
