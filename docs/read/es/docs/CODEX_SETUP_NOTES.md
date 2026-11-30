<a id="codex-setup-notes-and-sources"></a>
# Notas de configuración de Codex y fuentes

[![English](../../../images/nav/lang-en.svg)](../../en/docs/CODEX_SETUP_NOTES.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/CODEX_SETUP_NOTES.md) [![Español](../../../images/nav/lang-es.svg)](CODEX_SETUP_NOTES.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/CODEX_SETUP_NOTES.md)

Traducción de consulta asistida por máquina · para los requisitos normativos, consulta el original · [Original](../../../CODEX_SETUP_NOTES.md)



Este repositorio utiliza una raíz `AGENTS.md` para la orientación sostenible del proyecto y las tareas explícitas que promueven el primer trabajo y la recuperación. Las decisiones detalladas permanecen en las especificaciones y los documentos de desarrollo controlados por la versión. No instala un agente, selecciona un modelo, configura credenciales, habilita un plugin, altera una caja de arena o concede permisos externos.

Abre la carpeta local que contiene `AGENTS.md` y el uso `prompts/START_CODEX.ja.txt`. No se prescribe una etiqueta de botón de escritorio exacta porque las superficies son diferentes. El mismo folleto contiene todas las fuentes de formato de música basal necesarias para el trabajo inicial; las dependencias de SDK construidas son separadas y no están vinculadas.

<a id="primary-codex-guidance-consulted"></a>
## Guía del Código Primario Consultado

- [OpenAI — Las mejores prácticas](https://learn.chatgpt.com/guides/best-practices.md): utilizar instrucciones de repositorio duradero, contexto de tareas concreto, alcance y criterios de cumplimiento. Consultado a través del actual manual de documentación oficial en 2026-11-26.
- [OpenAI — Guía Md](https://learn.chatgpt.com/docs/agent-configuration/agents-md): referido por la guía de las mejores prácticas para las instrucciones de repositorios y una guía de directorios más específica.

Estas fuentes apoyan la elección de un archivo de instrucciones de repositorio; no establecen ninguna disponibilidad específica de cuenta, el diseño de pantalla actual o la autorización de GitHub. Las instrucciones de proyecto son las orientaciones originales de OSTF, no copias del manual OpenAI.

<a id="intentionally-absent-configuration"></a>
## Configuración ausente intencionalmente

No hay `.codex/config.toml` forzar un modelo, una política de ejecución o un establecimiento de confianza. Mantener las configuraciones personales/cliente en el entorno existente. Si una tarea posterior requiere una configuración del proyecto, añade la configuración más pequeña relevante bajo las instrucciones del usuario y los controles permitidos por el anfitrión.

No hay flujo de trabajo que realice automáticamente pruebas o publica paquetes en las cargas. El SDK incluye comandos y casos para uso posterior. La verificación actual sigue las instrucciones en la tarea de desarrollo activa y se registra separadamente de las expectativas autorizadas.
