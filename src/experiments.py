from pathlib import Path
from time import perf_counter
from statistics import median

import pandas as pd
import matplotlib.pyplot as plt

from .domain import (
    RegistroScania,
    Metricas
)

from .sorting import (
    InsertionSort,
    MergeSort,
    HeapSort
)

from .searching import (
    BuscaSequencial,
    BuscaBinaria,
    BuscaExponencial
)

from .hashtable import TabelaHash


BASE_DIR = Path(__file__).resolve().parents[1]

CSV_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "scania_amostra_10k.csv"
)

OUT_DIR = (
    BASE_DIR
    / "data"
    / "experiments"
)

OUT_DIR.mkdir(
    parents=True,
    exist_ok=True
)


class ExecutorExperimentos:

    def __init__(self):

        self.registros = []

    # --------------------------------------------------
    # Leitura da base
    # --------------------------------------------------

    def carregar_base(self):

        df = pd.read_csv(
            CSV_PATH
        )

        registros = []

        for _, linha in df.iterrows():

            registros.append(

                RegistroScania(
                    int(
                        linha[
                            "id_registro"
                        ]
                    ),
                    int(
                        linha[
                            "vehicle_id"
                        ]
                    ),
                    str(
                        linha[
                            "status_equipamento"
                        ]
                    ),
                    float(
                        linha[
                            "time_step"
                        ]
                    ),
                    float(
                        linha[
                            "sensor_171"
                        ]
                    ),
                    float(
                        linha[
                            "sensor_666"
                        ]
                    ),
                    None
                    if pd.isna(
                        linha[
                            "sensor_100"
                        ]
                    )
                    else float(
                        linha[
                            "sensor_100"
                        ]
                    )
                )
            )

        self.registros = registros

        return registros

    # --------------------------------------------------
    # Caracterização da base
    # --------------------------------------------------

    def caracterizar_base(self):

        df = pd.read_csv(
            CSV_PATH
        )

        resumo = pd.DataFrame({

            "registros":
                [len(df)],

            "veiculos_unicos":
                [
                    df[
                        "vehicle_id"
                    ].nunique()
                ],

            "operacao_normal":
                [
                    (
                        df[
                         "status_equipamento"
                        ]
                        ==
                        "Operacao Normal"
                    ).sum()
                ],

            "falha_reparo":
                [
                    (
                        df[
                         "status_equipamento"
                        ]
                        ==
                        "Falha e Reparo"
                    ).sum()
                ]
        })

        resumo.to_csv(
            OUT_DIR
            / "01_caracterizacao.csv",
            index=False
        )

        return resumo

    # --------------------------------------------------
    # Ordenações
    # --------------------------------------------------

    def experimento_ordenacao(self):

        algoritmos = {

            "Insertion":
                InsertionSort(),

            "Merge":
                MergeSort(),

            "Heap":
                HeapSort()
        }

        resultados = []

        for nome, algoritmo in (
            algoritmos.items()
        ):

            tempos = []

            metricas = Metricas()

            for _ in range(5):

                inicio = perf_counter()

                algoritmo.ordenar(
                    self.registros,
                    "sensor_171",
                    metricas
                )

                tempos.append(
                    perf_counter()
                    -
                    inicio
                )

            resultados.append({

                "algoritmo":
                    nome,

                "tempo_mediano":
                    median(
                        tempos
                    ),

                "comparacoes":
                    metricas.comparacoes,

                "movimentacoes":
                    metricas.movimentacoes
            })

        df = pd.DataFrame(
            resultados
        )

        df.to_csv(
            OUT_DIR
            / "02_ordenacao.csv",
            index=False
        )

        return df

    # --------------------------------------------------
    # Buscas
    # --------------------------------------------------

    def experimento_busca(self):

        registros = sorted(

            self.registros,

            key=lambda r:
            r.id_registro
        )

        algoritmos = {

            "Sequencial":
                BuscaSequencial(),

            "Binaria":
                BuscaBinaria(),

            "Exponencial":
                BuscaExponencial()
        }

        consultas = [

            registros[0].id_registro,

            registros[
                len(registros)//4
            ].id_registro,

            registros[
                len(registros)//2
            ].id_registro,

            999999999
        ]

        resultados = []

        for nome, busca in (
            algoritmos.items()
        ):

            busca.preparar(
                registros
            )

            tempos = []

            comparacoes = 0

            for _ in range(5):

                inicio = perf_counter()

                for chave in consultas:

                    r = busca.buscar(
                        chave
                    )

                    comparacoes += (
                        r.comparacoes
                    )

                tempos.append(
                    perf_counter()
                    -
                    inicio
                )

            resultados.append({

                "algoritmo":
                    nome,

                "tempo_mediano":
                    median(
                        tempos
                    ),

                "comparacoes":
                    comparacoes
            })

        df = pd.DataFrame(
            resultados
        )

        df.to_csv(
            OUT_DIR
            / "03_buscas.csv",
            index=False
        )

        return df

    # --------------------------------------------------
    # Hash
    # --------------------------------------------------

    def experimento_hash(self):

        capacidades = [
            113,
            503,
            1009
        ]

        resultados = []

        for capacidade in capacidades:

            tabela = TabelaHash(
                capacidade
            )

            inicio = perf_counter()

            for registro in (
                self.registros
            ):
                tabela.inserir(
                    registro
                )

            tempo = (
                perf_counter()
                -
                inicio
            )

            resultados.append({

                "capacidade":
                    capacidade,

                "fator_carga":
                    tabela.fator_carga(),

                "colisoes":
                    tabela.colisoes,

                "tempo":
                    tempo
            })

        df = pd.DataFrame(
            resultados
        )

        df.to_csv(
            OUT_DIR
            / "04_hash.csv",
            index=False
        )

        return df

     # TTotal(Q)

    def experimento_ttotal(self):
    
        registros = sorted(
            self.registros,
            key=lambda r: r.id_registro
        )
    
        algoritmos = {
    
            "Sequencial":
                BuscaSequencial(),
    
            "Binaria":
                BuscaBinaria(),
    
            "Exponencial":
                BuscaExponencial()
        }
    
        resultados = []
    
        consultas_q = [
            100,
            500,
            1000,
            2000,
            5000
        ]
    
        for nome, busca in algoritmos.items():
    
            inicio_preparo = perf_counter()
    
            busca.preparar(
                registros
            )
    
            tempo_preparo = (
                perf_counter()
                - inicio_preparo
            )
    
            chave = (
                registros[
                    len(registros)//2
                ].id_registro
            )
    
            inicio = perf_counter()
    
            repeticoes = 1000
    
            for _ in range(
                repeticoes
            ):
                busca.buscar(
                    chave
                )
    
            tempo_consulta = (
                perf_counter()
                - inicio
            ) / repeticoes
    
            for q in consultas_q:
    
                resultados.append({
    
                    "algoritmo":
                        nome,
    
                    "Q":
                        q,
    
                    "preparacao":
                        tempo_preparo,
    
                    "consulta":
                        tempo_consulta,
    
                    "ttotal":
                        (
                            tempo_preparo
                            +
                            q
                            *
                            tempo_consulta
                        )
                })
    
            df = pd.DataFrame(
                resultados
            )
    
            df.to_csv(
                OUT_DIR
                /
                "05_ttotal.csv",
                index=False
            )
    
            return df

    # --------------------------------------------------
    # Gráficos
    # --------------------------------------------------  

    def gerar_graficos(
        self,
        df_ord,
        df_bus,
        df_hash,
        df_ttotal
    ):

        plt.figure()

        plt.bar(
            df_ord[
                "algoritmo"
            ],
            df_ord[
                "tempo_mediano"
            ]
        )

        plt.title(
            "Ordenacoes"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            OUT_DIR
            / "grafico_ordenacao.png"
        )

        plt.close()

        plt.figure()

        plt.bar(
            df_bus[
                "algoritmo"
            ],
            df_bus[
                "tempo_mediano"
            ]
        )

        plt.title(
            "Buscas"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            OUT_DIR
            / "grafico_buscas.png"
        )

        plt.close()

        plt.figure()

        plt.plot(
            df_hash[
                "fator_carga"
            ],
            df_hash[
                "colisoes"
            ],
            marker="o"
        )

        plt.title(
            "Fator de carga x Colisoes"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            OUT_DIR
            / "grafico_hash.png"
        )

        plt.close()

        plt.figure()

        for algoritmo in (
            df_ttotal[
                "algoritmo"
            ].unique()
        ):

            grupo = (
                df_ttotal[
                    df_ttotal[
                        "algoritmo"
                    ]
                    ==
                    algoritmo
                ]
            )

            plt.plot(
                grupo["Q"],
                grupo["ttotal"],
                marker="o",
                linewidth=2,
                label=algoritmo
            )

        plt.legend()

        plt.xlabel(
            "Quantidade de consultas (Q)"
        )

        plt.ylabel(
            "TTotal(Q)"
        )

        plt.yscale("log")

        plt.title(
            "Preparacao + Q x Consulta"
        )

        plt.grid(True)

        plt.tight_layout()

        plt.savefig(
            OUT_DIR
            /
            "grafico_ttotal.png"
        )

        plt.close()

        
    # --------------------------------------------------
    # Execução Geral
    # --------------------------------------------------

    def executar_tudo(self):

        print(
            "Carregando base..."
        )

        self.carregar_base()

        self.caracterizar_base()

        print(
            "Ordenacoes..."
        )

        ord_df = (
            self.experimento_ordenacao()
        )

        print(
            "Buscas..."
        )

        busca_df = (
            self.experimento_busca()
        )

        print(
            "Hash..."
        )

        hash_df = (
            self.experimento_hash()
        )

        ttotal_df = (
            self.experimento_ttotal()
        )

        print(
            "Graficos..."
        )

        self.gerar_graficos(
            ord_df,
            busca_df,
            hash_df,
            ttotal_df
        )

        print(
            "Finalizado."
        )