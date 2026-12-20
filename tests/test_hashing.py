import hashlib
import tempfile
import unittest
from pathlib import Path

from src.hashsigncheck import HASH_ALGORITHMS, HashSignCheckError, calculate_hashes, format_bytes


class HashCalculationTests(unittest.TestCase):
    def test_calculates_all_expected_hashes(self):
        content = b"HashSignCheck test payload\n"
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.bin"
            path.write_bytes(content)
            results = calculate_hashes(path)
        self.assertEqual(set(results), set(HASH_ALGORITHMS))
        for label, hashlib_name in HASH_ALGORITHMS.items():
            self.assertEqual(results[label], hashlib.new(hashlib_name, content).hexdigest())

    def test_empty_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty.bin"
            path.write_bytes(b"")
            results = calculate_hashes(path)
        self.assertEqual(results["SHA-256"], hashlib.sha256(b"").hexdigest())

    def test_selected_algorithms(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "selected.bin"
            path.write_bytes(b"only sha256 and blake2")
            results = calculate_hashes(path, ["SHA-256", "BLAKE2b"])
        self.assertEqual(set(results), {"SHA-256", "BLAKE2b"})

    def test_progress_reaches_total(self):
        seen = []
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "progress.bin"
            path.write_bytes(b"x" * 12345)
            calculate_hashes(path, ["SHA-256"], lambda current, total: seen.append((current, total)))
        self.assertEqual(seen[-1], (12345, 12345))

    def test_rejects_empty_algorithm_list(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "sample.bin"
            path.write_bytes(b"x")
            with self.assertRaises(HashSignCheckError):
                calculate_hashes(path, [])

    def test_format_bytes(self):
        self.assertEqual(format_bytes(0), "0 B")
        self.assertEqual(format_bytes(1024), "1.00 KB")


if __name__ == "__main__":
    unittest.main()
