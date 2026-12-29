"""sapao_image_tools — processamento de imagens simples e direto.

Pacote criado por Rodrigo Andrade no projeto DIO
"Descomplicando a criação de pacotes de processamento de imagens
em Python" (trilha Suzano Python Developer).

Exemplo rápido:
    >>> from sapao_image_tools import ler_imagem, converter_para_cinza, salvar_imagem
    >>> cinza = converter_para_cinza(ler_imagem("foto.png"))
    >>> salvar_imagem(cinza, "foto_cinza.png")
"""

from .processamento import (
    ajustar_brilho_contraste,
    aplicar_blur,
    converter_para_cinza,
    recortar_quadrado,
    redimensionar,
    reducao_dimensionalidade,
    rotacionar,
)
from .utilidades import informacoes_imagem, ler_imagem, salvar_imagem

__version__ = "0.1.0"

__all__ = [
    "__version__",
    "ajustar_brilho_contraste",
    "aplicar_blur",
    "converter_para_cinza",
    "informacoes_imagem",
    "ler_imagem",
    "recortar_quadrado",
    "redimensionar",
    "reducao_dimensionalidade",
    "rotacionar",
    "salvar_imagem",
]
