#### ​D15.4 Generating System PMU overflow
interrupt requests

#### D15.4 Generating System PMU overflow interrupt requests

<div class="documents-inline-definition-list">

R <sub>TCYDX</sub>  
<div id="tcydx">

It is <span class="small">IMPLEMENTATION DEFINED</span> whether a System PMU implements a counter overflow flag for each counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a> implemented by the System PMU.

If the System PMU implements a counter overflow flag for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a>, then all of the following apply:

- When incrementing <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a> causes an unsigned overflow of the counter, the System PMU sets <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0">SPMOVSCLR_EL0</a>\[n\] to 1.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0">SPMOVSCLR_EL0</a>\[n\] is R/W1C.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-47-SPMOVSSET-EL0--System-Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_spmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-47-SPMOVSSET-EL0--System-Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_spmovsset_el0">SPMOVSSET_EL0</a>\[n\] is R/W1S.

Otherwise, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0">SPMOVSCLR_EL0</a>\[n\] and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-47-SPMOVSSET-EL0--System-Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_spmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-47-SPMOVSSET-EL0--System-Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_spmovsset_el0">SPMOVSSET_EL0</a>\[n\] are RAZ/WI.

> #### Note
>
> If an event can occur multiple times in a single clock cycle, then a counter overflow can occur without the counter registering a value of zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NZHDW</sub>  
<div id="nzhdw">

The size of each counter implemented by a System PMU is <span class="small">IMPLEMENTATION DEFINED</span>, between 1 and 64 bits. Unimplemented bits in each counter register are <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NBPGV</sub>  
<div id="nbpgv">

If a System PMU implements a counter overflow flag for any counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a> implemented by the System PMU, then it is <span class="small">IMPLEMENTATION DEFINED</span> whether the System PMU implements an overflow interrupt request.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>NJGBT</sub>  
<div id="njgbt">

Each System PMU that implements an overflow interrupt request has its own interrupt request, and it is <span class="small">IMPLEMENTATION DEFINED</span> whether the interrupts are implemented as a Shared Peripheral Interrupt (SPI) or a Private Peripheral Interrupt (PPI). A System PMU that is not shared with other PEs should use a PPI.

Interrupt IDs are <span class="small">IMPLEMENTATION DEFINED</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PGYZY</sub>  
<div id="pgyzy">

When the overflow interrupt request is implemented, software can program <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1">SPMINTENSET_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1">SPMINTENCLR_EL1</a> such that an overflow interrupt request is generated when a counter overflow flag is 1.

If the System PMU implements the overflow interrupt request and implements a counter overflow flag for <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a>, then all of the following apply:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1">SPMINTENCLR_EL1</a>\[n\] is R/W1C.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1">SPMINTENSET_EL1</a>\[n\] is R/W1S.

Otherwise, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1">SPMINTENCLR_EL1</a>\[n\] and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1">SPMINTENSET_EL1</a>\[n\] are RAZ/WI.

If the overflow interrupt request is implemented as a level-sensitive request, then the System PMU signals an overflow interrupt request when all of the following are true for any implemented counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-39-SPMEVCNTR-n--EL0--System-Performance-Monitors-Event-Count-Register--n---0---63?lang=en#reg_aarch64_spmevcntrn_el0">SPMEVCNTR&lt;n&gt;_EL0</a>:

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-36-SPMCR-EL0--System-Performance-Monitor-Control-Register?lang=en#reg_aarch64_spmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-36-SPMCR-EL0--System-Performance-Monitor-Control-Register?lang=en#reg_aarch64_spmcr_el0">SPMCR_EL0</a>.E is 1.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-46-SPMOVSCLR-EL0--System-Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_spmovsclr_el0">SPMOVSCLR_EL0</a>\[n\] is 1.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1">SPMINTENCLR_EL1</a>\[n\] is 1.

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-45-SPMINTENSET-EL1--System-Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_spmintenset_el1">SPMINTENSET_EL1</a> and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-44-SPMINTENCLR-EL1--System-Performance-Monitors-Interrupt-Enable-Clear-Register?lang=en#reg_aarch64_spmintenclr_el1">SPMINTENCLR_EL1</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MZGZJ</sub>  
<div id="mzgzj">

The architecture does not provide any support for a System PMU interrupt implemented as a message-signaled interrupt (MSI). To support implementing the interrupt as an MSI, additional <span class="small">IMPLEMENTATION DEFINED</span> registers must be defined.

</div>

</div>
