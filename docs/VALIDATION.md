# Linux validation — 2026-12-28

- Python 3.12.16, pyqlib 0.9.7, pandas 2.3.3, NumPy 2.5.5.
- Original research reference: AShare_Multifactor_Research commit `2bd0e5b67e594250215a71e6601f6d05bd92fb19`.
- Quant_Data Linux tree: remote commit `6b20042273e5ef680003926c240559cdbd9cd697`.
- Six automated tests cover the Alpha158 catalog, ordered split and label purge, pairwise IC/RankIC and redundancy selection, Quant_Data config translation, and actual Qlib evaluation on synthetic native binaries (no VWAP).
- Independent cross-repository smoke: created 12 synthetic A-share OHLCV Parquet files (140 sessions, 1,680 rows); converted them using Quant_Data's actual QFQ `convert_source` API, then used its `qlib_config_exporter.build_parameters` against a temporary DuckDB trading calendar. The resulting real Qlib binaries and config were read by the installed `quant-factor mine` CLI. With the 5-day candidate window, 163 total requested factors, 162 available, VWAP0 explicitly excluded, five train-selected factors, and seven research artifacts plus the manifest produced.
- The test exercises data format, date splits, and research calculations only. Synthetic data cannot establish investment usefulness. No production A-share market artifact was available to validate real-world IC or model performance.

Reproduce the unit and native Qlib provider integration:

```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest -q
```
