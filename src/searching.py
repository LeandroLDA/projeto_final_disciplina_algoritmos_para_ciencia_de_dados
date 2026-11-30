from abc import ABC, abstractmethod
from .domain import ResultadoBusca


class EstrategiaBusca(ABC):

    @abstractmethod
    def preparar(self, registros):
        pass

    @abstractmethod
    def buscar(self, chave):
        pass


class BuscaSequencial(EstrategiaBusca):

    def preparar(self, registros):

        self.registros = registros

    def buscar(self, chave):

        comparacoes = 0

        for registro in self.registros:

            comparacoes += 1

            if registro.id_registro == chave:

                return ResultadoBusca(
                    chave,
                    True,
                    registro,
                    comparacoes
                )

        return ResultadoBusca(
            chave,
            False,
            None,
            comparacoes
        )


class BuscaBinaria(EstrategiaBusca):

    def preparar(self, registros):

        self.registros = registros

    def buscar(self, chave):

        ini = 0
        fim = len(self.registros) - 1

        comparacoes = 0

        while ini <= fim:

            meio = (ini + fim) // 2

            comparacoes += 1

            atual = (
                self.registros[meio]
                .id_registro
            )

            if atual == chave:

                return ResultadoBusca(
                    chave,
                    True,
                    self.registros[meio],
                    comparacoes
                )

            if atual < chave:
                ini = meio + 1
            else:
                fim = meio - 1

        return ResultadoBusca(
            chave,
            False,
            None,
            comparacoes
        )


class BuscaExponencial(EstrategiaBusca):

    def preparar(self, registros):

        self.registros = registros

    def buscar(self, chave):

        n = len(self.registros)

        comparacoes = 0

        if n == 0:

            return ResultadoBusca(
                chave,
                False,
                None,
                0
            )

        comparacoes += 1

        if (
            self.registros[0]
            .id_registro
            ==
            chave
        ):

            return ResultadoBusca(
                chave,
                True,
                self.registros[0],
                comparacoes
            )

        limite = 1

        while (
            limite < n
            and
            self.registros[
                limite
            ].id_registro
            < chave
        ):

            comparacoes += 1

            limite *= 2

        esquerda = limite // 2

        direita = min(
            limite,
            n - 1
        )

        while esquerda <= direita:

            meio = (
                esquerda
                + direita
            ) // 2

            comparacoes += 1

            atual = (
                self.registros[meio]
                .id_registro
            )

            if atual == chave:

                return ResultadoBusca(
                    chave,
                    True,
                    self.registros[meio],
                    comparacoes
                )

            if atual < chave:

                esquerda = meio + 1

            else:

                direita = meio - 1

        return ResultadoBusca(
            chave,
            False,
            None,
            comparacoes
        )