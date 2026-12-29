"""Testes do pacote sapao_image_tools (pytest)."""

import numpy as np
import pytest
from PIL import Image

import sapao_image_tools as sit


@pytest.fixture
def imagem_colorida() -> Image.Image:
    """Imagem RGB 80x60 com metade clara e metade escura."""
    matriz = np.zeros((60, 80, 3), dtype=np.uint8)
    matriz[:, :40] = (20, 20, 20)
    matriz[:, 40:] = (230, 200, 60)
    return Image.fromarray(matriz, mode="RGB")


def test_versao_existe():
    assert sit.__version__ == "0.1.0"


def test_redimensionar(imagem_colorida):
    resultado = sit.redimensionar(imagem_colorida, 40, 30)
    assert resultado.size == (40, 30)


def test_redimensionar_invalido(imagem_colorida):
    with pytest.raises(ValueError):
        sit.redimensionar(imagem_colorida, 0, 30)


def test_converter_para_cinza(imagem_colorida):
    resultado = sit.converter_para_cinza(imagem_colorida)
    assert resultado.mode == "L"
    assert resultado.size == imagem_colorida.size


def test_aplicar_blur_mantem_tamanho(imagem_colorida):
    resultado = sit.aplicar_blur(imagem_colorida, raio=3)
    assert resultado.size == imagem_colorida.size


def test_ajustar_brilho_contraste_clareia(imagem_colorida):
    resultado = sit.ajustar_brilho_contraste(imagem_colorida, brilho=1.5)
    media_antes = np.asarray(imagem_colorida).mean()
    media_depois = np.asarray(resultado).mean()
    assert media_depois > media_antes


def test_rotacionar_90_graus(imagem_colorida):
    resultado = sit.rotacionar(imagem_colorida, 90)
    assert resultado.size == (60, 80)


def test_recortar_quadrado(imagem_colorida):
    resultado = sit.recortar_quadrado(imagem_colorida)
    assert resultado.size == (60, 60)


def test_reducao_dimensionalidade_so_preto_e_branco(imagem_colorida):
    resultado = sit.reducao_dimensionalidade(imagem_colorida, limiar=128)
    valores = set(np.unique(np.asarray(resultado)).tolist())
    assert valores <= {0, 255}
    assert resultado.mode == "L"


def test_reducao_dimensionalidade_limiar_invalido(imagem_colorida):
    with pytest.raises(ValueError):
        sit.reducao_dimensionalidade(imagem_colorida, limiar=300)


def test_ler_salvar_e_informacoes(tmp_path, imagem_colorida):
    destino = tmp_path / "sub" / "imagem.png"
    salvo = sit.salvar_imagem(imagem_colorida, destino)
    assert salvo.exists()

    lida = sit.ler_imagem(destino)
    assert lida.size == imagem_colorida.size

    info = sit.informacoes_imagem(destino)
    assert info["largura"] == 80
    assert info["altura"] == 60
    assert info["modo"] == "RGB"
    assert info["formato"] == "PNG"


def test_ler_imagem_inexistente(tmp_path):
    with pytest.raises(FileNotFoundError):
        sit.ler_imagem(tmp_path / "nao_existe.png")


def test_aceita_caminho_nas_transformacoes(tmp_path, imagem_colorida):
    destino = tmp_path / "entrada.png"
    sit.salvar_imagem(imagem_colorida, destino)
    resultado = sit.converter_para_cinza(str(destino))
    assert resultado.mode == "L"
