##### ​D1.6.2 Reset
types

##### D1.6.2 Reset types

<div class="documents-inline-definition-list">

I <sub>HDQLB</sub>  
<div id="hdqlb">

The architecture defines the following resets:

- Warm reset.

- Cold reset.

- External Debug reset.

- Trace unit reset. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-1-Resetting-the-trace-unit?lang=en#mdsec_resetting_trace_unit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D4-The-Embedded-Trace-Extension/-D4-5-About-the-ETE-trace-unit/-D4-5-1-Resetting-the-trace-unit?lang=en#mdsec_resetting_trace_unit">Resetting the trace unit</a>.

- Timer reset.

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_ras">FEAT_RAS</a> is implemented, there may be one or more <span class="small">IMPLEMENTATION DEFINED</span> error recovery resets. The relationship between this reset and other resets is <span class="small">IMPLEMENTATION DEFINED</span>. For error records associated with the PE, the error recovery reset is the same as Warm reset.

- If the <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_amuv1">FEAT_AMUv1</a> is implemented, AMU reset.

- For *MPAM Memory System Components* (MSC), a reset for each MSC.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FMTCY</sub>  
<div id="fmtcy">

Other resets are <span class="small">IMPLEMENTATION DEFINED</span> and can be mapped onto the architecturally-defined resets.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PXXYQ</sub>  
<div id="pxxyq">

Mechanisms to assert resets, other than <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx">RMR_ELx</a>, are <span class="small">IMPLEMENTATION DEFINED</span>. One such mechanism is <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-45-EDPRCR--External-Debug-Power-Reset-Control-Register?lang=en#reg_ext_edprcr">EDPRCR</a>.CWRR. Any reset-asserting mechanism that software can command, including hardware mechanisms directly exposed to software, must only be accessible at the highest Exception level.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HLDGD</sub>  
<div id="hldgd">

When a Cold reset is asserted, for each register in the Core power domain, the reset sets the register to its architecturally-defined reset value.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PJXVL</sub>  
<div id="pjxvl">

When a Warm reset is asserted, registers and logic in the Core power domain that are affected by the Warm reset are reset to their architecturally-defined reset value. Registers and logic that are only reset by a Cold reset are unaffected by a Warm reset.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NBKHK</sub>  
<div id="nbkhk">

When an External Debug reset is asserted, the External Debug reset domain is reset and affected registers are set to their architecturally-defined External debug reset values. The Cold reset domain is unaffected.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RKSZM</sub>  
<div id="rkszm">

When a Cold reset is asserted, a Warm reset is asserted.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VBZBW</sub>  
<div id="vbzbw">

Every register field that has storage belongs to exactly one reset domain. Each System register field definition defines the reset domain and the reset value.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MWTXK</sub>  
<div id="mwtxk">

If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx">RMR_ELx</a> is implemented, writing 1 to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx">RMR_ELx</a>.RR requests a Warm reset.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SGXSW</sub>  
<div id="sgxsw">

Writing 1 to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx">RMR_ELx</a>.RR is only a request for a Warm reset. The reset is not guaranteed to occur unless the following code sequence is executed:

    ; In addition, interrupts and debug requests for this PE should be disabled
    ; in the system before running this sequence to ensure the WFI suspends execution,
            MOV Wy, #3          ; for AArch64, #2 for AArch32; y is any register
            DSB                 ; ensure all stores etc are complete
            MSR RMR_ELx, Wy     ; request the reset
            ISB                 ; synchronize change to the RMR
    Loop
            WFI                 ; enter a quiescent state
            B Loop

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DDTVZ</sub>  
<div id="ddtvz">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether a Warm reset can be asserted without using <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#rmr_elx">RMR_ELx</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LWNDC</sub>  
<div id="lwndc">

Arm recommends that a Warm reset can be asserted independently of a Cold reset.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QLZGF</sub>  
<div id="qlzgf">

A Warm reset allows debugging across a reset of the PE logic in the Core power domain.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SKGMH</sub>  
<div id="skgmh">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether an External Debug reset and a Cold reset can be asserted independently.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WTJYS</sub>  
<div id="wtjys">

Arm recommends that when separate Core and Debug power domains are implemented, the External Debug reset and Cold reset can be asserted independently.

</div>

</div>
