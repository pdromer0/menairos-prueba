"""Tests de la página del saludo (T-01 del hito 5)."""

import html
import re
import signal
import subprocess
import sys
import threading
import urllib.error
import urllib.request
from collections.abc import Iterator
from pathlib import Path
from urllib.parse import quote

import pytest

from menairos_prueba import pagina
from menairos_prueba.saludo_hora import saludo_hora

# El texto que eligió Pedro (opción A de su respuesta al escalado de T-02).
AVISO = "La hora no vale. Escribe un número del 0 al 23."


@pytest.fixture
def base() -> Iterator[str]:
    server = pagina.make_server(0)
    hilo = threading.Thread(
        target=server.serve_forever, kwargs={"poll_interval": 0.01}, daemon=True
    )
    hilo.start()
    try:
        yield f"http://127.0.0.1:{server.server_address[1]}"
    finally:
        server.shutdown()
        server.server_close()
        hilo.join()


def pedir(url: str) -> tuple[int, str, str]:
    """Devuelve el estado, el Content-Type y el cuerpo de una petición GET."""
    try:
        with urllib.request.urlopen(url, timeout=10) as respuesta:
            return (
                respuesta.status,
                respuesta.headers["Content-Type"],
                respuesta.read().decode("utf-8"),
            )
    except urllib.error.HTTPError as error:
        return (
            error.code,
            error.headers["Content-Type"] or "",
            error.read().decode("utf-8"),
        )


def con_hora(base: str, valor: str) -> tuple[int, str, str]:
    return pedir(f"{base}/?hora={quote(valor, safe='')}")


def valor_del_campo(cuerpo: str) -> str:
    campo = re.search(r'<input[^>]*name="hora"[^>]*>', cuerpo)
    assert campo is not None
    valor = re.search(r'value="([^"]*)"', campo.group(0))
    assert valor is not None
    return valor.group(1)


def sin_saludo(cuerpo: str) -> bool:
    return "<p>" not in cuerpo


def aviso_en(cuerpo: str) -> list[str]:
    """Los textos de los avisos de la página (`<p class="aviso">`), ya sin escapar."""
    return [
        html.unescape(texto)
        for texto in re.findall(r'<p class="aviso">(.*?)</p>', cuerpo, re.DOTALL)
    ]


# --- el formulario ---


def test_get_raiz_da_el_formulario(base: str) -> None:
    estado, tipo, cuerpo = pedir(f"{base}/")
    assert estado == 200
    assert tipo == "text/html; charset=utf-8"
    assert '<html lang="es">' in cuerpo
    assert re.search(r'<form[^>]*method="get"[^>]*action="/"', cuerpo)
    assert re.search(r'<input[^>]*type="text"[^>]*name="hora"', cuerpo)
    assert re.search(r"<button[^>]*>Saludar</button>", cuerpo)
    assert valor_del_campo(cuerpo) == ""
    assert sin_saludo(cuerpo)


@pytest.mark.parametrize(
    "atributo", ["required", "pattern", "min", "max", 'type="number"']
)
def test_el_campo_no_valida_en_el_navegador(base: str, atributo: str) -> None:
    _, _, cuerpo = pedir(f"{base}/")
    campo = re.search(r"<input[^>]*>", cuerpo)
    assert campo is not None
    assert atributo not in campo.group(0)


def test_el_formulario_no_tiene_javascript(base: str) -> None:
    _, _, cuerpo = pedir(f"{base}/")
    assert "<script" not in cuerpo


# --- el saludo ---


@pytest.mark.parametrize("hora", [0, 5, 6, 9, 13, 14, 17, 20, 21, 23])
def test_con_una_hora_valida_enseña_el_saludo_de_saludo_hora(
    base: str, hora: int
) -> None:
    estado, _, cuerpo = con_hora(base, str(hora))
    assert estado == 200
    assert f"<p>{saludo_hora(hora)}</p>" in cuerpo
    assert valor_del_campo(cuerpo) == str(hora)
    assert aviso_en(cuerpo) == []


