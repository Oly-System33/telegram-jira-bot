import unittest


class ImportTests(unittest.TestCase):
    def test_app_imports(self):
        import app.main  # noqa: F401
        import app.bot.ticket_flow  # noqa: F401


if __name__ == "__main__":
    unittest.main()
