##### ​D4.1.2
Self-hosted Trace

##### D4.1.2 Self-hosted Trace

<div class="documents-inline-definition-list">

I <sub>FNMRL</sub>  
<div id="fnmrl">

Self-hosted trace is used for various purposes, including:

Non-invasive single stepping:  
The trace provides a history of execution similar to that obtained by single-stepping through code.

Failure logging:  
This is similar to a stack trace dump when a failure occurs.

Performance analysis:  
The trace might be used with other trace sources or performance analysis units to analyze program performance.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VVSCJ</sub>  
<div id="vvscj">

Capturing the trace on-chip involves one of the following:

Use of system memory:  
The trace output from the trace unit is directed to a buffer in main system memory through the Trace Buffer Unit defined by <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a>.

Use of existing shared system memory, where some main system memory is reserved for trace capture:  
The trace output from the trace unit is directed to the reserved memory over the main system bus, typically using CoreSight technology such as a CoreSight ETR.

Use of a dedicated on-chip buffer:  
The trace output from the trace unit is directed to the dedicated memory, typically using CoreSight technology such as a CoreSight ETB. A dedicated bus such as AMBA ATB is also usually implemented between the trace unit and the dedicated memory. Use of dedicated memory means that PE tracing can be performed with zero or minimal effect on system behavior.

AMBA ATB is defined by the *AMBA® ATB Protocol Specification (ARM IHI 0032)*.

</div>

</div>
