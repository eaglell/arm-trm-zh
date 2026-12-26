##### ​D4.1.4
Trace output

##### D4.1.4 Trace output

<div class="documents-inline-definition-list">

R <sub>SVDBD</sub>  
<div id="svdbd">

The trace unit outputs the trace byte stream to one or more of the following:

- The TRBE.

- One or more <span class="small">IMPLEMENTATION DEFINED</span> interfaces. An AMBA ATB interface to a CoreSight subsystem is an example of such an <span class="small">IMPLEMENTATION DEFINED</span> interface.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LGVCX</sub>  
<div id="lgvcx">

If the Trace Buffer Unit is enabled, the trace byte stream is output solely to the Trace Buffer Unit.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FJFNS</sub>  
<div id="fjfns">

If the Trace Buffer Unit is disabled, the trace byte stream is output to one or more of the other interfaces.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HBBDV</sub>  
<div id="hbbdv">

The ETE Trace Output Enable is always implemented when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_etev1p3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_etev1p3">FEAT_ETEv1p3</a> is implemented and an <span class="small">IMPLEMENTATION DEFINED</span> trace output interface is present.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RPHPJ</sub>  
<div id="rphpj">

The ETE Trace Output Enable is optional when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_ete">FEAT_ETE</a> is implemented and an <span class="small">IMPLEMENTATION DEFINED</span> trace output interface is present.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>FTSZG</sub>  
<div id="ftszg">

When the ETE Trace Output Enable is not implemented and the Trace Buffer Unit is disabled, trace is output to an <span class="small">IMPLEMENTATION DEFINED</span> trace output interface unless such output is disabled by an <span class="small">IMPLEMENTATION DEFINED</span> mechanism.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PJYKY</sub>  
<div id="pjyky">

When the ETE Trace Output Enable is implemented and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-27-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_ext_trceventctl1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-27-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_ext_trceventctl1r">TRCEVENTCTL1R</a>.OE is 0 or the Trace Buffer Unit is enabled, trace is never output to any <span class="small">IMPLEMENTATION DEFINED</span> trace output interface.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MMCKW</sub>  
<div id="mmckw">

When the ETE Trace Output Enable is implemented and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-27-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_ext_trceventctl1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-27-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_ext_trceventctl1r">TRCEVENTCTL1R</a>.OE is 1 and the Trace Buffer Unit is disabled, trace is output to an <span class="small">IMPLEMENTATION DEFINED</span> trace output interface.

> #### Note
>
> The addition of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-27-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_ext_trceventctl1r" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-27-TRCEVENTCTL1R--Trace-Event-Control-1-Register?lang=en#reg_ext_trceventctl1r">TRCEVENTCTL1R</a>.OE is not backward compatible, and requires a trace analyzer to explicitly enable trace output to any <span class="small">IMPLEMENTATION DEFINED</span> trace output interface.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TVDMT</sub>  
<div id="tvdmt">

If the trace output is captured by a single capture point dedicated to a PE, and does not mix with any other trace streams, then the value programmed into <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr">TRCTRACEIDR</a>.TRACEID does not need to be unique among all values programmed into all trace units in the system. For example, the value `0x01` could be programmed into all trace units that have their own dedicated trace capture point.

- One example of a dedicated trace capture point is the Trace Buffer Extension. When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-1-The-Armv9-0-architecture-extension?lang=en#feat_feat_trbe">FEAT_TRBE</a> is implemented and enabled, the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr">TRCTRACEIDR</a>.TRACEID can be the same for all PEs that are using the Trace Buffer Extension. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D6-The-Trace-Buffer-Extension?lang=en#trbe_specification">The Trace Buffer Extension</a>.

- Another example of a dedicated trace capture point is a CoreSight ETR connected through an AMBA ATB interface and dedicated to a PE. If the AMBA ATB interface connects to the ETR without mixing with any other trace streams, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-73-TRCTRACEIDR--Trace-ID-Register?lang=en#reg_ext_trctraceidr">TRCTRACEIDR</a>.TRACEID does not need to be unique when using the ETR, and when ensuring the trace does not go to any other trace capture points.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RWPFG</sub>  
<div id="rwpfg">

If an AMBA ATB interface is implemented, the trace unit must support all of the following:

- ATB triggers, indicated by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5">TRCIDR5</a>.ATBTRIG.

- A 7-bit trace ID, indicated by <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-3-External-trace-registers/-H9-3-38-TRCIDR5--Trace-ID-Register-5?lang=en#reg_ext_trcidr5">TRCIDR5</a>.TRACEIDSIZE.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QJKVW</sub>  
<div id="qjkvw">

Arm recommends that if the trace unit implements either an AMBA ATB interface, or an <span class="small">IMPLEMENTATION DEFINED</span> interface for trace output, then the path from the interface is not affected by a Warm reset of the PE. This ensures tracing is possible through a Warm reset of the PE, which is useful for low level debugging scenarios.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NLSSL</sub>  
<div id="nlssl">

While all trace outputs are disabled, the trace unit considers any generated trace data as having been output.

</div>

</div>
