"""Kiểm tra hợp đồng dữ liệu phần B, chạy bằng unittest (không cần pytest)."""
import hashlib
import io
from contextlib import redirect_stdout
from pathlib import Path
import unittest

import pandas as pd
from pandas.testing import assert_frame_equal, assert_series_equal

from src import config, data, reshape


class SmallTableTests(unittest.TestCase):
    def setUp(self):
        # Giá trị theo tháng khác nhau để phát hiện đảo tháng hoặc đổi nhầm cột.
        self.raw = pd.DataFrame({
            "ID": [2, 1], "EDUCATION": [5, 4], "MARRIAGE": [0, 3],
            **{col: [i, -i] for i, col in enumerate(config.RAW_PAY_STATUS_COLS, 1)},
            **{col: [100 * i, -100 * i] for i, col in enumerate(config.RAW_BILL_COLS, 1)},
            **{col: [10 * i, 0] for i, col in enumerate(config.RAW_PAY_AMT_COLS, 1)},
        })

    def test_rename_and_recode_preserve_input(self):
        original = self.raw.copy(deep=True)
        renamed = data.rename_columns(self.raw)
        self.assertEqual(renamed["PAY_4"].tolist(), [6, -6])
        self.assertEqual(renamed["PAY_9"].tolist(), [1, -1])
        clean = data.recode_categories(renamed)
        self.assertEqual(clean.EDUCATION.tolist(), [0, 4])
        self.assertEqual(clean.MARRIAGE.tolist(), [0, 3])
        assert_frame_equal(original, self.raw)
        self.assertEqual(renamed.EDUCATION.tolist(), [5, 4])
        with self.assertRaises(ValueError):
            data.rename_columns(clean)

    def test_unmapped_codes_and_missing_file(self):
        bad = self.raw.copy()
        bad.loc[0, "EDUCATION"] = 99
        with self.assertRaisesRegex(ValueError, "EDUCATION"):
            data.recode_categories(bad)
        with self.assertRaises(ValueError):
            data.rename_columns(self.raw.drop(columns="PAY_0"))
        with self.assertRaises(FileNotFoundError):
            data.load_raw(Path(__file__).parent / "nonexistent.csv")

    def test_long_roundtrip_for_each_group(self):
        clean = data.rename_columns(self.raw)
        for cols in [config.PAY_STATUS_COLS, config.BILL_COLS, config.PAY_AMT_COLS]:
            with self.subTest(cols=cols):
                before = clean.copy(deep=True)
                long = reshape.add_month_order(reshape.to_long(clean, cols, "value"))
                self.assertEqual(len(long), 12)
                self.assertEqual(long.ID.tolist(), [1] * 6 + [2] * 6)
                self.assertEqual(long.month.tolist(), list(range(4, 10)) * 2)
                self.assertEqual(long.month_order.tolist(), list(range(1, 7)) * 2)
                expected = clean.set_index("ID")[cols].sort_index()
                actual = long.pivot(index="ID", columns="month", values="value")
                actual.columns = expected.columns
                assert_frame_equal(actual, expected)
                assert_frame_equal(clean, before)

    def test_bad_long_inputs(self):
        clean = data.rename_columns(self.raw)
        with self.assertRaises(ValueError):
            reshape.to_long(clean, config.BILL_COLS[:3], "value")
        with self.assertRaises(ValueError):
            reshape.to_long(clean, config.BILL_COLS, "month")
        with self.assertRaises(ValueError):
            reshape.to_long(pd.concat([clean, clean]), config.BILL_COLS, "value")
        long = reshape.to_long(clean, config.BILL_COLS, "value")
        with self.assertRaises(ValueError):
            reshape.add_month_order(pd.concat([long, long]))
        long.loc[0, "month"] = 10
        with self.assertRaises(ValueError):
            reshape.add_month_order(long)

    def test_log_counts(self):
        output = io.StringIO()
        with redirect_stdout(output):
            count = data.log_step(self.raw, self.raw.iloc[:1], "lọc")
        self.assertEqual(count, 1)
        self.assertIn("2 -> 1 (-1)", output.getvalue())


@unittest.skipUnless(config.RAW_FILE.is_file(), "Cần tải CSV theo README để kiểm tra dữ liệu thật")
class RealDatasetTests(unittest.TestCase):
    def test_real_data_invariants(self):
        digest_before = hashlib.sha256(config.RAW_FILE.read_bytes()).hexdigest()
        raw = data.load_raw()
        clean = data.load_clean()
        self.assertEqual(clean.shape, (30000, 25))
        self.assertEqual(clean.ID.nunique(), 30000)
        self.assertEqual(clean.isna().sum().sum(), 0)
        self.assertEqual(clean[config.TARGET].sum(), 6636)
        for col in raw.columns:
            if col not in {"EDUCATION", "MARRIAGE"}:
                assert_series_equal(raw[col], clean[config.RENAME_MAP.get(col, col)], check_names=False)
        self.assertTrue(clean.EDUCATION.isin([0, 1, 2, 3, 4]).all())
        self.assertTrue(clean.MARRIAGE.isin([0, 1, 2, 3]).all())
        for cols in [config.PAY_STATUS_COLS, config.BILL_COLS, config.PAY_AMT_COLS]:
            long = reshape.add_month_order(reshape.to_long(clean, cols, "value"))
            self.assertEqual(len(long), 180000)
            self.assertFalse(long.duplicated(["ID", "month"]).any())
            self.assertTrue(long.groupby("ID").size().eq(6).all())
            expected = clean.set_index("ID")[cols].sort_index()
            actual = long.pivot(index="ID", columns="month", values="value")
            actual.columns = expected.columns
            assert_frame_equal(actual, expected)
        self.assertEqual(hashlib.sha256(config.RAW_FILE.read_bytes()).hexdigest(), digest_before)


if __name__ == "__main__":
    unittest.main()
