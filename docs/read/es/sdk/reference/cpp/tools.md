<a id="c--preview--discover-tools-and-propose-edits"></a>
# C++ · preliminar · Descubrir herramientas y proponer ediciones

[![English](../../../../../images/nav/lang-en.svg)](../../../../en/sdk/reference/cpp/tools.md) [![日本語](../../../../../images/nav/lang-ja.svg)](../../../../ja/sdk/reference/cpp/tools.md) [![Español](../../../../../images/nav/lang-es.svg)](tools.md) [![简体中文](../../../../../images/nav/lang-zh.svg)](../../../../zh/sdk/reference/cpp/tools.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../../../../sdk/reference/cpp/tools.md)



Descubrir herramientas y proponer ediciones

[Índice del lenguaje](README.md)

| API | Cuándo usarla | Qué se obtiene |
|---|---|---|
| [discovery_iid](#discovery_iid) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [DiscoveryStage](#discoverystage) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [INoteSplitProposal](#inotesplitproposal) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [IScaleProposal](#iscaleproposal) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [IToolDiscovery](#itooldiscovery) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [IToolProposal](#itoolproposal) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [IVelocityProposal](#ivelocityproposal) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [max_description_bytes](#max_description_bytes) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [note_split_proposal_iid](#note_split_proposal_iid) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [readNoteSplitProposal](#readnotesplitproposal) | Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas. | Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque. |
| [readScaleProposal](#readscaleproposal) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [readToolDescription](#readtooldescription) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |
| [readToolProposal](#readtoolproposal) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [readVelocityProposal](#readvelocityproposal) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [scale_proposal_iid](#scale_proposal_iid) | Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes. | Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión. |
| [tool_proposal_iid](#tool_proposal_iid) | Solicita propuestas de edición a herramientas distintas con el mismo contrato. | Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta. |
| [velocity_proposal_iid](#velocity_proposal_iid) | Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas. | Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar. |
| [writeToolDescription](#writetooldescription) | Descubre una herramienta OSTF mediante su identificador público de interfaz. | Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento. |

## discovery_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#discovery_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#discovery_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#discovery_iid)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::TUID discovery_iid = INLINE_UID(0x20FDA269, 0x4A5644E5, 0x97495EF6, 0x91965433)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L13)

## DiscoveryStage

[EN](../../../../en/sdk/reference/cpp/tools.md#discoverystage) · [JA](../../../../ja/sdk/reference/cpp/tools.md#discoverystage) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#discoverystage)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
enum class DiscoveryStage
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `queryInterface` | — |
| `descriptionSize` | — |
| `descriptionCopy` | — |

**Usado por** [readToolDescription](tools.md#readtooldescription)

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L132)

## INoteSplitProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#inotesplitproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#inotesplitproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#inotesplitproposal)

**Cuándo usarla**　Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas.

**Qué se obtiene**　Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class INoteSplitProposal : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getNoteSplitProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | Dividir la nota seleccionada en qué punto y obtener una sugerencia de plugin. Solicitud de control con intervalos de nota seleccionados en los marcadores de puntuación. |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L49)

## IScaleProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#iscaleproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#iscaleproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#iscaleproposal)

**Cuándo usarla**　Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes.

**Qué se obtiene**　Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class IScaleProposal : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getScaleProposal( const char* context, Steinberg::uint32 contextSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | Obtenga la adición de escala propuesta por el plugin a la zona harmony. Solicitud de control. El alojamiento proporciona un contexto de armonía limitado. |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L41) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing)

## IToolDiscovery

[EN](../../../../en/sdk/reference/cpp/tools.md#itooldiscovery) · [JA](../../../../ja/sdk/reference/cpp/tools.md#itooldiscovery) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#itooldiscovery)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class IToolDiscovery : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getToolDescription( char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* written_or_required) = 0` | Se deciden las funciones y versiones correspondientes que la herramienta publica para leer y ver en el host. La llamada de control. Un buffer cero con capacidad cero requiere el tamaño. La herramienta informa la longitud de byte sin un terminador en escrito_o_required. |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L25) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft)

## IToolProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#itoolproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#itoolproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#itoolproposal)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class IToolProposal : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getProposal( const char* request, Steinberg::uint32 requestSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | El proyecto de redacción de las operaciones acordadas se recibe y se entrega al examen del anfitrión. Transporte de control dividido. El adaptador valida la solicitud JSON. |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L57)

## IVelocityProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#ivelocityproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#ivelocityproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#ivelocityproposal)

**Cuándo usarla**　Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas.

**Qué se obtiene**　Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
class IVelocityProposal : public Steinberg::FUnknown
~~~

**Miembros públicos**

| Declaración | Descripción |
|---|---|
| `virtual Steinberg::tresult PLUGIN_API getVelocityProposal( const char* selection, Steinberg::uint32 selectionSize, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) = 0` | En cuanto a las respuestas de la nota seleccionada, obtendrá los cambios propuestos por el plugin. Control-trade, una solicitud pura. Repita la entrada idéntica para el tamaño y la copia. |

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L33)

## max_description_bytes

[EN](../../../../en/sdk/reference/cpp/tools.md#max_description_bytes) · [JA](../../../../ja/sdk/reference/cpp/tools.md#max_description_bytes) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#max_description_bytes)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::uint32 max_description_bytes = 65536
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L23)

## note_split_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#note_split_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#note_split_proposal_iid)

**Cuándo usarla**　Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas.

**Qué se obtiene**　Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::TUID note_split_proposal_iid = INLINE_UID(0xC05C4ED0, 0x50BE4BC6, 0x88BBB72A, 0x6FE8DAD0)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L19)

## readNoteSplitProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readnotesplitproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readnotesplitproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readnotesplitproposal)

**Cuándo usarla**　Solicita a una herramienta VST3 una subdivisión de las notas seleccionadas.

**Qué se obtiene**　Envía la solicitud de división y recibe en el anfitrión los intervalos propuestos para cada ataque.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline Steinberg::tresult readNoteSplitProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**Devuelve** `Steinberg::tresult`

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L113) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L281)

## readScaleProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readscaleproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readscaleproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readscaleproposal)

**Cuándo usarla**　Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes.

**Qué se obtiene**　Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline Steinberg::tresult readScaleProposal(Steinberg::FUnknown& component, std::string_view context, std::string& proposal)
~~~

**Devuelve** `Steinberg::tresult`

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L107) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L275)

