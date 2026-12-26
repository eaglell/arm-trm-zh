##### ​A2.3.2 Armv9.1 架构
扩展

##### A2.3.2 Armv9.1 架构扩展

Armv9.1 架构扩展是 Armv9.0 的扩展。它新增了强制和可选的架构特性。某些特性必须一起实现。若满足以下所有条件，则该实现符合 Armv9.1：

- 它符合 Armv8.6。

- 它符合 Armv9.0。

- 它包含所有强制性的 Armv9.1 架构特性。

符合 Armv9.1 的实现还可以额外包含在 Armv9.1 或 Armv8.6 中定义为可选的任何特性。

所实现的特性必须满足要求某些特性一起实现的约束，如各特性描述中所规定。

###### FEAT_ETEv1p1，嵌入式跟踪扩展版本 1.1

FEAT_ETEv1p1 扩展了 FEAT_ETE，为跟踪 Timestamp 值提供更大的灵活性。

该特性在 AArch64 状态下受支持，并在 AArch64 和 AArch32 两种状态下执行跟踪。

FEAT_ETEv1p1 自 Armv9.0 起为 <span class="small">OPTIONAL</span>。

如果实现了 FEAT_ETEv1p1，则实现 <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a>。

以下字段标识 FEAT_ETEv1p1 的存在：

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-26-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_aarch64_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-26-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_aarch64_trcdevarch">TRCDEVARCH</a>.REVISION.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch">TRCDEVARCH</a>.REVISION.

更多信息，请参阅<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension?lang=en#ete_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension?lang=en#ete_specification">嵌入式跟踪扩展</a>。
