from src.domain import RegistroScania
from src.repository import RepositorioScania
from src.hashtable import TabelaHash


def criar_registro(id_):

    return RegistroScania(
        id_registro=id_,
        vehicle_id=1,
        status_equipamento="Operacao Normal",
        time_step=1.0,
        sensor_171=100,
        sensor_666=200,
        sensor_100=300
    )


def test_registro_valido():

    r = criar_registro(1)

    assert r.id_registro == 1


def test_id_negativo():

    try:

        RegistroScania(
            -1,
            1,
            "Operacao Normal",
            1.0,
            1,
            1,
            1
        )

        assert False

    except ValueError:

        assert True


def test_inserir_registro():

    repo = RepositorioScania()

    repo.inserir(
        criar_registro(1)
    )

    assert repo.quantidade() == 1


def test_id_duplicado():

    repo = RepositorioScania()

    repo.inserir(
        criar_registro(1)
    )

    try:

        repo.inserir(
            criar_registro(1)
        )

        assert False

    except ValueError:

        assert True


def test_busca_repositorio():

    repo = RepositorioScania()

    repo.inserir(
        criar_registro(50)
    )

    assert (
        repo.consultar(50)
        is not None
    )


def test_remover():

    repo = RepositorioScania()

    repo.inserir(
        criar_registro(10)
    )

    assert repo.remover(10)

    assert (
        repo.consultar(10)
        is None
    )


def test_hash():

    tabela = TabelaHash()

    tabela.inserir(
        criar_registro(100)
    )

    assert (
        tabela.buscar(100)
        is not None
    )