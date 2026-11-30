from typing import List
from .domain import RegistroScania


class RepositorioScania:

    def __init__(self):

        self._registros: List[
            RegistroScania
        ] = []

    @property
    def registros(self):

        return self._registros

    def inserir(
        self,
        registro: RegistroScania
    ) -> None:

        for existente in self._registros:

            if (
                existente.id_registro
                ==
                registro.id_registro
            ):
                raise ValueError(
                    "id duplicado"
                )

        self._registros.append(
            registro
        )

    def remover(
        self,
        id_registro: int
    ) -> bool:

        for i, registro in enumerate(
            self._registros
        ):

            if (
                registro.id_registro
                ==
                id_registro
            ):

                del self._registros[i]

                return True

        return False

    def consultar(
        self,
        id_registro: int
    ):

        for registro in self._registros:

            if (
                registro.id_registro
                ==
                id_registro
            ):
                return registro

        return None

    def atualizar(
        self,
        id_registro: int,
        **alteracoes
    ) -> None:

        registro = self.consultar(
            id_registro
        )

        if registro is None:

            raise ValueError(
                "registro inexistente"
            )

        for campo, valor in alteracoes.items():

            if campo == "id_registro":
               raise ValueError(
                   "id_registro nao pode ser alterado"
                )

            if hasattr(registro, campo):

                setattr(
                    registro,
                    campo,
                    valor
                )

    def quantidade(self):

        return len(
            self._registros
        )