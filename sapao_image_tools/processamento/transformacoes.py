"""Transformações de imagens do pacote sapao_image_tools.

Cada função aceita um caminho (str/Path) ou um objeto ``PIL.Image.Image``
e retorna um novo ``PIL.Image.Image``, sem alterar a imagem original.
"""

from __future__ import annotations

from pathlib import Path
from typing import Tuple, Union

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter

EntradaImagem = Union[str, Path, Image.Image]


def _abrir(entrada: EntradaImagem) -> Image.Image:
    """Garante uma cópia em memória da imagem de entrada."""
    if isinstance(entrada, Image.Image):
        return entrada.copy()
    with Image.open(entrada) as imagem:
        return imagem.copy()


def redimensionar(
    entrada: EntradaImagem, largura: int, altura: int
) -> Image.Image:
    """Redimensiona a imagem para ``largura`` x ``altura`` pixels.

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.
        largura: nova largura em pixels (maior que zero).
        altura: nova altura em pixels (maior que zero).

    Returns:
        Nova imagem redimensionada com filtro de alta qualidade (LANCZOS).
    """
    if largura <= 0 or altura <= 0:
        raise ValueError("largura e altura devem ser maiores que zero")
    return _abrir(entrada).resize((largura, altura), Image.LANCZOS)


def converter_para_cinza(entrada: EntradaImagem) -> Image.Image:
    """Converte a imagem para tons de cinza (modo ``L``).

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.

    Returns:
        Nova imagem em escala de cinza, com um único canal.
    """
    return _abrir(entrada).convert("L")


def aplicar_blur(entrada: EntradaImagem, raio: float = 2.0) -> Image.Image:
    """Aplica desfoque gaussiano (blur) na imagem.

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.
        raio: intensidade do desfoque; quanto maior, mais borrado.

    Returns:
        Nova imagem desfocada.
    """
    if raio < 0:
        raise ValueError("raio não pode ser negativo")
    return _abrir(entrada).filter(ImageFilter.GaussianBlur(radius=raio))


def ajustar_brilho_contraste(
    entrada: EntradaImagem, brilho: float = 1.0, contraste: float = 1.0
) -> Image.Image:
    """Ajusta brilho e contraste da imagem.

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.
        brilho: fator de brilho (1.0 mantém, >1 clareia, <1 escurece).
        contraste: fator de contraste (1.0 mantém, >1 aumenta).

    Returns:
        Nova imagem com brilho e contraste ajustados.
    """
    imagem = _abrir(entrada).convert("RGB")
    imagem = ImageEnhance.Brightness(imagem).enhance(brilho)
    imagem = ImageEnhance.Contrast(imagem).enhance(contraste)
    return imagem


def rotacionar(
    entrada: EntradaImagem, angulo: float, expandir: bool = True
) -> Image.Image:
    """Rotaciona a imagem em ``angulo`` graus (sentido anti-horário).

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.
        angulo: ângulo de rotação em graus.
        expandir: se True, amplia a tela para não cortar os cantos.

    Returns:
        Nova imagem rotacionada.
    """
    return _abrir(entrada).rotate(angulo, expand=expandir)


def recortar_quadrado(entrada: EntradaImagem) -> Image.Image:
    """Recorta o maior quadrado central possível da imagem.

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.

    Returns:
        Nova imagem quadrada, recortada a partir do centro.
    """
    imagem = _abrir(entrada)
    largura, altura = imagem.size
    lado = min(largura, altura)
    esquerda = (largura - lado) // 2
    topo = (altura - lado) // 2
    return imagem.crop((esquerda, topo, esquerda + lado, topo + lado))


def reducao_dimensionalidade(
    entrada: EntradaImagem, limiar: int = 128
) -> Image.Image:
    """Reduz a imagem a preto e branco por binarização com limiar.

    Inspirada no artigo de referência da DIO: a imagem é convertida
    para tons de cinza e cada pixel vira preto (0) se estiver abaixo
    do limiar ou branco (255) se estiver acima, reduzindo a
    dimensionalidade da informação de cor para um único bit por pixel.

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.
        limiar: valor de corte entre 0 e 255 (padrão 128).

    Returns:
        Nova imagem binarizada em modo ``L`` (só pixels 0 e 255).
    """
    if not 0 <= limiar <= 255:
        raise ValueError("limiar deve estar entre 0 e 255")
    cinza = converter_para_cinza(entrada)
    matriz = np.asarray(cinza)
    binaria = np.where(matriz >= limiar, 255, 0).astype(np.uint8)
    return Image.fromarray(binaria, mode="L")
