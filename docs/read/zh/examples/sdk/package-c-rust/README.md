<a id="rust-consumer-for-package-c-abi-1"></a>
# C ABI 1套装的粗口消费者

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/package-c-rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/package-c-rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](../../../../es/examples/sdk/package-c-rust/README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](README.md)

本阅读版含机器翻译，规范性措辞请以原文为准 · [原文](../../../../../../examples/sdk/package-c-rust/README.md)


使用一个已编译的 Rust▁可执行文件来检查相同的 OSTFP , 并带有可互换的 Windows x64 Package C DLLs. DLL边界使用C调用会话,固定宽度场和调用者拥有的缓冲. 程序验证了ABI的编号和需要的导出,在打开任何主机所选资产之前检查了存档的标针,然后返回被审查的打开的JSON报告.

- **日本语**　▁在Windows x64上,一个Rust可执行文件可以使用不同的相容软件包C DLLs进行飞行前OSTFP. 检查ABI并需要出口,然后在打开前核实已审查的档案.
- **Español**　El▁mismo ejecutable Rust usa DLL 兼容 C 软件包 en Windows x64. e. 使用下列设备: (a) 电子设备; (b) 设备; (c) 软件; (d) 软件。)
- **简体中文**　▁在Windows x64上,同样的Rust可执行文件可以互换相容的包 C DLLs. ▁请检查ABI版本和导出,然后在打开媒体前验证存档.

所需出口为: `ostf_package_c_abi_version`, `ostf_package_check_archive_sha256_v1` 和 `ostf_package_preflight_reviewed_opening_v1`. ▁在SDK 1.1.27基线的支持下,使用可信任的C套件DLL。 早期的发展结构表明,所报告的ABI 1可能缺乏出口,并被拒绝。 Rust Contractor ABI和套件 C ABI有单独的相容范围. ▁见 [SDK 范围](../../../../../../sdk/SCOPE.json) 和 [软件包 C 报告字段](../../../sdk/API_REFERENCE.md#package-c-detailed-report).

<a id="build-and-replay-on-windows-x64"></a>
## ▁在 Windows x64 上构建和重放

▁从这个目录中,有 Rust 1.85.1 表示 `x86_64-pc-windows-msvc` 和一个 Visual Studio x64 开发者外壳 :

```powershell
rustc --edition 2021 -D warnings main.rs -o package-c-rust.exe
cl /nologo /W4 /WX /LD wrong_abi.c /Fe:wrong_abi.dll
```

用途 `portable-linear-required-preset.ostfp` 和 `external-preset.bin` ▁从 [SDK 1.1.27 接受ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27). 供应 DLLs ▁从两个单独的软件包 C 构建. ▁见 [如何构建软件包 C](../../../sdk/cpp/README.md).

```powershell
python check.py .\package-c-rust.exe portable-linear-required-preset.ostfp external-preset.bin baseline\ostf_package_c.dll updated\ostf_package_c.dll --wrong-abi .\wrong_abi.dll
```

测试使可执行字节保持固定. ▁每个 DLL▁在预设缺失时必须屏蔽读取,在提供后报告已核实的预设,并在尝试打开资产前拒绝一个已分解的存档针. 仅在版本的测试 DLL▁在 v1 符号查看前必须被拒绝 。

独立使用这个例子:

```powershell
$archive = 'portable-linear-required-preset.ostfp'
$pin = (Get-FileHash -Algorithm SHA256 -LiteralPath $archive).Hash.ToLowerInvariant()
.\package-c-rust.exe baseline\ostf_package_c.dll $archive $pin required-preset external-preset.bin
```

▁在主机中,使用被审查存档的散列来检测变化. 0的退出代码表示JSON报告已经交付. ▁在行动前先检查一下每个行动的状况.
