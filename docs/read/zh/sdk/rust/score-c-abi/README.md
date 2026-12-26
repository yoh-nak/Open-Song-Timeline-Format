<a id="rust-built-score-reader-shared-library"></a>
# 共享图书库所建的破损分数阅读器

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/rust/score-c-abi/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/rust/score-c-abi/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/sdk/rust/score-c-abi/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../sdk/rust/score-c-abi/README.md)


稳定的 C ABI v1▁从现有的 Rust 读取器中暴露出一个操作. ▁它读取一个有界限,独立的Core 5.4.0 或 6.0.0 分数的 UTF-8 标题. Rust客户端为主机平台编译一次,可以在该平台上加载任一编译器共享的库. 使用来自明确路径的可信任的库 。

- **日本语**　▁这个例子通过一个 Rust DLL 读取一个独立的核心分数的标题. 换入一个建筑 与同样的C ABI▁不重建 Rust呼叫器。
- **Español**　Este ejemplo lee el▁título de una partitura Core minote una DLL escrita en Rust.▁中国植物物种信息数据库. (原始内容存档于2013-10-12). El▁mismo ejecutable puede cargar otra compilación que▁mantenga la ABI de C.
- **简体中文**　Rust DLL读取了一个独立的"核心"标题. 同样的可执行文件加载另一个带有同一种 C ABI 的建筑.

 [C 头文件](../../../../../../sdk/rust/score-c-abi/ostf_rust_score.h) 定义两个导出,即ABI查询和标题查询。 呼叫者拥有输入和输出缓冲器. ▁先查询UTF-8字节数,再用同分数字节和空间来重试整个标题. 计数排除了 NUL 终止符 。 ▁在能力不足的情况下,该职能报告所需规模并保留产出。 ▁其他错误保留了两个输出槽. 标题查询应用了 SDK 现有的受限核心检查 。

[Rust 编译器 ABI 和单独的套件 C 合同](../README.md#package-c-binary-boundary) · [粗线引用](https://doc.rust-lang.org/reference/items/functions.html#extern-function-qualifier)

<a id="c-abi-compatibility"></a>
## C ABI 兼容性

这两家公共出口公司保留其C签名,地位代码和呼叫者拥有的缓冲规则. ▁一个不相容的更改需要一个单独的版本的切入点. 装入为同一操作系统和架构所建的库. 实施工作是从源头构建的。

 [独立的 C11 客户端](../../../../../../sdk/rust/score-c-abi/check_c.c) 编译针对公共标题. ▁它检查同一个被冷冻的生产商,并且两个目前的Rust都以Windows x64 / Linux x64 相接而来. . . MacOS arm64. ▁它验证UTF-8标题,需要字节计数,未触及的短缓冲和输入大小限制. [⁇  结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51249918900)

<a id="verify-across-rust-compiler-versions"></a>
## 校验整个 Rust 编译器版本

安装被绑定的工具链, 必要时取回被冻结的 Git 修订版, 并运行 CI 使用的相同的测试 。 ▁在Windows上使用Visual Studio x64开发者外壳. ▁在 Linux 和 macOS 上运行 Python 命令 `python3` ▁如果需要的话。

```powershell
rustup toolchain install 1.85.1 1.86.0 --profile minimal
git fetch --no-tags --depth=1 origin 11bd67873dc2fbc58b01d54c3776bc4e1b19049c
python -B -X utf8 check_toolchains.py
```

测试同时构建客户端和与每个编译器共享的库,再将每个客户端对准两个库运行. 还可以重建固定客户端和图书馆 `11bd67873` 使用 Rust 1.85.1 (俄语). 被固定的可执行性重放既能以它的字节保持常数来进行当前构造,又能通过被固定的库来读取当前 Rust 1.86.0 客户端. 跑者在Windows上使用DLLs, `.so` Linux 上的图书馆和 `.dylib` ▁关于macOS的图书馆. 直接 `.rlib` ▁对再利用进行单独检查,预计能生产 `E0514` ▁两个方向。 [GitHub 动作工作流程](../../../../../../.github/workflows/rust-score-c-abi.yml)

**日本语**　▁请检查access-date=中的日期值 (帮助) Rust 1.85.1和1.86.0中的客户端和DLL. `.rlib` ▁如果您想要使用不同的编译器版本, 双向 `E0514` 返回时。

<a id="build-and-verify-with-one-compiler-on-windows"></a>
## ▁在Windows上用一个编译器构建和校验

▁在Visual Studio x64 开发者外壳中, Rust 1.85.1,▁从此目录中运行这些命令 :

```powershell
rustc --edition 2021 --crate-name ostf_sdk_development --crate-type rlib ../src/lib.rs -o libostf_sdk_development.rlib
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib lib.rs -o baseline.dll
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib -C opt-level=2 lib.rs -o update.dll
rustc --edition 2021 check.rs -o check.exe
[IO.File]::WriteAllBytes((Join-Path $PWD 'title.txt'), [Text.Encoding]::UTF8.GetBytes('A path into the chorus'))
.\check.exe ../../../examples/6.0/a-path-into-the-chorus.ostf title.txt baseline.dll update.dll
```

测试比较了完整的标题,一个短的缓冲,错误的输入,字节限制和相重叠的缓冲. 两者都使用同一编译器版本,具有不同的优化级别. ▁这种单编译器检查补充了双工具链矩阵. 手动命令高于目标Windows x64. 密码 [双编译 CI 工作流程](../../../../../../.github/workflows/rust-score-c-abi.yml) 独立覆盖主机平台. 固定的改版重放通过Windows x64,Linux x64和macOS arm64. [主办结果](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51233668367)
