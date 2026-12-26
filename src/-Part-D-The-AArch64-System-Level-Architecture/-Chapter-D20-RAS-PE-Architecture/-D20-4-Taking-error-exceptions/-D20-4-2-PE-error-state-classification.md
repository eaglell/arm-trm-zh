##### ​D20.4.2
PE error state classification

##### D20.4.2 PE error state classification

<div class="documents-inline-definition-list">

I <sub>CCKWK</sub>  
<div id="cckwk">

The PE determines which <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> to record based on the following criteria:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> syndrome values supported by the type of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> being taken. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-1-PE-error-state-recording-in-the-exception-syndrome?lang=en#mdsec_pe_error_syndrome" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-1-PE-error-state-recording-in-the-exception-syndrome?lang=en#mdsec_pe_error_syndrome">PE error state recording in the exception syndrome</a>.

- Whether the source of the SError is edge-triggered or level-sensitive. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh">Asynchronous exception types</a>.

- The following <span class="small">IMPLEMENTATION SPECIFIC</span> properties and behaviors of the PE on taking the exception:

  - Whether the error has been <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

  - Whether the PE determines that software is able to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> at the point where the exception is taken.

  - If the PE determines that software can recover execution, whether software needs <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error before attempting to recover. If software does not locate and repair the error, then attempting to recover execution might cause the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> to be generated again.

  - If the PE determines that software cannot recover execution, whether the error is a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese">synchronizable error</a>.

- Whether the implementation elects to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as another state. The PE only does this when the criteria for the other, recorded state are met. The conditions under which the PE elects to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as another state are <span class="small">IMPLEMENTATION DEFINED</span>.

The recorded <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is defined by the rules in this section.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QKZLB</sub>  
<div id="qkzlb">

If and only if all of the following are true, then on taking an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <span id="mdterm_uncontainable_pe_error">Uncontainable (UC)</span>:

- Either the source of the SError is edge-triggered, or the exception is taken to AArch32 state.

