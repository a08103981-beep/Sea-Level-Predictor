import unittest
import sea_level_predictor as slp


class SeaLevelPredictorTestCase(unittest.TestCase):
    def test_draw_plot(self):
        fig = slp.draw_plot()
        self.assertIsNotNone(fig)


def test_draw_plot():
    unittest.main(exit=False)
