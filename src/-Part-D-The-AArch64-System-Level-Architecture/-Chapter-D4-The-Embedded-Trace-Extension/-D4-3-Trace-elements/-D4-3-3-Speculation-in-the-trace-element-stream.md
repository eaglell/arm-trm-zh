##### ​D4.3.3 Speculation in the trace element
stream

##### D4.3.3 Speculation in the trace element stream

<div class="documents-inline-definition-list">

I <sub>NVBWS</sub>  
<div id="nvbws">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> supports the correction of trace. This might be because of the tracing of speculative execution of instructions by a PE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RTJNK</sub>  
<div id="rtjnk">

A <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> trace unit traces speculatively-executed instructions in the same way as all other instructions, so that both speculatively-executed instructions and architecturally-executed instructions appear in the instruction trace element stream. This means that some of the program execution information that is shown in the trace element stream might be incorrect, because some of the speculatively executed instructions might be mis-speculated.

> #### Note
>
> The level of speculation that is revealed in the trace is <span class="small">IMPLEMENTATION SPECIFIC</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>XLLKT</sub>  
<div id="xllkt">

The trace unit resolves this speculation by generating trace elements to confirm the status of each instruction in the instruction trace element stream. That is, the trace unit generates trace elements to show whether each instruction has been committed for execution, or canceled because of mis-speculation. This means that a trace analyzer does not know the status of a traced instruction until the trace analyzer receives a trace element that indicates whether the instruction has been committed for execution, or canceled because the instruction was mis-speculated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZJJKY</sub>  
<div id="zjjky">

When speculatively-executed instructions are traced, the trace unit subsequently generates trace elements that indicate whether the instructions have been committed for execution, or have been canceled.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KYXKZ</sub>  
<div id="kyxkz">

A trace analyzer takes the appropriate action, which might involve canceling some trace elements, to determine the actual program execution.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GGFML</sub>  
<div id="ggfml">

Trace elements that resolve the status of a traced instruction are called *speculation resolution elements*. For more information on speculation elements, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#mdsec_speculationelements" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-3-Trace-elements/-D4-3-8-Speculation-Resolution-Elements?lang=en#mdsec_speculationelements">Speculation Resolution Elements</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KYGRF</sub>  
<div id="kygrf">

When trace is generated for speculative execution, for mis-speculated execution, the trace unit does not trace any information that cannot be accessed by software executing at the same or at a lower level of privilege than the mis-speculated execution.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QHQLY</sub>  
<div id="qhqly">

When a Context synchronization event is speculated as being taken or executed, the trace unit does not generate trace for any speculative execution after the Context synchronization event until the Context synchronization event is resolved.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LWJCQ</sub>  
<div id="lwjcq">

When a speculated Context synchronization event is resolved as being not taken or not executed, the trace unit does not generate trace for mis-speculated execution that occurred after the Context synchronization event.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YGSGJ</sub>  
<div id="ygsgj">

When an exit from a Trace Prohibited region is speculated as being taken, the trace unit does not generate trace for any speculative execution after the exit from the Trace Prohibited region, until the exit from the Trace Prohibited region is resolved.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SRLCG</sub>  
<div id="srlcg">

When a speculated exit from a Trace Prohibited region is resolved as being not taken, the trace unit does not generate trace for mis-speculated execution that occurred after the exit from a Trace Prohibited region.

</div>

</div>
