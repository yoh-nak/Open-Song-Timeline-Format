<a id="規格とsdkを一緒に管理する方法"></a>
# Maintain the specification and SDK together

[![English](../../../images/nav/lang-en.svg)](REPOSITORY_WORKFLOW.ja.md) [![日本語](../../../images/nav/lang-ja.svg)](../../ja/docs/REPOSITORY_WORKFLOW.ja.md) [![Español](../../../images/nav/lang-es.svg)](../../es/docs/REPOSITORY_WORKFLOW.ja.md) [![简体中文](../../../images/nav/lang-zh.svg)](../../zh/docs/REPOSITORY_WORKFLOW.ja.md)

Machine-assisted reader translation · consult the original for normative wording · [Source](../../../REPOSITORY_WORKFLOW.ja.md)



<a id="開始時は1つの作業フォルダー"></a>
## Starting with one work folder.

In this set, you will be given the specification. `spec/`and SDK. `sdk/` Divide and put it within the same repository. To treat the changes in the specifications and the changes in the SDK sample and material that accompany them as the same difference.

This is not a judgment to permanently fix the publicity of the SDK. The SDK version is independent from the beginning, if necessary. `Open-Song-Timeline-Format-SDK` You can cut it out to another repository. If separated, keep the accurate revision of the standard, the scheme hash, and the corresponding table on the SDK side and not always make it a way to get the latest version unconditionally.

Product-indicated integration is managed in the available repository.

<a id="変更を1つのまとまりにする"></a>
## Make a change in one set.

For example, if you find the need to treat a specific reference failure as an error, update the subject's standard section, the limitations that can be expressed in the JSON Schema, the diagnosis of SDK, the corresponding input case, and the performance situation together. Do not leave different explanations on the separate files.

Use the following record.

| Recorded | The role |
|---|---|
| `spec/6.0/DECISIONS.md` | Reasons for the judgment, candidate and inheritance. |
| `registry/specification-plan.json` | Standard Design Machine Readable List |
| `docs/SDK_COVERAGE_PLAN.md` | 17 The implementation of the API is scheduled and the current scope |
| `STATUS.json` | This work tree. |
| [SDK feature catalog](../../../../sdk/features/README.md) | Feature status and verification scope |

<a id="過去の資料は元の形で保持する"></a>
## The past documents are kept in their original form.

Fixed ZIP standards are not edited. advance to advance. `reference/` It is also considered as a standard document. Create a new specification on the 6.0 side and explain where you changed from the old standard.

Even if the development process requires 5.4 errors correction, it will not be treated as replacing the previous official distribution ZIPs within this set to delete history. Record the content of the amendments and their effects, and determine the necessary modified versions separately.

<a id="パッケージ管理"></a>
## Package Management

Manage the source, dependency declarations, required lock files, specifications, and use cases. It does not include installed dependence, virtual environment, building output, cash, and verification information.

At the time you install the TypeScript dependence relationship, the version actually solved is recorded in the lock file. This set does not install packages from the network, so it does not create solutions that are not obtained. Python also records the relationship between development environment and distribution dependence.

<a id="公開の単位"></a>
## The public unit.

Standard draft, formal standard, SDK development version, and SDK release are distinguished. It is also possible to publish SDK development version that deals with 5.4 while targeting Standard 6.0. You do not need to change the OSTF format number for each SDK improvement.

Until the actual publication is determined, we will not describe the temporary package name or repository name as "reserved" or "officially published". Connections and publications to GitHub are in accordance with the user's instructions and permissions of the use environment.

<a id="開発再開時に読む順番"></a>
## Read when it starts again.

The current user instructions,`AGENTS.md`、`STATUS.json`, the SDK feature catalog, the relevant milestone and the applicable normative sections. Review the diff and work in progress before continuing from the next unfinished task.
