# How F&O source is usually laid out

Working notes for reading an F&O repository. Repositories differ, so
describe what you actually find, not what this page says should be there.

## The usual shape

```text
<repository root>/
├── Metadata/                       source XML, organized by package and model
│   └── <PackageName>/
│       ├── Descriptor/
│       │   └── <ModelName>.xml     model descriptor (one per model in the package)
│       ├── <ModelName>/
│       │   ├── AxClass/            classes, X++ inside the XML in CDATA blocks
│       │   ├── AxTable/  AxTableExtension/
│       │   ├── AxForm/  AxFormExtension/
│       │   ├── AxDataEntityView/   data entities
│       │   ├── AxEdt/  AxEnum/  AxEnumExtension/
│       │   ├── AxMenuItemAction/  AxMenuItemDisplay/  AxMenuItemOutput/
│       │   ├── AxSecurityPrivilege/  AxSecurityDuty/  AxSecurityRole/
│       │   ├── AxLabelFile/        label file XML, texts under LabelResources/<language>/
│       │   ├── AxReport/
│       │   └── AxService/  AxServiceGroup/
│       └── XppMetadata/            generated, skip
├── Projects/                       Visual Studio solutions (.sln) and projects (.rnrproj)
└── Pipelines/ or .azuredevops/     build and release YAML
```

Microsoft Learn confirms that the **Metadata** folder holds the source XML
organized by packages and models, that the **Projects** folder holds the
Visual Studio projects, and that each model's descriptor file sits in the
**Descriptor** folder of its package. Some teams use a different root
folder name or keep the whole `PackagesLocalDirectory` layout.

<!-- REVIEW: Microsoft Learn doesn't list the element folder names (AxClass, AxTableExtension, AxDataEntityView, AxSecurityPrivilege, AxMenuItemAction, AxLabelFile and so on). Nurlin to confirm they match a current repository. -->

A package can hold more than one model. A model that is its own package is
the normal case for extensions. A model inside a Microsoft package (for
example inside `ApplicationSuite`) means overlayering, which is legacy and
worth a question to the team.

## The model descriptor

The descriptor is an XML manifest for the model. The parts that matter for
a newcomer:

| Element | What it tells you |
|---|---|
| `Name`, `DisplayName` | The model name |
| `ModelModule` | The package (module) the model belongs to |
| `Publisher` | Who made it |
| `Layer` | The layer number (for example 14 for `usr`) |
| `ModuleReferences` | The packages this model depends on. This is the source for the dependency graph |
| `VersionMajor` and the other version parts | The model version |

<!-- REVIEW: Microsoft Learn confirms the descriptor file and its location but doesn't document the XML element names. Nurlin to confirm ModuleReferences, ModelModule and the Layer numbering (14 = usr, 15 = usp) against a real descriptor. -->

References name packages, not models. Standard packages you will often see
are `ApplicationPlatform`, `ApplicationFoundation` and `ApplicationSuite`.
A reference to another custom package is the dependency that matters most:
it decides build order and what a change can break.

## Recognizing element kinds quickly

Search the element XML for these. A match is a lead; read the file before
you state anything.

| Looking for | Search hint |
|---|---|
| Chain of Command | `[ExtensionOf(` with `classStr`, `tableStr`, `formStr`, `formDataSourceStr` and similar |
| Event handlers | `[SubscribesTo(`, `[PreHandlerFor(`, `[PostHandlerFor(`, `[DataEventHandler(`, `[FormEventHandler(` |
| Delegates (seams for other models) | `delegate void` |
| SysOperation | `extends SysOperationServiceController`, `extends SysOperationServiceBase`, `[DataContract]` |
| RunBase batch | `extends RunBaseBatch` |
| Retry behavior in batch | `implements BatchRetryable`, `isRetryable` |
| Business events | `extends BusinessEventsBase`, `extends BusinessEventsContract`, `[BusinessEvents(` |
| Custom services | `AxService`, `AxServiceGroup`, `[SysEntryPointAttribute` |
| Data entities | `AxDataEntityView`, `<PublicEntityName>`, `<IsPublic>`, `<DataManagementEnabled>` |
| Outbound calls | `System.Net.Http`, `HttpClient`, `WebRequest` |
| Number sequences | `NumberSeq::`, `extends NumberSeqApplicationModule` |
| Batch parallelism | `BatchHeader`, `addRuntimeTask` |
| Entry points for users | `AxMenuItemAction`, `AxMenuItemDisplay`, `AxMenuItemOutput`, and the `<Object>` they open |
| Security | `AxSecurityPrivilege` entry points, then duties and roles that include the privilege |

<!-- REVIEW: [DataEventHandler(...)] and [FormEventHandler(...)] attribute syntax isn't shown on a current Microsoft Learn page (the DataEventType enum is in the API reference). SysOperationServiceBase isn't on a current Learn page either. Nurlin to confirm. -->

Microsoft Learn confirms `[ExtensionOf(...)]` on a `final` class whose name
ends in `_Extension`, that wrappers must always call `next`,
`[SubscribesTo(...)]`, `[PreHandlerFor(...)]` and `[PostHandlerFor(...)]`,
`SysOperationServiceController` with `BatchRetryable`, and
`BusinessEventsBase` and `BusinessEventsContract` with the `[BusinessEvents]`
and `[DataContract]` attributes.

## Telling standard objects from custom ones

A Chain of Command or event handler names its target, for example
`tableStr(SalesTable)`. If that element isn't defined anywhere in the
repository, it is probably standard (Microsoft) or from an ISV package.
Write "not defined in this repository" rather than "standard" unless the
name is a well-known standard element, and then say how you know.

## Things that are not source

`bin/`, `obj/`, `XppMetadata/`, build output under `Reports/`, `*.netmodule`,
`*.dll`, `*.pdb` and `BuildModelResult.*` files. Skip them and say you did.
