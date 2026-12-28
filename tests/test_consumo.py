import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import aprovisionar  # noqa: E402

S = {
    "tipo": "modelo",
    "nombre": "soporte-ti",
    "dueno": "soporte@example.com",
    "riesgo": "bajo",
    "client_id": "EjemploSoporteTi00000001",
    "modelo": "gemini-3.5-flash-lite",
    "cuota_tokens": 200000,
    "intervalo_minutos": 60,
}


def test_la_cuota_del_archivo_llega_al_producto():
    cfg = aprovisionar.producto(S)["llmOperationGroup"]["operationConfigs"][0]
    assert cfg["llmTokenQuota"]["limit"] == "200000"
    assert cfg["llmOperations"][0]["model"] == "gemini-3.5-flash-lite"


def test_un_client_id_no_cambia_de_dueno():
    try:
        aprovisionar.por_consumidor([S, {**S, "nombre": "otro", "dueno": "x@example.com"}])
    except ValueError:
        return
    raise AssertionError("debió rechazarlo")
