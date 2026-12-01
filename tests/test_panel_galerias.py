"""La portada seleccionada mantiene un orden coherente en toda la ficha."""
import re
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'docs'))
import panel_galerias as galerias


class OrdenGaleriaTest(unittest.TestCase):
    def test_cuerpo_y_grilla_comparten_orden_si_la_portada_no_es_primera(self):
        fotos = [
            {'src': '/foto-1.webp', 'w': 100, 'h': 70, 'alt': '', 'portada': False},
            {'src': '/portada.webp', 'w': 100, 'h': 70, 'alt': '', 'portada': True},
            {'src': '/foto-2.webp', 'w': 100, 'h': 70, 'alt': '', 'portada': False},
            {'src': '/foto-3.webp', 'w': 100, 'h': 70, 'alt': '', 'portada': False},
            {'src': '/foto-4.webp', 'w': 100, 'h': 70, 'alt': '', 'portada': False},
        ]
        fotos = galerias.portada_primera(fotos)
        cuerpo = galerias.bloque_filas('', 'Accor Hotels', fotos, [], 4)
        grilla = galerias.bloque_grilla(
            'Accor Hotels', fotos, galerias.figuras_planos('Accor Hotels', []))

        fotos_cuerpo = re.findall(r'<img\b[^>]*\bsrc="([^"]+)"', cuerpo)
        fotos_grilla = re.findall(
            r'<figure class="gallery-grid__item[^\"]*">\s*'
            r'<img\b[^>]*\bsrc="([^"]+)"', grilla, re.S)
        self.assertEqual(fotos_cuerpo, fotos_grilla[:4])
        self.assertEqual(fotos_grilla[0], '/portada.webp')


if __name__ == '__main__':
    unittest.main()
