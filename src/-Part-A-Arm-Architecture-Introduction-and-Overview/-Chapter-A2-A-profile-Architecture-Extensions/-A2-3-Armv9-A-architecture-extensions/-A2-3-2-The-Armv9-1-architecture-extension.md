##### ​A2.3.2 The Armv9.1 architecture
extension

##### A2.3.2 The Armv9.1 architecture extension

The Armv9.1 architecture extension is an extension to Armv9.0. It adds mandatory and optional architectural features. Some features must be implemented together. An implementation is Armv9.1 compliant if all of the following apply:

- It is Armv8.6 compliant.

- It is Armv9.0 compliant.

- It includes all of the Armv9.1 architectural features that are mandatory.

An Armv9.1 compliant implementation can additionally include any features that are defined to be optional in Armv9.1 or Armv8.6.

The implemented features must meet the constraints that require certain features to be implemented together, as specified in the individual feature descriptions.

###### FEAT_ETEv1p1, Embedded Trace Extension version 1.1

FEAT_ETEv1p1 extends FEAT_ETE to provide more flexibility for tracing Timestamp values.

This feature is supported in AArch64 state, and performs trace in both AArch64 and AArch32 states.

FEAT_ETEv1p1 is <span class="small">OPTIONAL</span> from Armv9.0.

If FEAT_ETEv1p1 is implemented, then <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> is implemented.

The following fields identify the presence of FEAT_ETEv1p1:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-26-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_aarch64_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-4-Trace-registers/-D24-4-26-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_aarch64_trcdevarch">TRCDEVARCH</a>.REVISION.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-21-TRCDEVARCH--Trace-Device-Architecture-Register?lang=en#reg_ext_trcdevarch">TRCDEVARCH</a>.REVISION.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension?lang=en#ete_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension?lang=en#ete_specification">The Embedded Trace Extension.</a>.
