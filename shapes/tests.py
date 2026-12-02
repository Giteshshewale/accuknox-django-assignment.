from django.test import SimpleTestCase

from .rectangle import Rectangle


class RectangleTests(SimpleTestCase):
    def test_iteration(self):
        r = Rectangle(10, 5)
        self.assertEqual(list(r), [{'length': 10}, {'width': 5}])

    def test_for_loop(self):
        for item in Rectangle(3, 4):
            print(item)
