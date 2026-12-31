"""Check labels, plotted colors and separate highlights without a GUI."""
import subprocess
import sys
import unittest
from io import BytesIO

import plumaplot as pp


class Preview(unittest.TestCase):
    def test_import_is_lightweight(self):
        subprocess.run([sys.executable, "-B", "-c",
                        "import sys, plumaplot; assert 'matplotlib' not in sys.modules"],
                       check=True)

    def test_invalid_input(self):
        for birds in ((), ("FP066",)):
            with self.assertRaisesRegex(ValueError, "at least two"):
                pp.compare(*birds)
        with self.assertRaises(ValueError):
            pp.preview("FP066", n=8)
        with self.assertRaises(KeyError):
            pp.compare("FP066", "not a bird")
        with self.assertRaisesRegex(KeyError, "Ambiguous"):
            pp.preview("Sietecolores")

    def test_preview_alias_and_labels(self):
        from matplotlib.figure import Figure

        fig = pp.preview("Relojero Andino")
        self.assertIsInstance(fig, Figure)
        self.assertEqual(len(fig.axes), 1)
        labels = [t.get_text() for t in fig.axes[0].texts]
        self.assertIn("FP076", labels[0])
        self.assertIn("Andean Motmot", labels[0])
        self.assertEqual([s for s in labels if s.startswith("#")],
                         [*pp.palette("FP076"), pp.accent("FP076")])

    def test_notebook_png_without_pyplot_setup(self):
        from matplotlib.image import imread

        for count, fig in enumerate((pp.preview("FP066"), pp.compare("FP066", "FP076")), 1):
            image = imread(BytesIO(fig._repr_png_()), format="png")
            self.assertGreater(image.shape[1], image.shape[0])
            self.assertGreater(image.std(), 0.02)
            self.assertEqual(len(fig.axes), count)

    def test_rendered_colors_and_order(self):
        from matplotlib.backends.backend_agg import FigureCanvasAgg
        from matplotlib.colors import to_hex
        import numpy as np

        for n, reverse in ((5, True), (7, False), (33, False), (None, True)):
            with self.subTest(n=n, reverse=reverse):
                fig = pp.compare("scarlet_macaw", "FP076", n=n, reverse=reverse)
                canvas = FigureCanvasAgg(fig)
                canvas.draw()
                pixels = np.asarray(canvas.buffer_rgba())
                self.assertEqual(len(fig.axes), 2)
                for ax, code in zip(fig.axes, ("FP066", "FP076")):
                    self.assertIn(code, ax.texts[0].get_text())
                    image, = ax.images
                    left, right, low, high = image.get_extent()
                    accent, = ax.patches
                    self.assertGreater(accent.get_x(), right)

                    def pixel(x):
                        col, row = ax.transData.transform((x, (low + high) / 2))
                        return pixels[-1 - int(row), int(col), :3].astype(int)

                    expected = pp.cmap(code, n, reverse=reverse)
                    self.assertEqual(image.get_cmap().N, expected.N)
                    if n is None:
                        # Each LUT entry occupies only a few rendered pixels.
                        self.assertEqual(image.get_cmap()(0), expected(0))
                        self.assertEqual(image.get_cmap()(256), expected(256))
                        self.assertEqual(image.get_cmap()(128), expected(128))
                    else:
                        for i in range(n):
                            x = left + (i + 0.5) * (right - left) / n
                            np.testing.assert_allclose(pixel(x), np.array(expected(i)[:3]) * 255,
                                                       atol=1)
                    swatch = pixel(accent.get_x() + accent.get_width() / 2)
                    self.assertEqual(to_hex(swatch / 255).upper(), pp.accent(code))


if __name__ == "__main__":
    unittest.main()
