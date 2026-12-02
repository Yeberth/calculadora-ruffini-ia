import unittest

from app import translate_wolfram_text, translate_wolfram_title


class WolframLocalizationTests(unittest.TestCase):
    def test_translates_common_pod_titles(self):
        self.assertEqual(translate_wolfram_title('Input interpretation'), 'Interpretación de entrada')
        self.assertEqual(translate_wolfram_title('Result'), 'Resultado')
        self.assertEqual(translate_wolfram_title('Unmapped pod'), 'Unmapped pod')

    def test_translates_common_result_terms_and_keeps_numbers(self):
        translated = translate_wolfram_text(
            '2.146 million people (world rank: 1st) in Paris, France (2020 estimate)'
        )
        self.assertEqual(
            translated,
            '2.146 millones de personas (puesto mundial: 1.º) en París, Francia (estimación de 2020)'
        )


if __name__ == '__main__':
    unittest.main()
