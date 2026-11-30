from .domain import RegistroScania


class TabelaHash:
    """
    Implementação por encadeamento (chaining).

    Requisitos das diretrizes:
    - inserção
    - consulta
    - remoção
    - colisões
    - fator de carga
    """

    def __init__(self, capacidade=1009):

        if capacidade <= 0:
            raise ValueError(
                "capacidade deve ser positiva"
            )

        self.capacidade = capacidade

        self.baldes = [
            []
            for _ in range(
                capacidade
            )
        ]

        self.colisoes = 0

    def _hash(
        self,
        chave: int
    ) -> int:

        return (
            chave
            %
            self.capacidade
        )

    def inserir(
        self,
        registro: RegistroScania
    ) -> None:

        posicao = self._hash(
            registro.id_registro
        )

        balde = self.baldes[
            posicao
        ]

        if len(balde) > 0:
            self.colisoes += 1

        for existente in balde:

            if (
                existente.id_registro
                ==
                registro.id_registro
            ):
                raise ValueError(
                    "ID duplicado"
                )

        balde.append(
            registro
        )

    def buscar(
        self,
        chave: int
    ):

        posicao = self._hash(
            chave
        )

        balde = self.baldes[
            posicao
        ]

        for registro in balde:

            if (
                registro.id_registro
                ==
                chave
            ):

                return registro

        return None

    def remover(
        self,
        chave: int
    ) -> bool:

        posicao = self._hash(
            chave
        )

        balde = self.baldes[
            posicao
        ]

        for indice, registro in enumerate(
            balde
        ):

            if (
                registro.id_registro
                ==
                chave
            ):

                del balde[
                    indice
                ]

                return True

        return False

    def quantidade_registros(
        self
    ) -> int:

        total = 0

        for balde in self.baldes:

            total += len(
                balde
            )

        return total

    def fator_carga(
        self
    ) -> float:

        return (
            self.quantidade_registros()
            /
            self.capacidade
        )

    def quantidade_baldes_ocupados(
        self
    ) -> int:

        ocupados = 0

        for balde in self.baldes:

            if len(balde) > 0:
                ocupados += 1

        return ocupados

    def estatisticas(
        self
    ) -> dict:

        return {
            "capacidade":
                self.capacidade,

            "registros":
                self.quantidade_registros(),

            "fator_carga":
                self.fator_carga(),

            "colisoes":
                self.colisoes,

            "baldes_ocupados":
                self.quantidade_baldes_ocupados()
        }