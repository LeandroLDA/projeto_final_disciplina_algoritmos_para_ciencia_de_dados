from src.hashtable import TabelaHash
from src.domain import RegistroScania

tabela = TabelaHash()

registro = RegistroScania(
    id_registro=1,
    vehicle_id=10,
    status_equipamento="Operacao Normal",
    time_step=1.0,
    sensor_171=100,
    sensor_666=200,
    sensor_100=300
)

tabela.inserir(registro)

print(tabela.buscar(1))
print(tabela.fator_carga())