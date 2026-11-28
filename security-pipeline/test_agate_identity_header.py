import secrets
import unittest

from agate_identity_header import HEADER_LENGTH, HeaderError, create_header, verify_header


class AgateIdentityHeaderTests(unittest.TestCase):
    def setUp(self):
        self.key = secrets.token_bytes(32)
        self.keys = {"node-key-01": self.key}

    def test_header_is_exactly_380_and_starts_with_agate(self):
        header = create_header(
            company="Acme Corporation", node_id="NODE-01",
            solution_id="SOL-001", key_id="node-key-01",
            key=self.key, timestamp=1800000000, nonce="a" * 32,
        )
        self.assertEqual(len(header), HEADER_LENGTH)
        self.assertTrue(header.startswith("AGATE"))
        self.assertIn("Acme Corporation", header)
        self.assertIn("NODE-01", header)

    def test_valid_header_verifies(self):
        header = create_header(
            company="Acme Corporation", node_id="NODE-01",
            solution_id="SOL-001", key_id="node-key-01",
            key=self.key, timestamp=1800000000, nonce="b" * 32,
        )
        result = verify_header(
            header, key_lookup=self.keys, expected_company="Acme Corporation",
            expected_node="NODE-01", max_age_seconds=60, now=1800000030,
        )
        self.assertEqual(result["node_id"], "NODE-01")

    def test_tampering_fails(self):
        header = create_header(
            company="Acme Corporation", node_id="NODE-01",
            solution_id="SOL-001", key_id="node-key-01",
            key=self.key, timestamp=1800000000, nonce="c" * 32,
        )
        altered = header.replace("Acme Corporation", "Other Corporation")
        with self.assertRaises(HeaderError):
            verify_header(altered, key_lookup=self.keys)

    def test_wrong_length_fails(self):
        with self.assertRaises(HeaderError):
            verify_header("AGATE", key_lookup=self.keys)

    def test_invalid_node_format_fails(self):
        with self.assertRaises(HeaderError):
            create_header(
                company="Acme Corporation", node_id="COMPUTER-1",
                solution_id="SOL-001", key_id="node-key-01", key=self.key,
            )


if __name__ == "__main__":
    unittest.main()
