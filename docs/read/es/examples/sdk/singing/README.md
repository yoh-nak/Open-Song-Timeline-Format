<a id="offline-singing-preview--ostf-600"></a>
# Vista previa de síntesis vocal sin conexión · OSTF 6.0.0

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/examples/sdk/singing/README.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/examples/sdk/singing/README.md) [![Español](../../../../../images/nav/lang-es.svg)](README.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/examples/sdk/singing/README.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../examples/sdk/singing/README.md)


[Intercambio experimental · Intercambio experimental ·](../note-exchange.md)

[‹ → mi · i → no](nasal-links.md) · [ɑ → y · +2 dB](join-level.md) · [RMS · 0 / 0.5 / 1](vowel-level.md) · [japonés](vowel-level.md#ja) · [Español](vowel-level.md#es) · [简体中文](vowel-level.md#zh)

[25–70 ms · PCM](short-tail.md) · [japonés](short-tail.md#ja) · [Español](short-tail.md#es) · [简体中文](short-tail.md#zh)

[CV · 25 ms](short-cv.md) · [japonés](short-cv.md#ja) · [Español](short-cv.md#es) · [简体中文](short-cv.md#zh)

[i → y → ★ · 25 ms](short-links.md) · [japonés](short-links.md#ja) · [Español](short-links.md#es) · [简体中文](short-links.md#zh)

[ɯ → ɑ · cents](curve-links.md) · [japonés](curve-links.md#ja) · [Español](curve-links.md#es) · [简体中文](curve-links.md#zh)

[ɑ → s · i → y → ɛ](early-release.md) · [japonés](early-release.md#ja) · [Español](early-release.md#es) · [简体中文](early-release.md#zh)

[IPA 24/48 kHz](timed-ipa.md) · [japonés](timed-ipa.md#ja) · [Español](timed-ipa.md#es) · [简体中文](timed-ipa.md#zh)

[120 → 80 → 150 BPM](tempo.md) · [japonés](tempo.md#ja) · [Español](tempo.md#es) · [简体中文](tempo.md#zh)

[a → o](vowel-links.md) · [japonés](vowel-links.md#ja) · [Español](vowel-links.md#es) · [简体中文](vowel-links.md#zh)

[p/b/m](nasal-context.md) · [IPA ɴ](nasal.md) · [japonés](nasal.md#ja) · [Español](nasal.md#es) · [简体中文](nasal.md#zh)

[IPA t͡ɕ t͡s](affricates.md) · [japonés](affricates.md#ja) · [Español](affricates.md#es) · [简体中文](affricates.md#zh)

[IPA ɕ ç ɸ](friction.md) · [japonés](friction.md#ja) · [Español](friction.md#es) · [简体中文](friction.md#zh)

[IPA ɾ](tap.md) · [japonés](tap.md#ja) · [Español](tap.md#es) · [简体中文](tap.md#zh)

[Incremental vista previa](refresh.md) · [japonés](refresh.md#ja) · [Español](refresh.md#es) · [简体中文](refresh.md#zh)

[Ventana PCM](window.md) · [japonés](window.md#ja) · [Español](window.md#es) · [简体中文](window.md#zh)

[/b d де / · --independientes ataques](voiced.md) · [japonés](voiced.md#ja) · [Español](voiced.md#es) · [简体中文](voiced.md#zh)

[/p t k/](stops.md) · [japonés](stops.md#ja) · [Español](stops.md#es) · [简体中文](stops.md#zh)

[/m n l/](sonorants.md) · [japonés](sonorants.md#ja) · [Español](sonorants.md#es) · [简体中文](sonorants.md#zh)

[Liberación de respiración](breath.md) · [japonés](breath.md#ja) · [Español](breath.md#es) · [简体中文](breath.md#zh)

[Dinámica de Phrase](dynamics.md) · [japonés](dynamics.md#ja) · [Español](dynamics.md#es) · [简体中文](dynamics.md#zh)

[Vibrato](vibrato.md) · [japonés](vibrato.md#ja) · [Español](vibrato.md#es) · [简体中文](vibrato.md#zh)

[Legato](legato.md) · [japonés](legato.md#ja) · [Español](legato.md#es) · [简体中文](legato.md#zh)

[/s/ · /h/](air.md) · [japonés](air.md#ja) · [Español](air.md#es) · [简体中文](air.md#zh)

[SMF 1 ↔ OSTF B. 6.0.0](import-smf.md) · [japonés](import-smf.md#ja) · [Español](import-smf.md#es) · [简体中文](import-smf.md#zh)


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
