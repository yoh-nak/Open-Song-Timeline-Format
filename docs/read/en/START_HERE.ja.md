<a id="ostf-60をcodexで開始する手順"></a>
# Getting started with OSTF development

[![English](../../images/nav/lang-en.svg)](START_HERE.ja.md) [![日本語](../../images/nav/lang-ja.svg)](../ja/START_HERE.ja.md) [![Español](../../images/nav/lang-es.svg)](../es/START_HERE.ja.md) [![简体中文](../../images/nav/lang-zh.svg)](../zh/START_HERE.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../START_HERE.ja.md)



This repository. `develop` Develop the 6.0 standard and SDK. Who to read for the first time[The standard text.](spec/6.0/SPECIFICATION.md)、[Imaging the SDK image.](../../guides/en/start.md)and[I used the development practice.](../../guides/en/build.md)、[SDK feature catalog](../../../sdk/features/README.md)Please open it. The following are the steps to implement the initial starter.

<a id="1-zipを展開する"></a>
## 1 . Develop the ZIP.

Windows Explorer, I got it. `OSTF6_Codex_Starter_0.1.0.zip` It’s going to “all develop”.

After the development,`AGENTS.md`、`README.md`、`START_HERE.ja.md`、`sdk`、`spec` It is directly inside. **OSTF6_Codex_Starter** Please set the folder for development. within. `baseline` Do not target the virtual folder that ZIP has opened.

The application is developed in a different folder.

<a id="2-codexの作業対象にする"></a>
## and 2. The work of Codex.

In the Codex in use, you will open the above folder as a local project/work object. The button name on the screen differs depending on the client you use.

From the beginning, it is not necessary to have a GitHub connection. If you are placed on the clone of a already created repository, check the difference with the existing file and enter the existing `.git` Do not replace the user’s work.

This set does not include authentication information, personal environment settings, model designations, approval avoidance settings, or settings to change the execution permits.

<a id="3-最初の指示文を貼り付ける"></a>
## 3 – Make the first instructions.

[prompts/START_CODEX.ja.txt](../../../prompts/START_CODEX.ja.txt) Add the full text to Codex and run it.

This instructions will not only finish reading the material and return the plan, but also progress to the first SDK implementation. The conditions added by users, the limitations of the development environment, the current instructions remain priority.

The instructions include the following initial preparation.

```powershell
python tools/bootstrap_baseline.py
```

in Windows. `python` If you do not have a Python runner. `py -3 tools/bootstrap_baseline.py` But the same processing. in macOS/Linux according to the environment. `python3` I use it. This tool is a local deployment process that is supposed to be Python 3.11 or later and does not get standards from the network.

The standard documents. `reference/ostf-5.4.0/` It will be spread. If the same material is already available, it will be reused and if the content is different, it will stop without writing above. This is a processing to avoid distorting the reference source, and it is not an OSTF operation verification.

<a id="4-最初に進める開発"></a>
## First to develop.

The first goal is to read, maintain and write using the official specification of 5.4.

- Read Core documents and keep original data, including the content that does not match.
- Download the composition and asset of the OSTFP within the specified maximum range.
- Write without losing the original byte of unchanged data.
- Out of the range of response, reference out, asset deficiency etc. differentiate and return success.
- TypeScript and Python make the same input meaning and failure conditions together.

At this stage, you don’t need to make a sound synthesis, DSP, or complete spectra conversion at once. The detailed order. [The development plan.](docs/DEVELOPMENT_PLAN.ja.md) It is in.

<a id="5-開発を再開するとき"></a>
## When to start the development again.

[prompts/RESUME_CODEX.ja.txt](../../../prompts/RESUME_CODEX.ja.txt) contains the resume procedure. Update current SDK support in the [SDK feature catalog](../../../sdk/features/README.md) when support changes. Resume from the files and actual diffs as well as the chat context.

<a id="6-規格とsdkの番号"></a>
## Standard and SDK number.

| Objective | The initial state. |
|---|---|
| Hereditary standards. | OSTF 5.4.0 |
| The Target Standards | OSTF 6.0.0 Development Draft |
| This start set. | 0.1.0 |
| TypeScript SDK | 0.1.0-dev.0 |
| Python SDK | 0.1.0.dev0 (the same development version is listed in Python format) |

6.0 official file IDs and profile numbers are not yet issued at this time. You don’t need to add the standard number to the SDK only.

<a id="7-githubへ配置する場合"></a>
## 7 . If you’re going to go to GitHub.

As a continuous development. `Open-Song-Timeline-Format` You can use a register without such numbers. The existing 5.4 repositories are left as a history. SDK is `sdk/` You can leave it and then separate it to another repository after it is needed.

In the source management, we place the content of this folder in a state that is deployed. You can also publish the ZIP for delivery as a single attachment. The ZIP is distributed after implementation. `tools/package_source.py` You can create it.

```powershell
python tools/package_source.py
```

The output is. `artifacts/` is . This command only packages the source and does not send to GitHub, tag creation, or publish to npm/PyPI. When you make a formal publication, please specify the relevant repository and the version to be published and ask Codex.

<a id="8-検証の扱い"></a>
## 8 – Treatment of verification.

At the time of this set we do not perform SDK’s build-test, type-test, DSP run and AI run. Commands and test examples within the SDK are recorded for use in subsequent development.

In subsequent development, it is verified according to the instructions of the user at that time. If there is an instructions that do not verify, record the scope missed and do not write that it has been tested. The publicability of the standard and the implementation and verification status of the SDK are recorded separately.
