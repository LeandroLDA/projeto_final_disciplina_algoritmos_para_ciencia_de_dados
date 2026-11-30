from abc import ABC, abstractmethod


class EstrategiaOrdenacao(ABC):

    @abstractmethod
    def ordenar(self, registros, chave, metricas):
        pass


class InsertionSort(EstrategiaOrdenacao):

    def ordenar(self, registros, chave, metricas):

        dados = registros.copy()

        for i in range(1, len(dados)):

            atual = dados[i]

            j = i - 1

            while j >= 0:

                metricas.comparacoes += 1

                if getattr(dados[j], chave) <= getattr(atual, chave):
                    break

                dados[j + 1] = dados[j]

                metricas.movimentacoes += 1

                j -= 1

            dados[j + 1] = atual

        return dados


class MergeSort(EstrategiaOrdenacao):

    def ordenar(self, registros, chave, metricas):

        if len(registros) <= 1:
            return registros.copy()

        meio = len(registros) // 2

        esquerda = self.ordenar(
            registros[:meio],
            chave,
            metricas
        )

        direita = self.ordenar(
            registros[meio:],
            chave,
            metricas
        )

        return self._merge(
            esquerda,
            direita,
            chave,
            metricas
        )

    def _merge(
        self,
        esquerda,
        direita,
        chave,
        metricas
    ):

        resultado = []

        i = 0
        j = 0

        while (
            i < len(esquerda)
            and
            j < len(direita)
        ):

            metricas.comparacoes += 1

            if (
                getattr(esquerda[i], chave)
                <=
                getattr(direita[j], chave)
            ):

                resultado.append(
                    esquerda[i]
                )

                i += 1

            else:

                resultado.append(
                    direita[j]
                )

                j += 1

            metricas.movimentacoes += 1

        while i < len(esquerda):

            resultado.append(
                esquerda[i]
            )

            metricas.movimentacoes += 1

            i += 1

        while j < len(direita):

            resultado.append(
                direita[j]
            )

            metricas.movimentacoes += 1

            j += 1

        return resultado


class HeapSort(EstrategiaOrdenacao):

    def ordenar(
        self,
        registros,
        chave,
        metricas
    ):

        dados = registros.copy()

        n = len(dados)

        for i in range(
            n // 2 - 1,
            -1,
            -1
        ):

            self._heapify(
                dados,
                n,
                i,
                chave,
                metricas
            )

        for fim in range(
            n - 1,
            0,
            -1
        ):

            dados[0], dados[fim] = (
                dados[fim],
                dados[0]
            )

            metricas.movimentacoes += 1

            self._heapify(
                dados,
                fim,
                0,
                chave,
                metricas
            )

        return dados

    def _heapify(
        self,
        vetor,
        tamanho,
        raiz,
        chave,
        metricas
    ):

        while True:

            maior = raiz

            esquerdo = (
                2 * raiz + 1
            )

            direito = (
                2 * raiz + 2
            )

            if esquerdo < tamanho:

                metricas.comparacoes += 1

                if (
                    getattr(
                        vetor[esquerdo],
                        chave
                    )
                    >
                    getattr(
                        vetor[maior],
                        chave
                    )
                ):
                    maior = esquerdo

            if direito < tamanho:

                metricas.comparacoes += 1

                if (
                    getattr(
                        vetor[direito],
                        chave
                    )
                    >
                    getattr(
                        vetor[maior],
                        chave
                    )
                ):
                    maior = direito

            if maior == raiz:
                break

            vetor[raiz], vetor[maior] = (
                vetor[maior],
                vetor[raiz]
            )

            metricas.movimentacoes += 1

            raiz = maior