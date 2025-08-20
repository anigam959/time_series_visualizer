import unittest
import time_series_visualizer
import matplotlib as mpl

class DataCleaningTestCase(unittest.TestCase):
    def setUp(self):
        self.df = time_series_visualizer.df

    def test_data_cleaning(self):
        # Check if data is cleaned
        self.assertTrue(self.df['value'].max() <= 177613.075)
        self.assertTrue(self.df['value'].min() >= 17876.4)


class LinePlotTestCase(unittest.TestCase):
    def test_line_plot(self):
        fig = time_series_visualizer.draw_line_plot()
        self.assertIsInstance(fig, mpl.figure.Figure)


class BarPlotTestCase(unittest.TestCase):
    def test_bar_plot(self):
        fig = time_series_visualizer.draw_bar_plot()
        self.assertIsInstance(fig, mpl.figure.Figure)


class BoxPlotTestCase(unittest.TestCase):
    def test_box_plot(self):
        fig = time_series_visualizer.draw_box_plot()
        self.assertIsInstance(fig, mpl.figure.Figure)


if __name__ == "__main__":
    unittest.main()
