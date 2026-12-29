"""Leitura, escrita e inspeção de imagens do pacote sapao_image_tools."""

from __future__ import annotations

from pathlib import Path
from typing import Dict, Union

from PIL import Image


def ler_imagem(caminho: Union[str, Path]) -> Image.Image:
    """Lê uma imagem do disco e a devolve carregada em memória.

    Args:
        caminho: caminho do arquivo de imagem (PNG, JPG etc.).

    Returns:
        Objeto PIL.Image com os pixels já carregados.

    Raises:
        FileNotFoundError: se o arquivo não existir.
    """
    caminho = Path(caminho)
    if not caminho.exists():
        raise FileNotFoundError(f"imagem não encontrada: {caminho}")
    with Image.open(caminho) as imagem:
        return imagem.copy()


def salvar_imagem(
    imagem: Image.Image, caminho: Union[str, Path]
) -> Path:
    """Salva a imagem no caminho indicado, criando as pastas se preciso.

    Args:
        imagem: objeto PIL.Image a salvar.
        caminho: destino do arquivo; o formato é deduzido da extensão.

    Returns:
        Path do arquivo salvo.
    """
    destino = Path(caminho)
    destino.parent.mkdir(parents=True, exist_ok=True)
    imagem.save(destino)
    return destino


def informacoes_imagem(
    entrada: Union[str, Path, Image.Image]
) -> Dict[str, object]:
    """Retorna informações básicas da imagem.

    Args:
        entrada: caminho da imagem ou objeto PIL.Image.

    Returns:
        Dicionário com ``largura``, ``altura``, ``tamanho`` (tupla),
        ``modo`` (ex.: "RGB", "L") e ``formato`` (ex.: "PNG", "JPEG"
        ou None quando a imagem veio de memória).
    """
    if isinstance(entrada, Image.Image):
        imagem = entrada
        formato = imagem.format
    else:
        with Image.open(entrada) as aberta:
            formato = aberta.format
            imagem = aberta.copy()
    largura, altura = imagem.size
    return {
        "largura": largura,
        "altura": altura,
        "tamanho": imagem.size,
        "modo": imagem.mode,
        "formato": formato,
    }