## readToolDescription

[EN](../../../../en/sdk/reference/cpp/tools.md#readtooldescription) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readtooldescription) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readtooldescription)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Leer la descripción de la descubrimiento de un componente. El llamador sigue validando la declaración JSON.

~~~cpp
inline Steinberg::tresult readToolDescription(Steinberg::FUnknown& component, std::string& description, DiscoveryStage* stage = nullptr)
~~~

**Devuelve** `Steinberg::tresult`

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L135) · [Contrato de la operación](../../API_REFERENCE.md#optional-ostf-tools-discovery-draft) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L86)

## readToolProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readtoolproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readtoolproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readtoolproposal)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline Steinberg::tresult readToolProposal(Steinberg::FUnknown& component, std::string_view request, std::string& proposal)
~~~

**Devuelve** `Steinberg::tresult`

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L95) · [Contrato de la operación](../../API_REFERENCE.md#共通のツール提案要求) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/tools_project_sync_vst3.cpp#L200)

## readVelocityProposal

[EN](../../../../en/sdk/reference/cpp/tools.md#readvelocityproposal) · [JA](../../../../ja/sdk/reference/cpp/tools.md#readvelocityproposal) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#readvelocityproposal)

**Cuándo usarla**　Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas.

**Qué se obtiene**　Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline Steinberg::tresult readVelocityProposal(Steinberg::FUnknown& component, std::string_view selection, std::string& proposal)
~~~

**Devuelve** `Steinberg::tresult`

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L101) · [Contrato de la operación](../../API_REFERENCE.md#note-split-editing) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/tools_vst3_loader_win.cpp#L296)

## scale_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#scale_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#scale_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#scale_proposal_iid)

**Cuándo usarla**　Solicita a una herramienta VST3 una escala que encaje con la progresión de acordes.

**Qué se obtiene**　Recibe una propuesta de escala para el intervalo armónico aportado por el anfitrión.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::TUID scale_proposal_iid = INLINE_UID(0xB0C2B047, 0x58984963, 0xB3F84338, 0xBD236222)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L17)

## tool_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#tool_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#tool_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#tool_proposal_iid)

**Cuándo usarla**　Solicita propuestas de edición a herramientas distintas con el mismo contrato.

**Qué se obtiene**　Envía la operación y el destino acordados a una herramienta compatible. El anfitrión confirma la propuesta que acepta.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::TUID tool_proposal_iid = INLINE_UID(0x3F0C1B63, 0x0C314662, 0x8D38F14A, 0xFC3E2453)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L21)

## velocity_proposal_iid

[EN](../../../../en/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [JA](../../../../ja/sdk/reference/cpp/tools.md#velocity_proposal_iid) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#velocity_proposal_iid)

**Cuándo usarla**　Solicita a una herramienta VST3 que ajuste las velocidades de las notas seleccionadas.

**Qué se obtiene**　Recibe las velocidades propuestas para que el anfitrión las revise antes de guardar.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

~~~cpp
inline constexpr Steinberg::TUID velocity_proposal_iid = INLINE_UID(0x78219BE3, 0xBD454255, 0x8BA1A3C4, 0x39356FC8)
~~~

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L15)

## writeToolDescription

[EN](../../../../en/sdk/reference/cpp/tools.md#writetooldescription) · [JA](../../../../ja/sdk/reference/cpp/tools.md#writetooldescription) · [ZH](../../../../zh/sdk/reference/cpp/tools.md#writetooldescription)

**Cuándo usarla**　Descubre una herramienta OSTF mediante su identificador público de interfaz.

**Qué se obtiene**　Intercambia el descriptor de capacidades, comprueba su tamaño y contenido y consulta las operaciones que declara el complemento.

**Área de OSTF**　[herramientas OSTF](../../../../../OVERVIEW.es.md#tools)

Serve una declaración UTF-8 estable preparada por el plug-in.

~~~cpp
inline Steinberg::tresult writeToolDescription(std::string_view declaration, char* buffer, Steinberg::uint32 capacity, Steinberg::uint32* size) noexcept
~~~

**Devuelve** `Steinberg::tresult`

[Declaración](../../../../../../sdk/cpp/include/ostf/tools_vst3_draft.hpp#L120) · [Ejemplo de uso](../../../../../../sdk/cpp/tests/tools_vst3_discovery.cpp#L66)
