<a id="rust-built-score-reader-shared-library"></a>
# Biblioteca compartida del lector de partituras

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/rust/score-c-abi/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/rust/score-c-abi/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/rust/score-c-abi/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/rust/score-c-abi/README.md)


El estable C ABI v1 expone una operación del lector existente de Rust. Lee el título UTF-8 de una puntuación fija, independiente Core 5.4.0 o 6.0.0. El cliente Rust se compila una vez por su plataforma de acogida y puede cargar la biblioteca compartida del compilador en esa plataforma. Utilice una biblioteca de confianza de un camino explícito.

- **japonés**　Este ejemplo lee el título de una partitura independiente de Core a través de un DLL Rust. Sumérgete en una construcción con el mismo C ABI sin reconstruir el callador Rust.
- **Español**　Este ejemplo lee el título de una partitura Core mediante una DLL escrita en Rust. El mismo ejecutable puede cargar otra compilación que mantenga la ABI de C.
- **简体中文**　El DLL Rust lee un título independiente de Core. El mismo ejecutable carga otra construcción con el mismo C ABI.

El [Cabecera de C](../../../../../../sdk/rust/score-c-abi/ostf_rust_score.h) define dos exportaciones, la consulta ABI y la consulta de títulos. El callador posee los búferes de entrada y salida. Consultar el byte UTF-8 cuenta primero, luego volver a entrar con los mismos bytes de puntuación y espacio para todo el título. El recuento excluye un rescindiente NUL. En cuanto a la capacidad insuficiente, la función informa del tamaño necesario y preserva la producción. Otros errores preservan ambas ranuras de salida. La consulta de títulos aplica la inspección básica fijada del SDK.

[Compilador de óxido ABI y contrato separado del paquete C](../README.md#package-c-binary-boundary) · [Referencia de Rust](https://doc.rust-lang.org/reference/items/functions.html#extern-function-qualifier)

<a id="c-abi-compatibility"></a>
## Compatibilidad con C ABI

Las dos exportaciones públicas conservan sus firmas de C, códigos de estado y reglas de amortiguación de propiedad de los calladores. Un cambio incompatible requiere un punto de entrada versionado por separado. Cargue una biblioteca construida para el mismo sistema operativo y arquitectura. La aplicación se basa en la fuente.

El [cliente independiente C11](../../../../../../sdk/rust/score-c-abi/check_c.c) compila contra el encabezado público. Comproba el mismo productor congelado y ambos actuales Rust construye en Windows x64 / Linux x64 / macOS arm64. Verifica el título UTF-8, requerido porte conteo, tocado corto búfer y límite de tamaño de entrada. [Los resultados](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51249918900)

<a id="verify-across-rust-compiler-versions"></a>
## Verificar en versiones de compilador Rust

Instalar las cadenas de herramientas fijas, recuperar la revisión de Git congelada si es necesario, y ejecutar la misma prueba utilizada por el CI. En Windows utilice una cáscara de desarrollador de Visual Studio x64. En Linux y macOS ejecutan el comando Python con `python3` si es necesario.

```powershell
rustup toolchain install 1.85.1 1.86.0 --profile minimal
git fetch --no-tags --depth=1 origin 11bd67873dc2fbc58b01d54c3776bc4e1b19049c
python -B -X utf8 check_toolchains.py
```

La prueba construye tanto el cliente como la biblioteca compartida con cada compilador, luego ejecuta cada cliente contra ambas bibliotecas. También reconstruye al cliente fijo y la biblioteca de comprometer `11bd67873` usando Rust 1.85.1. El ejecutable fijo replays ambas corrientes construye con sus bytes mantenido constante, y el actual Rust 1.86.0 cliente lee a través de la biblioteca fija. El corredor utiliza DLLs en Windows, `.so` bibliotecas en Linux y `.dylib` bibliotecas en macOS. Direct `.rlib` la reutilización se comprueba por separado y se espera que produzca `E0514` en ambas direcciones. [GitHub Actions workflow](../../../../../../.github/workflows/rust-score-c-abi.yml)

**japonés**　Compruebe el mismo examen para hacer el cliente y DLL en Rust 1.85.1 y 1.86.0.Rust `.rlib` Si desea utilizar una versión compiladora diferente, en ambas direcciones `E0514` Regresa.

<a id="build-and-verify-with-one-compiler-on-windows"></a>
## Construir y verificar con un compilador en Windows

En una concha de desarrollador Visual Studio x64 con Rust 1.85.1, ejecute estos comandos de este directorio:

```powershell
rustc --edition 2021 --crate-name ostf_sdk_development --crate-type rlib ../src/lib.rs -o libostf_sdk_development.rlib
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib lib.rs -o baseline.dll
rustc --edition 2021 --crate-name ostf_rust_score --crate-type cdylib --extern ostf_sdk_development=libostf_sdk_development.rlib -C opt-level=2 lib.rs -o update.dll
rustc --edition 2021 check.rs -o check.exe
[IO.File]::WriteAllBytes((Join-Path $PWD 'title.txt'), [Text.Encoding]::UTF8.GetBytes('A path into the chorus'))
.\check.exe ../../../examples/6.0/a-path-into-the-chorus.ostf title.txt baseline.dll update.dll
```

La prueba compara el título completo, un búfer corto, entrada malformada, el límite de byte y búferes superpuestos. Ambas construcciones utilizan la misma versión compiladora con diferentes niveles de optimización. Este cheque de un solo compilador complementa la matriz de dos toolchainas. El manual comandos arriba de destino Windows x64. El [flujo de trabajo del CI de dos componentes](../../../../../../.github/workflows/rust-score-c-abi.yml) cubre las plataformas anfitrionas de forma independiente. La repetición de revisiones fijas pasó en Windows x64, Linux x64 y macOS arm64. [Resultados anfitriones](https://github.com/yoh-nak/Open-Song-Timeline-Format/actions/runs/51233668367)
