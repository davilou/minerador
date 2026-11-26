from datetime import datetime

import agenda
import nichos


def test_vencida_sem_registro() -> None:
    assert agenda.vencida(None, datetime(2026, 11, 26, 10))


def test_vencida_so_depois_de_24h() -> None:
    agora = datetime(2026, 11, 26, 10)
    assert not agenda.vencida("2026-11-25T10:00:01", agora)
    assert agenda.vencida("2026-11-25T10:00:00", agora)


def test_parametros_apontam_para_categorias_e_idiomas_que_existem() -> None:
    for idioma in agenda.PARAMETROS["idiomas"]:
        assert nichos.termos(idioma, agenda.PARAMETROS["categorias"])
