"""La intervencion admite texto libre y su version inglesa en la ficha."""
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'docs'))
import en_gen
import panel_generar


class IntervencionLibreTest(unittest.TestCase):
    def test_conserva_rotulos_historicos_y_muestra_texto_personalizado(self):
        self.assertEqual(panel_generar.intervencion_publica(
            {'intervencion': 'interiorismo'}), 'Interiorismo')
        self.assertEqual(panel_generar.intervencion_publica(
            {'intervencion': 'ambos'}), 'Arquitectura e interiorismo')
        self.assertEqual(panel_generar.intervencion_publica(
            {'intervencion': 'Ampliación y reciclaje'}),
            'Ampliación y reciclaje')

    def test_escapa_marcado_del_texto_libre_antes_de_publicarlo(self):
        obra = {
            'intervencion': '<ampliación> & reciclaje',
            'estado': 'en_proyecto',
        }
        base = ('<div class="spec-row"><dt>Intervención</dt>'
                '<dd>A definir</dd></div>')
        resultado = panel_generar.bloque_ficha(obra, base)
        self.assertIn('&lt;ampliación&gt; &amp; reciclaje', resultado)
        self.assertNotIn('<ampliación>', resultado)

    def test_usa_la_version_inglesa_del_panel_en_el_espejo(self):
        pagina = ('<div class="spec-row"><dt>Intervention</dt>'
                  '<dd>Custom project scope</dd></div>')
        with patch.dict(en_gen.INTERVENCIONES_EN,
                        {'obra-ejemplo': 'Extension & refurbishment'}):
            resultado = en_gen.poner_intervencion_en(
                pagina, '/proyectos/obra-ejemplo/')
        self.assertIn('<dd>Extension &amp; refurbishment</dd>', resultado)


if __name__ == '__main__':
    unittest.main()
