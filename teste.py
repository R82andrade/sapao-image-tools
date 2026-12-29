"""Uso prático do pacote sapao_image_tools.

Gera uma imagem sintética por código (um sapinho estilizado sobre
fundo em degradê) e aplica cada transformação do pacote, salvando
o antes/depois na pasta ``exemplos/`` e uma montagem comparativa
em ``imagens/antes_depois.png`` para o README.

Uso:
    python teste.py
"""

from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw

from sapao_image_tools import (
    ajustar_brilho_contraste,
    aplicar_blur,
    converter_para_cinza,
    informacoes_imagem,
    recortar_quadrado,
    redimensionar,
    reducao_dimensionalidade,
    rotacionar,
    salvar_imagem,
)

RAIZ = Path(__file__).parent
EXEMPLOS = RAIZ / "exemplos"
IMAGENS = RAIZ / "imagens"


def gerar_imagem_sintetica(largura: int = 480, altura: int = 360) -> Image.Image:
    """Desenha uma cena simples: céu em degradê, lago e um sapinho."""
    # Fundo em degradê vertical (azul-petróleo -> dourado claro)
    topo = np.array([0, 105, 120], dtype=float)
    base = np.array([240, 210, 140], dtype=float)
    gradiente = np.linspace(0, 1, altura)[:, None, None]
    matriz = (topo * (1 - gradiente) + base * gradiente).astype(np.uint8)
    matriz = np.repeat(matriz, largura, axis=1)
    imagem = Image.fromarray(matriz, mode="RGB")

    desenho = ImageDraw.Draw(imagem)
    # Sol
    desenho.ellipse([380, 30, 450, 100], fill=(250, 200, 60))
    # Lago
    desenho.ellipse([-60, 260, 540, 420], fill=(40, 140, 160))
    # Vitória-régia
    desenho.ellipse([150, 285, 330, 345], fill=(60, 160, 80))
    # Corpo do sapinho
    desenho.ellipse([185, 190, 295, 300], fill=(90, 190, 90))
    # Olhos
    for cx in (215, 265):
        desenho.ellipse([cx - 22, 160, cx + 22, 204], fill=(255, 255, 255))
        desenho.ellipse([cx - 10, 172, cx + 10, 196], fill=(30, 30, 30))
    # Boca sorrindo
    desenho.arc([215, 225, 265, 265], start=15, end=165, fill=(30, 80, 30), width=4)
    # Bochechas
    desenho.ellipse([195, 240, 220, 258], fill=(245, 150, 150))
    desenho.ellipse([260, 240, 285, 258], fill=(245, 150, 150))
    return imagem


def montagem_antes_depois(original: Image.Image, resultados: dict) -> Image.Image:
    """Monta uma grade rotulada com o original e cada transformação."""
    rotulos = ["original"] + list(resultados.keys())
    imagens = [original] + list(resultados.values())
    celula = 240
    colunas = 4
    linhas = (len(imagens) + colunas - 1) // colunas
    largura = colunas * celula
    altura = linhas * (celula + 28)
    grade = Image.new("RGB", (largura, altura), (245, 247, 248))
    desenho = ImageDraw.Draw(grade)
    for indice, (rotulo, imagem) in enumerate(zip(rotulos, imagens)):
        coluna, linha = indice % colunas, indice // colunas
        x, y = coluna * celula, linha * (celula + 28)
        miniatura = imagem.convert("RGB")
        miniatura.thumbnail((celula - 12, celula - 12))
        grade.paste(
            miniatura,
            (x + (celula - miniatura.width) // 2, y + (celula - miniatura.height) // 2),
        )
        desenho.text((x + 8, y + celula + 6), rotulo, fill=(10, 60, 70))
    return grade


def main() -> None:
    EXEMPLOS.mkdir(exist_ok=True)
    IMAGENS.mkdir(exist_ok=True)

    original = gerar_imagem_sintetica()
    salvar_imagem(original, EXEMPLOS / "00_original.png")
    print("original:", informacoes_imagem(original))

    resultados = {
        "redimensionar": redimensionar(original, 240, 180),
        "tons_de_cinza": converter_para_cinza(original),
        "blur": aplicar_blur(original, raio=4),
        "brilho_contraste": ajustar_brilho_contraste(
            original, brilho=1.25, contraste=1.3
        ),
        "rotacionar": rotacionar(original, 30),
        "recortar_quadrado": recortar_quadrado(original),
        "reducao_dimensionalidade": reducao_dimensionalidade(original, limiar=128),
    }
    for nome, imagem in resultados.items():
        destino = salvar_imagem(imagem, EXEMPLOS / f"{nome}.png")
        print(f"{nome}: {informacoes_imagem(imagem)} -> {destino.name}")

    montagem = montagem_antes_depois(original, resultados)
    salvar_imagem(montagem, IMAGENS / "antes_depois.png")
    print("montagem salva em imagens/antes_depois.png")


if __name__ == "__main__":
    main()
