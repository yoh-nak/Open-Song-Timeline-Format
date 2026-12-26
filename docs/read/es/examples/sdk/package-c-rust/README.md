<a id="rust-consumer-for-package-c-abi-1"></a>
# Consumo de óxido para el paquete C ABI 1

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/package-c-rust/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/package-c-rust/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/package-c-rust/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/package-c-rust/README.md)


Utilice un ejecutable de Rust compilado para inspeccionar el mismo OSTFP con Windows intercambiable x64 Paquete C DLLs. El límite DLL utiliza la convención de llamadas C, campos de ancho fijo y búferes de propiedad de los calladores. El programa valida el número ABI y las exportaciones requeridas, verifica el pin de archivo antes de abrir cualquier activo seleccionado por host, y luego devuelve el informe JSON de apertura revisada.

- **japonés**　En Windows x64, un ejecutable de Rust puede preflight OSTFP utilizando diferentes DLLs de paquete C compatibles. Compruebe el ABI y las exportaciones requeridas, a continuación, verifique el archivo revisado antes de abrirlo.
- **Español**　El mismo ejecutable Rust usa DLL compatibles con el paquete C en Windows x64. Comprueba la versión y los símbolos requeridos, y verifica el archivo antes de abrir los recursos liberados.
- **简体中文**　En Windows x64 el mismo ejecutable Rust puede cambiar DLLs de paquete C compatibles. Compruebe la versión y las exportaciones de ABI, a continuación, verifique el archivo antes de abrir los medios.

Las exportaciones necesarias `ostf_package_c_abi_version`, `ostf_package_check_archive_sha256_v1` y `ostf_package_preflight_reviewed_opening_v1`. Utilice un DLL paquete C de confianza con esas exportaciones, apoyado por la línea de referencia SDK 1.1.27. El desarrollo anterior construye que reportó ABI 1 puede carecer de una exportación y son rechazados. La caja de caucho ABI y el paquete C ABI tienen alcances de compatibilidad separados. See [SDK alcance](../../../../../../sdk/SCOPE.json) y [Paquete C reportajes](../../../sdk/API_REFERENCE.md#package-c-detailed-report).

<a id="build-and-replay-on-windows-x64"></a>
## Construir y reproducir en Windows x64

Desde este directorio, con Rust 1.85.1 para `x86_64-pc-windows-msvc` y una concha de desarrollador de Visual Studio x64:

```powershell
rustc --edition 2021 -D warnings main.rs -o package-c-rust.exe
cl /nologo /W4 /WX /LD wrong_abi.c /Fe:wrong_abi.dll
```

Uso `portable-linear-required-preset.ostfp` y `external-preset.bin` de la [SDK 1.1.27 aceptación ZIP](https://github.com/yoh-nak/Open-Song-Timeline-Format/releases/tag/sdk-v1.1.27). Oferta DLLs de dos paquetes separados C builds. See [Cómo construir el paquete C](../../../sdk/cpp/README.md).

```powershell
python check.py .\package-c-rust.exe portable-linear-required-preset.ostfp external-preset.bin baseline\ostf_package_c.dll updated\ostf_package_c.dll --wrong-abi .\wrong_abi.dll
```

La prueba mantiene fijos los bytes ejecutables. Cada DLL debe bloquear la lectura cuando el preset está desaparecido, reportar el preset verificado después de que se suministra, y rechazar un pin de archivo de establo antes de intentar abrir un activo. La prueba de sólo versión DLL debe ser rechazado antes de la búsqueda de símbolo v1.

Para utilizar el ejemplo independientemente:

```powershell
$archive = 'portable-linear-required-preset.ostfp'
$pin = (Get-FileHash -Algorithm SHA256 -LiteralPath $archive).Hash.ToLowerInvariant()
.\package-c-rust.exe baseline\ostf_package_c.dll $archive $pin required-preset external-preset.bin
```

En un host, utilice el hash del archivo revisado para detectar cambios. Un código de salida de cero significa que el informe JSON fue entregado. Revise el estado de cada operación antes de tomar acción.