- One or more of the following are true:

  - The error has been <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

  - The PE determines that software is not able to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception and the error is not a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese">synchronizable error</a>.

  - The PE determines that software is not able to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is taken as a synchronous External abort to AArch64 state. (That is, the type of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> does not support reporting the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error">Unrecoverable state (UEU)</a>.)

  - The implementation has elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error">Uncontainable (UC)</a>.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is not taken as a synchronous External abort to AArch32 state.

- Either <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2">FEAT_RASv2</a> is not implemented, or the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is not taken as a synchronous External abort to AArch64 state.

- The implementation has not elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>, or the type of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> does not support reporting the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>.

<!-- -->

<!-- -->

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QGNYD</sub>  
<div id="qgnyd">

If and only if all of the following are true, then on taking an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <span id="mdterm_unrecoverable_pe_error">Unrecoverable state (UEU)</span>:

- The source of the SError is edge-triggered.

- The error has not been <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is taken as an SError exception.

- One or more of the following are true:

  - The PE determines that software is not able to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception and the error is a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese">synchronizable error</a>.

  - The implementation has elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error">Unrecoverable state (UEU)</a>.

- The implementation has not elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error">Uncontainable (UC)</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a>, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FJCZP</sub>  
<div id="fjczp">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdsec_error_synchronization_event" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdsec_error_synchronization_event">Error synchronization event</a> defines <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese">synchronizable error</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JHNVT</sub>  
<div id="jhnvt">

If and only if all of the following are true, then on taking an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <span id="mdterm_recoverable_pe_error">Recoverable state (UER)</span>:

- The source of the SError is edge-triggered.

- The error has not been <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is not taken as a synchronous External abort to AArch32 state.

- The PE determines that software is able to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception.

- One or more of the following are true:

  - The PE determines that software must take action to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error to successfully <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a>. This might be because the exception was taken before the error was architecturally consumed by the PE, at the point when the PE was not be able to make correct progress without either consuming the error or otherwise making the state of the PE unrecoverable.

  - The implementation has elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error">Recoverable state (UER)</a>.

- The implementation has not elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error">Unrecoverable state (UEU)</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error">Uncontainable (UC)</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a>, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>.

<!-- -->

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MBVCF</sub>  
<div id="mbvcf">

If and only if all of the following are true, then on taking an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <span id="mdterm_restartable_pe_error">Restartable state (UEO)</span>:

- The source of the SError is edge-triggered.

- The error has not been <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is not taken as a synchronous External abort to AArch32 state.

- The PE determines that software can <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception without the need for software to take action to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error first.

- One or more of the following are true:

  - The error is an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error">uncorrected error</a>. This includes a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">deferred error</a>.

  - The error is a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error">corrected error</a> and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is not taken as an SError exception taken to AArch64 state.

  - The implementation has elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_restartable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_restartable_pe_error">Restartable state (UEO)</a>.

- The implementation has not elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as any of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error">Recoverable state (UER)</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error">Unrecoverable state (UEU)</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error">Uncontainable (UC)</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a>, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>.

<!-- -->

<!-- -->

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LFXRD</sub>  
<div id="lfxrd">

If and only if all of the following are true, then on taking an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <span id="mdterm_corrected_pe_error">Corrected (CE)</span>:

- The source of the SError is edge-triggered.

- The error has been <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error">corrected</a> and not <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is taken as an SError exception taken to AArch64 state.

- Software can <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception. Because the error has been <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error">corrected</a>, software does not need to take action to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error.

- The implementation has not elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as any other type.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BWPJZ</sub>  
<div id="bwpjz">

Arm strongly recommends that a <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error">corrected error</a> that is not silently propagated does not generate any <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> at the PE. The producer of the data that <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error">corrected</a> the error might still record the error in a RAS error record, and generate a fault handling interrupt, as described in the *Arm<sup>®</sup> Reliability, Availability, and Serviceability (RAS) System Architecture, for A-profile architecture* (ARM IHI 0100).

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NZYRP</sub>  
<div id="nzyrp">

If and only if all the following are true, then on taking an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as an <span id="mdterm_uncategorized_pe_error">Uncategorized error</span>:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is taken as an asynchronous SError exception taken to AArch64 state.

- One of the following is true:

  - The source of the SError is level-sensitive and the implementation has not elected to record the PE error state as an <span class="small">IMPLEMENTATION DEFINED</span> syndrome.

  - The implementation has elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VHWHD</sub>  
<div id="vhwhd">

If and only if all the following are true, then on taking an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as an <span id="mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</span>:

- The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> is taken as an asynchronous SError exception taken to AArch64 state.

- One of the following is true:

  - The source of the SError is level-sensitive and the implementation has not elected to record the PE error state as an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>.

  - The implementation has elected to record the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SRPJD</sub>  
<div id="srpjd">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a> type might provide additional <span class="small">IMPLEMENTATION DEFINED</span> syndrome recorded in the exception syndrome register. Software might be able to determine the state of the PE from this syndrome, or other <span class="small">IMPLEMENTATION DEFINED</span> syndrome registers.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WLZRP</sub>  
<div id="wlzrp">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a> are defined for backward compatibility with previous versions of the architecture. Arm does not recommend use of these <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> values in new implementations that include other RAS features.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VKMZB</sub>  
<div id="vkmzb">

The <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error states</a> for an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> generated when the PE consumes an <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error">uncorrected error</a> are summarized by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#fig_mdfig_taxonomy_of_consumed_error_types" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#fig_mdfig_taxonomy_of_consumed_error_types">Figure D20-1</a>. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#fig_mdfig_taxonomy_of_consumed_error_types" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#fig_mdfig_taxonomy_of_consumed_error_types">Figure D20-1</a> assumes the type of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a> supports the resulting <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a>, that the error was neither <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_corrected_error">corrected</a> nor <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_deferred_error">deferred</a>, and the PE never elects to record an error as a different <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> when permitted, an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a> syndrome, or an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a>.

<div id="fig_mdfig_taxonomy_of_consumed_error_types" class="documents-fignone">

<div>

<span class="documents-figcap">Figure D20-1 PE error states</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae48?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae48" alt="PE error states" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZQRGL</sub>  
<div id="zqrgl">

If the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> reports that software can <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a>, or that software isolation might be possible because the error is a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese">synchronizable error</a>, then this does not necessarily mean that the error can be recovered from because the error in the system might be one which does not allow software to recover the operation. Rather, software *might* be able to recover if it can repair the error and continue.

> <span class="documents-figcap"> Example D20-14 </span>
>
> <div>
>
> </div>
>
> A component detects an error when accessed by a PE, and records in a RAS System Architecture node that the error is uncontainable at the component, meaning the system has to be shut down to avoid catastrophic failure.
>
> The component signals the error with an <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-1-PE-error-detection?lang=en#mdterm_pe_in_band_error_response" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-1-PE-error-detection?lang=en#mdterm_pe_in_band_error_response">in-band error response</a> to a PE, which does not report the severity of the error. The recorded <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> refers only to the PE, not the system error state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WBVYC</sub>  
<div id="wbvyc">

If the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-1-PE-error-detection?lang=en#mdterm_pe_in_band_error_response" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-1-PE-error-detection?lang=en#mdterm_pe_in_band_error_response">in-band error response</a> can signal the severity of the error to the PE, then the PE might use this information to elect to report the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as the severity of error reported to it, if permitted by the preceding rules.

However, this is not required, and software must not rely on this behavior and should determine from the system whether the error is recoverable at the system level.

> <span class="documents-figcap"> Example D20-15 </span>
>
> <div>
>
> </div>
>
> A processor cache detects an uncontainable tag RAM error, and the PE reports the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error">Uncontainable (UC)</a>, even though the state of the PE itself is <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error">Recoverable state (UER)</a>. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#qkzlb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#qkzlb">R<sub>QKZLB</sub></a> allows this.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TXFMY</sub>  
<div id="txfmy">

An SError exception that is masked when it is generated remains pending until taken later when no longer masked.

In these cases, the PE error state is also unlikely to be *Restartable* or *Recoverable*, and if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_rasv2">FEAT_RASv2</a> is implemented, is reported with <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.ELS cleared to 0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TGPQZ</sub>  
<div id="tgpqz">

See also:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdsec_architectural_error_propagation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdsec_architectural_error_propagation">PE error propagation</a>.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdsec_error_synchronization_event" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdsec_error_synchronization_event">Error synchronization event</a>.

</div>

</div>

###### D20.4.2.1 Using the PE error state classification

<div class="documents-inline-definition-list">

S <sub>XSKNS</sub>  
<div id="xskns">

When the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error">Uncontainable (UC)</a>:

- The error handling software must assume that either:

  - The error has been <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

  - Software is not able to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception and the error was not a <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdterm_synchronized_by_ese">synchronizable error</a>.

- If the error handling software cannot isolate the error to an application or VM, or both, by other means, then the system must be shut down by software to avoid catastrophic failure.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>HYWFL</sub>  
<div id="hywfl">

When the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_unrecoverable_pe_error">Unrecoverable state (UEU)</a>:

- The error handling software can assume the error has not been <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-2-PE-error-handling/-D20-2-2-PE-error-propagation?lang=en#mdterm_silently_propagated_by_pe">silently propagated by the PE</a>.

- The error handler cannot safely <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception, even if it takes action to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error. The state of the affected software is unrecoverable. However, if the software includes <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdsec_error_synchronization_event" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-5-Error-synchronization-event?lang=en#mdsec_error_synchronization_event">Error synchronization events</a>, the error handler can use the properties of the Error synchronization event to determine which software is affected by the error.

- The affected software cannot continue and must be isolated by the error handling software.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>LSFYM</sub>  
<div id="lsfym">

When the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_recoverable_pe_error">Recoverable state (UER)</a>:

- The <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error">uncorrected error</a> might remain <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error">latent</a> in the system.

- If the error handling software takes action to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#glossdef_uncorrected_error">uncorrected error</a>, then the error handler can safely <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_recover_execution">recover execution</a> from the preferred return address of the exception. Otherwise on restart of the affected software the PE might attempt to consume the error again, causing a further <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-3-Generating-error-exceptions?lang=en#mdterm_error_exception">Error exception</a>. If the error handler cannot <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error, then the affected software must be isolated by the error handling software.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>GLPZY</sub>  
<div id="glpzy">

When the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_restartable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_restartable_pe_error">Restartable state (UEO)</a>:

- The error might remain <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-2-Faults--errors--and-failures?lang=en#mdterm_ras_latent_error">latent</a> in the system.

- The error handling software might take action to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error before it is consumed. However, the affected software can be safely restarted by the error handler without software taking any action to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_locate_and_repair">locate and repair</a> the error.

For example, the error was <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_signal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A1-Introduction-to-the-Arm-Architecture/-A1-7-Reliability--Availability--and-Serviceability/-A1-7-3-General-taxonomy-of-errors?lang=en#mdterm_ras_signal">signaled</a> when the PE speculatively accessed corrupt data.

</div>

</div>

<div class="documents-inline-definition-list">

S <sub>GRZQS</sub>  
<div id="grzqs">

When the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions?lang=en#mdterm_pe_error_state">PE error state</a> is recorded as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a>, if the error handling software is not able to determine the actual state of the PE and memory, it should treat <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_impdef_pe_error"><span class="small">IMPLEMENTATION DEFINED</span> syndrome</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncategorized_pe_error">Uncategorized error</a> as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D20-RAS-PE-Architecture/-D20-4-Taking-error-exceptions/-D20-4-2-PE-error-state-classification?lang=en#mdterm_uncontainable_pe_error">Uncontainable (UC)</a>.

</div>

</div>

###### D20.4.2.2 Recording the physical address

<div class="documents-inline-definition-list">

D <sub>LVGRB</sub>  
<div id="lvgrb">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pfar">FEAT_PFAR</a> is implemented, the address written to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#pfar_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#pfar_elx">PFAR_ELx</a>.PA or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-138-MFAR-EL3--Physical-Fault-Address-Register--EL3-?lang=en#reg_aarch64_mfar_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-138-MFAR-EL3--Physical-Fault-Address-Register--EL3-?lang=en#reg_aarch64_mfar_el3">MFAR_EL3</a>.PA on taking a synchronous External Abort or SError exception can be any address within a naturally-aligned fault granule that contains the faulting physical address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>THPSG</sub>  
<div id="thpsg">

The fault granule size is <span class="small">IMPLEMENTATION DEFINED</span> and no larger than the size of the range of values permitted to be recorded in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#far_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#far_elx">FAR_ELx</a>.

> #### Note
>
> To aid with data recovery, it is recommended that the fault granule is no larger than the error protection granule used in the system.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JZCNK</sub>  
<div id="jzcnk">

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pfar">FEAT_PFAR</a> is implemented, Execution at EL0 makes <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-148-PFAR-EL1--Physical-Fault-Address-Register--EL1-?lang=en#reg_aarch64_pfar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-148-PFAR-EL1--Physical-Fault-Address-Register--EL1-?lang=en#reg_aarch64_pfar_el1">PFAR_EL1</a> become <span class="small">UNKNOWN</span>, and Execution at EL1 or EL0 makes <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-149-PFAR-EL2--Physical-Fault-Address-Register--EL2-?lang=en#reg_aarch64_pfar_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-149-PFAR-EL2--Physical-Fault-Address-Register--EL2-?lang=en#reg_aarch64_pfar_el2">PFAR_EL2</a> become <span class="small">UNKNOWN</span>.

</div>

</div>
