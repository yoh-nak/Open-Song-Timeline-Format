<a id="offline-singing-preview--ostf-600"></a>
# Vista previa de síntesis vocal sin conexión · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/README.md)

[ɑ → s · i → y → ɛ](../../../../../../examples/sdk/singing/early-release.md#es) · [IPA 24/48 kHz](../../../../../../examples/sdk/singing/timed-ipa.md#es) · [120 → 80 → 150 BPM](../../../../../../examples/sdk/singing/tempo.md#es)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/README.md)



```sh
# From the repository root, with sdk/python/src on PYTHONPATH
python examples/sdk/singing/check.py
python examples/sdk/singing/preview.py preview-out
python examples/sdk/singing/preview.py solo-out --score examples/sdk/singing/voices.ostf --tracks lead
```

[Score](../../../../../../examples/sdk/singing/voices.ostf) · [CLI](../../../../../../examples/sdk/singing/preview.py) · [Checks](../../../../../../examples/sdk/singing/check.py) · [SDK](../../../../../../sdk/python/src/ostf_sdk/_singing.py)

```text
tick     0     960   1920  2880  3840  4800  5760  6720  7680
IPA      a     o     mi    so    la    la    mi    a
         ja    ja    en    en    zh    es    es    ja
upper    F4    A4    C5    Bb4   A4    G4    F4    F4
lead     D4    F4    A4    G4    F4    E4    D4    D4
lower    D3    F3    A3    G3    F3    E3    D3    D3
```

El diagrama muestra tres voces que cantan las mismas ocho sílabas. Seleccione una carpeta nueva y compare los cinco segundos de warm.wav y bright.wav. source.ostf conserva los bytes originales. voices.mid incluye eventos de letra en UTF-8. Consulte plan.json para ver los idiomas, las sustituciones y las pérdidas de conversión. MIDI omite los fonemas y el timbre.

Prototipo interno de Python. Seleccione pistas monofónicas con 1–256 eventos de tempo escalonado e indique el AFI de cada sílaba. Las sílabas no admitidas se sustituyen por ə. Quedan fuera la lectura por idioma, los tonos léxicos, la reproducción de expresiones y los cambios en vivo. Estas condiciones se aplican al modo de letra. Use --timed-ipa para eventos AFI explícitos y curvas de tono limitadas.

<a id="preview-limits"></a>
### Límites de la vista previa

Admite 1–8 pistas, ≤1 MiB, ≤60 s, notas MIDI enteras 36–84 y duraciones ≥25 ms. Cada alineación tiene una unidad de letra. Las notas siguientes de la misma alineación sostienen la vocal. Admite a i u e o ə ɯ ɑ y ɛ, precedidas opcionalmente por una de m n s h l p t k b d ɡ ɾ ɕ ç ɸ t͡ɕ t͡s. Se admite ɴ aislada y las lecturas ん o ン. Las consonantes son aproximadas. Sin fonética explícita se admiten kana vocálicos, símbolos vocálicos y un solo kana de ぱぴぷぺぽ, たちつてと, かきくけこ, ばびぶべぼ, だでど, がぎぐげご, らりるれろ, さしすせそ, はひふへほ, まみむめも, なにぬねの o su katakana. Las variantes ambiguas, los enlaces ausentes y los solapamientos generan errores. La síntesis usa sólo las duraciones y sílabas. Consulte el original para las demás propiedades. MIDI formato 1 requiere un solo compás compatible. Compruebe UTF-8 y los melismas en el editor receptor. La conversión de proyectos y las pruebas en editores externos quedan fuera del alcance.

Referencia de diseño [Filtrado de la fuente y del tracto vocal](https://www.fon.hum.uva.nl/praat/manual/Source-filter_synthesis_2__Filtering_a_source.html). Este ejemplo utiliza armónicos ponderados y resonancias sintéticas. No usa voces muestreadas ni pesos de modelos.
