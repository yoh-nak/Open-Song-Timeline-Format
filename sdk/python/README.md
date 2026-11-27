# OSTF SDK Python development package

**0.1.0.dev0 — authored bounded inspections and byte primitives, installation/build/test not run.**

This is Python's PEP 440 spelling of SDK development milestone **0.1.0-dev.0**. It is independent of the draft specification target 6.0.0. There is no native OSTF 6.0 parser in this package.

`src/ostf_sdk` contains `ByteSequence`, exact-byte SHA-256 identity, local diagnostics and bounded Core and OSTFP prefix inspection. Runtime dependencies are Python's standard library. See [the shared scope](../README.md) and [API reference](../API_REFERENCE.md).

The initial development target is Python 3.11+. The packaging backend is pinned to setuptools 77.0.3. This dependency and any environment compatibility remain unverified in this starter.

From the repository root, future source-level commands are:

```sh
python -m unittest discover -s sdk/python/tests -p "test_*.py"
python examples/sdk/byte_identity.py
```

The tests and example insert the local source directory explicitly, so running them does not require an editable install. Both reference the real source, not a stub or an installed package with a matching name.

For application integration, use a project virtual environment and an editable install:

```sh
python -m pip install -e sdk/python
```

No command above was executed for this delivery. There is no upload configuration, token, wheel, source distribution, or automatic PyPI publication workflow. The development package name has not been reserved on PyPI.

Byte capture accepts `bytes` / `bytearray` only, with an explicit size limit. Returned bytes are immutable. The caller prevents concurrent changes during bytearray capture; streaming and general memoryview/shared-memory exporters require separate future design.

License: MIT, with the complete text in `LICENSE`.

### Lite変換CLI

SDKを利用できる環境で、独立したLite 1.0.0とCore 5.4.0を相互変換できます。モジュール形式は python -m ostf_sdk.lite_cli です。

```text
ostf-lite expand song.lite.json song.ostf --report expand-report.json
ostf-lite collapse song.ostf recovered.lite.json --report collapse-report.json
```

出力とレポートは新規ファイルに保存します。構造上の逆変換拒否では、指定があれば拒否レポートだけを保存します。出力を保存した後にレポートの書き込みが失敗した場合、出力を保持し、終了コード1で失敗を通知します。上限は --max-input-bytes、--max-output-bytes、--max-events で指定できます。実行は未検証です。