def test_los_saludos_de_los_bordes_son_los_esperados(base: str) -> None:
    esperado = {
        0: "Hola.",
        5: "Hola.",
        6: "Buenos días.",
        13: "Buenos días.",
        14: "Buenas tardes.",
        20: "Buenas tardes.",
        21: "Hola.",
        23: "Hola.",
    }
    for hora, saludo in esperado.items():
        assert f"<p>{saludo}</p>" in con_hora(base, str(hora))[2]


def test_hora_9_da_buenos_dias(base: str) -> None:
    assert "<p>Buenos días.</p>" in pedir(f"{base}/?hora=9")[2]


def test_la_pagina_no_repite_los_tramos_llama_a_saludo_hora(
    base: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(pagina, "saludo_hora", lambda hora: f"saludo de prueba {hora}")
    assert "<p>saludo de prueba 7</p>" in pedir(f"{base}/?hora=7")[2]


@pytest.mark.parametrize(
    ("escrito", "numero"),
    [
        ("0", "0"),
        ("08", "8"),
        ("00", "0"),
        ("23", "23"),
        (" 23 ", "23"),
        ("  7", "7"),
        ("07  ", "7"),
    ],
)
def test_horas_validas_con_ceros_o_espacios(
    base: str, escrito: str, numero: str
) -> None:
    estado, _, cuerpo = con_hora(base, escrito)
    assert estado == 200
    assert valor_del_campo(cuerpo) == numero
    assert not sin_saludo(cuerpo)


def test_el_mas_de_la_url_es_un_espacio_y_se_quita(base: str) -> None:
    cuerpo = pedir(f"{base}/?hora=+9+")[2]
    assert "<p>Buenos días.</p>" in cuerpo
    assert valor_del_campo(cuerpo) == "9"


# --- la hora no válida ---


NO_VALIDAS = [
    "",
    " ",
    "   ",
    "a",
    "nueve",
    "9a",
    "7.5",
    "7,5",
    "+8",
    "-1",
    "-0",
    "24",
    "99",
    "100",
    "008",
    "000",
    "1 2",
    "\t9",
    "9\n",
    "٨",  # cifra arábigo-índica
    "８",  # cifra de ancho completo
    "²",
    "1٨",
    "<script>alert(1)</script>",
    '"><b>',
    "x" * 5000,
]


@pytest.mark.parametrize("escrito", NO_VALIDAS)
def test_una_hora_no_valida_da_200_y_el_formulario_vacio(
    base: str, escrito: str
) -> None:
    estado, _, cuerpo = con_hora(base, escrito)
    assert estado == 200
    assert valor_del_campo(cuerpo) == ""
    assert sin_saludo(cuerpo)
    assert '<form method="get" action="/">' in cuerpo


@pytest.mark.parametrize("escrito", NO_VALIDAS)
def test_una_hora_no_valida_no_se_copia_en_el_html(base: str, escrito: str) -> None:
    # Todas dan exactamente la misma página: nada de lo escrito entra en ella.
    assert con_hora(base, escrito)[2] == con_hora(base, "zzz")[2]


@pytest.mark.parametrize(
    "consulta",
    [
        "hora=9&hora=10",
        "hora=9&hora=9",
        "hora=9&hora=",
        "hora=&hora=9",
        "hora=9&hora=x&hora=10",
    ],
)
def test_el_parametro_repetido_no_vale(base: str, consulta: str) -> None:
    estado, _, cuerpo = pedir(f"{base}/?{consulta}")
    assert estado == 200
    assert valor_del_campo(cuerpo) == ""
    assert sin_saludo(cuerpo)


@pytest.mark.parametrize("consulta", ["hora", "hora=%ff", "hora=%", "x=1&hora=25"])
def test_otras_formas_de_mandar_una_hora_no_valida(base: str, consulta: str) -> None:
    estado, _, cuerpo = pedir(f"{base}/?{consulta}")
    assert estado == 200
    assert valor_del_campo(cuerpo) == ""
    assert sin_saludo(cuerpo)
    assert aviso_en(cuerpo) == [AVISO]


@pytest.mark.parametrize("consulta", ["", "otra=9", "Hora=9", "otra="])
def test_sin_hora_da_el_formulario_vacio_y_sin_aviso(base: str, consulta: str) -> None:
    estado, _, cuerpo = pedir(f"{base}/?{consulta}")
    assert estado == 200
    assert valor_del_campo(cuerpo) == ""
    assert sin_saludo(cuerpo)
    assert aviso_en(cuerpo) == []


def test_otro_parametro_no_impide_una_hora_valida(base: str) -> None:
    assert "<p>Buenos días.</p>" in pedir(f"{base}/?x=1&hora=9")[2]


# --- el aviso de la hora que no vale (T-02) ---


def test_el_texto_del_aviso_es_el_que_eligio_pedro() -> None:
    # Opción A de su respuesta al escalado, tal cual: no se cambia sin él.
    assert pagina.WARNING_TEXT == AVISO


def test_el_texto_del_aviso_esta_anotado_en_las_decisiones_de_pedro() -> None:
    fichero = Path(__file__).parents[1] / "docs/specs/hito-5/decisiones/T-02.yaml"
    decisiones = fichero.read_text(encoding="utf-8")
    assert f"«{AVISO}»" in decisiones
    assert "decidido_por: pedro" in decisiones


@pytest.mark.parametrize("escrito", NO_VALIDAS)
def test_una_hora_no_valida_enseña_el_aviso_una_vez(base: str, escrito: str) -> None:
    cuerpo = con_hora(base, escrito)[2]
    assert aviso_en(cuerpo) == [AVISO]
    assert cuerpo.count(AVISO) == 1


def test_el_aviso_va_despues_del_formulario_y_no_es_un_saludo(base: str) -> None:
    cuerpo = con_hora(base, "25")[2]
    assert cuerpo.index("</form>") < cuerpo.index(AVISO) < cuerpo.index("</body>")
    assert sin_saludo(cuerpo)


@pytest.mark.parametrize(
    "consulta", ["hora=9&hora=10", "hora=9&hora=", "hora=a&hora=b"]
)
def test_el_parametro_repetido_enseña_el_aviso(base: str, consulta: str) -> None:
    assert aviso_en(pedir(f"{base}/?{consulta}")[2]) == [AVISO]


def test_el_aviso_sale_en_la_pagina_de_una_hora_no_valida_y_en_ninguna_otra(
    base: str,
) -> None:
    assert AVISO not in pedir(f"{base}/")[2]
    for hora in range(24):
        assert AVISO not in con_hora(base, str(hora))[2]
    assert AVISO not in con_hora(base, " 08 ")[2]
    assert AVISO not in pedir(f"{base}/otra?hora=25")[2]


def test_el_aviso_va_escapado_y_sin_cambiar_nada_mas(
    base: str, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(pagina, "WARNING_TEXT", "Uno <b>&\"' «dos».")
    cuerpo = con_hora(base, "25")[2]
    assert '<p class="aviso">Uno &lt;b&gt;&amp;&quot;&#x27; «dos».</p>' in cuerpo
    assert "<b>" not in cuerpo


def test_el_aviso_no_repite_lo_escrito(base: str) -> None:
    cuerpo = con_hora(base, "25 sentinela & <i>")[2]
    assert "sentinela" not in cuerpo
    assert "25" not in cuerpo
    assert valor_del_campo(cuerpo) == ""


def test_parse_hour_acepta_de_0_a_23_y_nada_mas() -> None:
    assert [pagina.parse_hour(str(h)) for h in range(24)] == list(range(24))
    assert pagina.parse_hour("24") is None
    assert pagina.parse_hour("008") is None
    assert pagina.parse_hour("٨") is None


# --- otras rutas ---


@pytest.mark.parametrize(
    "ruta",
    ["/otra", "/index.html", "/hora", "//x", "/%2e%2e/", "/a/b", "/favicon.ico"],
)
def test_otras_rutas_dan_404(base: str, ruta: str) -> None:
    assert pedir(f"{base}{ruta}")[0] == 404


def test_dos_barras_llegan_a_la_raiz_porque_http_server_las_junta(base: str) -> None:
    assert pedir(f"{base}//?hora=9") == pedir(f"{base}/?hora=9")


def test_otra_ruta_con_hora_valida_tambien_da_404(base: str) -> None:
    estado, _, cuerpo = pedir(f"{base}/otra?hora=9")
    assert estado == 404
    assert "Buenos días" not in cuerpo


# --- el servidor y el arranque ---


def test_el_servidor_solo_escucha_en_127_0_0_1() -> None:
    server = pagina.make_server(0)
    try:
        assert server.server_address[0] == "127.0.0.1"
    finally:
        server.server_close()


def test_el_puerto_por_defecto_es_8000() -> None:
    assert pagina.DEFAULT_PORT == 8000


def test_main_escribe_la_direccion_y_se_para_con_ctrl_c(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    def interrumpir(self: object, *args: object, **kwargs: object) -> None:
        raise KeyboardInterrupt

    monkeypatch.setattr(pagina.ThreadingHTTPServer, "serve_forever", interrumpir)
    assert pagina.main(["--puerto", "0"]) == 0
    salida = capsys.readouterr()
    assert re.fullmatch(r"http://127\.0\.0\.1:\d+/\n", salida.out)
    assert salida.err == ""


def test_main_usa_el_puerto_de_puerto_n(monkeypatch: pytest.MonkeyPatch) -> None:
    pedidos: list[int] = []

    def falso(port: int = 8000) -> pagina.ThreadingHTTPServer:
        pedidos.append(port)
        raise OSError(98, "ocupado")

    monkeypatch.setattr(pagina, "make_server", falso)
    pagina.main(["--puerto", "8123"])
    pagina.main([])
    assert pedidos == [8123, 8000]


def test_main_con_el_puerto_ocupado_da_un_error_sin_traza(
    capsys: pytest.CaptureFixture[str],
) -> None:
    ocupado = pagina.make_server(0)
    try:
        puerto = ocupado.server_address[1]
        assert pagina.main(["--puerto", str(puerto)]) == 1
    finally:
        ocupado.server_close()
    salida = capsys.readouterr()
    assert f"No se pudo abrir el puerto {puerto}" in salida.err
    assert "Traceback" not in salida.err


@pytest.mark.parametrize("puerto", ["x", "-1", "65536", "8.0", ""])
def test_main_rechaza_un_puerto_no_valido(puerto: str) -> None:
    with pytest.raises(SystemExit) as salida:
        pagina.main(["--puerto", puerto])
    assert salida.value.code == 2


def test_la_orden_real_se_para_con_ctrl_c_sin_traza() -> None:
    proceso = subprocess.Popen(
        [sys.executable, "-m", "menairos_prueba.pagina", "--puerto", "0"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    try:
        assert proceso.stdout is not None
        linea = proceso.stdout.readline()
        puerto = re.fullmatch(r"http://127\.0\.0\.1:(\d+)/\n", linea)
        assert puerto is not None
        assert (
            "<p>Buenos días.</p>"
            in pedir(f"http://127.0.0.1:{puerto.group(1)}/?hora=9")[2]
        )
        proceso.send_signal(signal.SIGINT)
        _, err = proceso.communicate(timeout=10)
    finally:
        if proceso.poll() is None:
            proceso.kill()
            proceso.communicate()
    assert proceso.returncode == 0
    assert "Traceback" not in err
    assert "KeyboardInterrupt" not in err
