import unittest

from gdo.mira_foxy.method.install import valid_extension_url


class InstallURLTest(unittest.TestCase):
    def test_https_only_and_no_credentials(self):
        self.assertTrue(valid_extension_url('https://example.org/foxy.xpi'))
        for url in ('', 'http://example.org/a', 'https://user:pass@example.org/a',
                    'javascript:alert(1)', 'https://[bad'):
            self.assertFalse(valid_extension_url(url), url)


if __name__ == '__main__':
    unittest.main()
