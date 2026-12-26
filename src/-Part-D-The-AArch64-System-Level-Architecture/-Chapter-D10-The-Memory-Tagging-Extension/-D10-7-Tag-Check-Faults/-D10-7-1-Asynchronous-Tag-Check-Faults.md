##### ​D10.7.1 Asynchronous Tag Check
Faults

##### D10.7.1 Asynchronous Tag Check Faults

<div class="documents-inline-definition-list">

D <sub>VVJZM</sub>  
<div id="vvjzm">

All statements in this section require implementation of <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_mte_async">FEAT_MTE_ASYNC</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RQYHY</sub>  
<div id="rqyhy">

<a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tfsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tfsr_elx">TFSR_ELx</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-204-TFSRE0-EL1--Tag-Fault-Status-Register--EL0--?lang=en#reg_aarch64_tfsre0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-204-TFSRE0-EL1--Tag-Fault-Status-Register--EL0--?lang=en#reg_aarch64_tfsre0_el1">TFSRE0_EL1</a> are the Tag Fault Status Registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RJMFQ</sub>  
<div id="rjmfq">

A Tag Fault Status Register is unchanged by a *Tag Check operation* that does not generate an asynchronous *Tag Check Fault*.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JNNZS</sub>  
<div id="jnnzs">

An indirect write to a Tag Fault Status Register accessible at ELx that is caused by an asynchronous *Tag Check Fault* is completed by any of the following:

- An exception entry to ELx if <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.ITFSB is 1.

- A DSB instruction with the LD qualifier, or neither the LD nor ST qualifier, at ELx in program order, after the instruction causing the *Tag Check Fault*.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YBQMF</sub>  
<div id="ybqmf">

Synchronization is required between an indirect write to a Tag Fault Status Register and a direct read of that register. For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-1-About-the-AArch64-System-registers/-D24-1-2-General-behavior-of-accesses-to-the-AArch64-System-registers?lang=en#beibiibd">Synchronization requirements for AArch64 System registers</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCVQH</sub>  
<div id="scvqh">

If an instruction that accesses memory generates both a synchronous Data Abort and an asynchronous *Tag Check Fault*, and the value of the bit written to the Tag Fault Status Register is 0, then the bit in the Tag Fault Status Register becomes <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TJDMP</sub>  
<div id="tjdmp">

If an asynchronous *Tag Check Fault* has not been observed in a Tag Fault Status Register, and has not been synchronized by a DSB or by the effects of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sctlr_elx">SCTLR_ELx</a>.ITFSB, then when a write to a System register affecting *Tag Check Fault* handling occurs, the effect of the *Tag Check Fault* is <span class="small">CONSTRAINED UNPREDICTABLE</span> between the effect of:

- The old value of the System register.

- The new value of the System register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CFWVW</sub>  
<div id="cfwvw">

If SVE is implemented and a load of an element in an SVE Non-fault or SVE First-fault load instruction causes an asynchronous *Tag Check Fault*:

- A bit in a Tag Fault Status Register is not set if the element is not the *First active element* in an SVE First-fault load instruction or any element of an SVE Non-fault load instruction.

- A bit in a Tag Fault Status Register is set if the element is the *First active element* of an SVE First-fault load instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KSKCL</sub>  
<div id="kskcl">

If SVE is implemented, it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether the FFR element associated with the read of an *Active element* in an SVE Non-fault load, or an *Active element* which is not the *First active element* in an SVE First-fault load, R<sub>2</sub>, to location X, is set to FALSE if all of the following are true:

- *Tag Check Faults* are configured as asynchronous for both reads and writes.

- A read or write RW<sub>1</sub> to location Y causes a *Tag Check Fault*.

- A read to location X causes a *Tag Check Fault*.

- *Tag Check Faults* for locations X and Y are reported in the same status bit, either:

  - <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tfsr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tfsr_elx">TFSR_ELx</a>.TFy.

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-204-TFSRE0-EL1--Tag-Fault-Status-Register--EL0--?lang=en#reg_aarch64_tfsre0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-204-TFSRE0-EL1--Tag-Fault-Status-Register--EL0--?lang=en#reg_aarch64_tfsre0_el1">TFSRE0_EL1</a>.TFy.

- RW<sub>1</sub> is in program order before R<sub>2</sub>, or is the *First active element* in the SVE First-fault load instruction causing R<sub>2</sub>.

- There are no other faults caused by R<sub>2</sub> that are reported in FFR.

- There is not a DSB and an explicit write of 0 to that status bit appearing in program order between the instruction causing RW<sub>1</sub> and the instruction causing R<sub>2</sub>.

</div>

</div>
