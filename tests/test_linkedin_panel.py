import re
import unittest
from pathlib import Path

from docs import panel_verificar_salida as salida


RAIZ = Path(__file__).resolve().parents[1]


class EnlacesLinkedInPanelTest(unittest.TestCase):
    def setUp(self):
        self.html_es = (RAIZ / 'estudio' / 'index.html').read_text(encoding='utf-8')
        self.patrones = {
            clave: patron
            for clave, _ruta, patron in salida.panel_textos.ubicaciones([])
            if clave in salida.panel_textos.ENLACES_LINKEDIN
        }

    def test_los_dos_perfiles_del_espejo_coinciden_con_el_origen(self):
        filas = []
        for clave, patron in self.patrones.items():
            enlace = re.search(patron, self.html_es, re.S)
            self.assertIsNotNone(enlace, clave)
            filas.append({'clave': clave, 'en': enlace.group(1)})

        problemas = []
        salida.verificar_ingles([], filas, problemas)

        self.assertEqual([], problemas)

    def test_un_enlace_que_no_llego_al_espejo_falla_la_verificacion(self):
        filas = [
            {'clave': clave, 'en': 'https://www.linkedin.com/in/perfil-cambiado/'}
            for clave in self.patrones
        ]

        problemas = []
        salida.verificar_ingles([], filas, problemas)

        self.assertEqual(2, len(problemas))
        self.assertTrue(all('no llego al espejo' in p for p in problemas))

    def test_solo_acepta_perfiles_https_de_linkedin(self):
        validar = salida.panel_textos.validar_linkedin

        self.assertTrue(validar('https://www.linkedin.com/in/perfil/'))
        self.assertFalse(validar('http://www.linkedin.com/in/perfil/'))
        self.assertFalse(validar('https://example.com/in/perfil/'))
        self.assertFalse(validar('javascript:alert(1)'))

    def test_titulo_y_nombres_de_socios_se_pueden_encontrar_en_la_pagina(self):
        claves = {
            clave: patron
            for clave, _ruta, patron in salida.panel_textos.ubicaciones([])
            if clave in (
                'estudio.socios_titulo',
                'estudio.socio_1_nombre',
                'estudio.socio_2_nombre',
            )
        }

        self.assertEqual(3, len(claves))
        for clave, patron in claves.items():
            with self.subTest(clave=clave):
                self.assertIsNotNone(re.search(patron, self.html_es, re.S))


if __name__ == '__main__':
    unittest.main()
