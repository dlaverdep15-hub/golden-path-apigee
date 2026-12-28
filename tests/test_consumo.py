import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "scripts"))
import aprovisionar  # noqa: E402
import comun  # noqa: E402
import metricas  # noqa: E402
import modelos  # noqa: E402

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


def test_solo_los_aprobados_entran_en_la_ruta(tmp_path):
    base = "proveedor: vertex-ai\npublisher: google\nubicacion: global\n"
    (tmp_path / "a.yaml").write_text(base + "id: gemini-3.8-flash\nestado: aprobado\n")
    (tmp_path / "b.yaml").write_text(base + "id: viejo-1\nestado: retirado\n")
    assert modelos.rutas(modelos.aprobados(tmp_path)) == "(gemini-3\\.8-flash)"


def test_el_consumo_solo_usa_modelos_aprobados():
    ids = {m["id"] for m in modelos.aprobados()}
    for s in comun.solicitudes():
        assert s.get("modelo") is None or s["modelo"] in ids, s["nombre"]


def test_tablero():
    fila = {**S, "equipo": "mesa", "datos_personales": False}
    assert "| soporte-ti | soporte@example.com | bajo |" in metricas.tablero([fila])
