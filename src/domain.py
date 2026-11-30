from dataclasses import dataclass
from typing import Optional


@dataclass
class RegistroScania:
    """
    Entidade principal do domínio.
    """

    id_registro: int
    vehicle_id: int
    status_equipamento: str

    time_step: float

    sensor_171: float
    sensor_666: float

    sensor_100: Optional[float]

    def __post_init__(self):

        if self.id_registro < 0:
            raise ValueError(
                "id_registro deve ser nao negativo"
            )

        if not self.status_equipamento:
            raise ValueError(
                "status_equipamento invalido"
            )


@dataclass
class Metricas:

    comparacoes: int = 0

    movimentacoes: int = 0

    colisoes: int = 0

    consultas: int = 0

    insercoes: int = 0

    remocoes: int = 0

    tempo_execucao: float = 0.0


@dataclass
class ResultadoBusca:

    chave: int

    encontrado: bool

    registro: Optional[RegistroScania]

    comparacoes: int


@dataclass
class ResultadoExecucao:

    algoritmo: str

    tamanho_base: int

    tempo_execucao: float

    comparacoes: int

    movimentacoes: int


@dataclass
class ResultadoHash:

    fator_carga: float

    colisoes: int

    consultas_realizadas: int

    tempo_medio: float