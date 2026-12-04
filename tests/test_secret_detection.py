import unittest

from brain.core import SECRET


class SecretDetectionTests(unittest.TestCase):
    # Fabricated, non-functional values in the shapes real providers issue.
    CREDENTIALS = {
        'private key': '-----BEGIN OPENSSH PRIVATE KEY-----',
        'aws access key': 'AKIAABCDEFGHIJKLMNOP',
        'openai or anthropic key': 'sk-ant-api03-abcdefghijklmnopqrstuv',
        'github classic token': 'ghp_abcdefghijklmnopqrstuvwxyz0123',
        'github fine-grained token': 'github_pat_11ABCDEFG0abcdefghijklmnopqrstuvwxyz',
        'github oauth token': 'gho_abcdefghijklmnopqrstuvwxyz0123',
        'github app token': 'ghs_abcdefghijklmnopqrstuvwxyz0123',
        'gitlab token': 'glpat-abcdefghijklmnopqrst',
        'slack token': 'xoxb-EXAMPLE-not-a-real-token',
        'google api key': 'AIzaSyA1234567890abcdefghijklmnopqrstuv',
        'stripe live key': 'sk_live_abcdefghijklmnopqrstuv',
        'stripe restricted key': 'rk_test_abcdefghijklmnopqrstuv',
        'npm token': 'npm_abcdefghijklmnopqrstuvwxyz0123456789',
        'hugging face token': 'hf_abcdefghijklmnopqrstuvwxyz012345',
        'jwt': 'eyJhbGciOiJIUzI1NiJ9.eyJzdWIiOiIxMjM0In0.abcdefghijklmnop',
        'bearer header': 'Authorization: Bearer abcdef0123456789xyz',
        'database url': 'postgres://admin:hunter2pass@db.internal:5432/app',
        'password env': 'DB_PASSWORD=hunter2',
        'passwd yaml': 'passwd: hunter22',
        'client secret': 'client_secret = "abcdef123456"',
        'auth token': 'AUTH_TOKEN=abcdef123456',
        'refresh token': '"refresh_token": "abcdef123456"',
        'quoted token': 'TOKEN = "abcdefghijklmnopqrstuvwx"',
        'json private key': '"private_key": "abcdefghijkl0123"',
    }

    ORDINARY = {
        'token loop': 'for token in tokens(text):',
        'token call': 'token = next_token(stream)',
        'token prose': 'Each token is matched against the index.',
        'bearer prose': 'Bearer authentication-schemes are described in RFC 6750.',
        'plain url': 'https://github.com/BigBenKenobi/The-Brain',
        'ssh remote': 'git@github.com:example/repo.git',
        'url with port': 'http://localhost:8080/path',
        'password prose': 'Never store a password in the repository.',
        'short sk word': 'sk-learn is a nickname for scikit-learn',
    }

    def test_detects_common_credential_formats(self):
        for name, sample in self.CREDENTIALS.items():
            with self.subTest(name):
                self.assertIsNotNone(SECRET.search(sample), sample)

    def test_ignores_ordinary_code_and_prose(self):
        for name, sample in self.ORDINARY.items():
            with self.subTest(name):
                self.assertIsNone(SECRET.search(sample), sample)


if __name__ == '__main__':
    unittest.main()
