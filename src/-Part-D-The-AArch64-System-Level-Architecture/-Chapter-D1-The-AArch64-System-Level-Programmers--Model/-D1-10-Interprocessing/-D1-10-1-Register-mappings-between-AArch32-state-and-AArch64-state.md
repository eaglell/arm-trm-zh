##### ​D1.10.1 Register mappings between AArch32
state and AArch64 state

##### D1.10.1 Register mappings between AArch32 state and AArch64 state

<div class="documents-inline-definition-list">

I <sub>XVDJR</sub>  
<div id="xvdjr">

Register mappings between AArch32 state and AArch64 state describe the following:

- For exceptions taken from AArch32 state to AArch64 state, where the AArch32 register content is found.

- For exception returns from AArch64 state to AArch32 state, how the AArch32 register content is derived.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PCCLL</sub>  
<div id="pccll">

The AArch32 state register contents occupy the bottom 32 bits of the AArch64 state registers.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CTBNQ</sub>  
<div id="ctbnq">

If in AArch32 state, the upper 32 bits of AArch64 state registers are inaccessible and are ignored.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GMLYF</sub>  
<div id="gmlyf">

For bits\[63:32\] of AArch64 registers that are not mapped to AArch32 registers, the unmapped bits are unchanged by AArch32 state execution.

</div>

</div>

###### D1.10.1.1 Mapping of the general-purpose registers between the Execution states

<div class="documents-inline-definition-list">

I <sub>PYKVS</sub>  
<div id="pykvs">

The following table shows the mappings of general-purpose registers between Execution states:

<div>

| <span id="chdhcibb">AArch32 register</span> | <span id="chdjeeed">AArch64 register</span> |
|---------------------------------------------|---------------------------------------------|
| R0                                          | X0                                          |
| R1                                          | X1                                          |
| R2                                          | X2                                          |
| R3                                          | X3                                          |
| R4                                          | X4                                          |
| R5                                          | X5                                          |
| R6                                          | X6                                          |
| R7                                          | X7                                          |
| R8_usr                                      | X8                                          |
| R9_usr                                      | X9                                          |
| R10_usr                                     | X10                                         |
| R11_usr                                     | X11                                         |
| R12_usr                                     | X12                                         |
| SP_usr                                      | X13                                         |
| LR_usr                                      | X14                                         |
| SP_hyp                                      | X15                                         |
| LR_irq                                      | X16                                         |
| SP_irq                                      | X17                                         |
| LR_svc                                      | X18                                         |
| SP_svc                                      | X19                                         |
| LR_abt                                      | X20                                         |
| SP_abt                                      | X21                                         |
| LR_und                                      | X22                                         |
| SP_und                                      | X23                                         |
| R8_fiq                                      | X24                                         |
| R9_fiq                                      | X25                                         |
| R10_fiq                                     | X26                                         |
| R11_fiq                                     | X27                                         |
| R12_fiq                                     | X28                                         |
| SP_fiq                                      | X29                                         |
| LR_fiq                                      | X30                                         |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JCWRB</sub>  
<div id="jcwrb">

For some exceptions, the exception syndrome given in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a> identifies one or more register numbers from the issued instruction that generated the exception. If one of these exceptions is taken from an Exception level using AArch32, the register numbers give the AArch64 view of the register.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VSFBC</sub>  
<div id="vsfbc">

For example, if an exception is taken from AArch32 Abort mode and the faulting instruction specified R14, the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#esr_elx">ESR_ELx</a>.ISS field would report this using the EC value `0b10100`, because register X20 provides the AArch64 view of LR_abt, which is the copy of R14 used in Abort mode.

</div>

</div>

###### D1.10.1.2 Mapping of the SIMD and floating-point registers between the Execution states

<div class="documents-inline-definition-list">

I <sub>DPNRF</sub>  
<div id="dpnrf">

The following table shows the mappings of SIMD and floating-point registers between the Execution states:

<div>

| AArch64 register | AArch32 register |
|------------------|------------------|
| V0               | Q0               |
| V1               | Q1               |
| V2               | Q2               |
| .                | .                |
| .                | .                |
| .                | .                |
| V15              | Q15              |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TJJVC</sub>  
<div id="tjjvc">

The AArch64 state registers V16-V31 are not accessible from AArch32 state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VTZXL</sub>  
<div id="vtzxl">

The mapping between the V, D, and S registers in AArch64 state is not the same as the mapping between the Q, D, and S registers in AArch32 state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VSTPQ</sub>  
<div id="vstpq">

In AArch64 state, there are:

- 32 128-bit V registers, V0-V31.

- 32 64-bit D registers, D0-D31.

- 32 32-bit S registers, S0-S31.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WJGSQ</sub>  
<div id="wjgsq">

A smaller register occupies the least significant bytes of the corresponding larger register.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FFHKC</sub>  
<div id="ffhkc">

The following graphic shows the mapping of V, D, and S registers in AArch64 state:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af29?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af29" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DHVZF</sub>  
<div id="dhvzf">

In AArch32 state, there are:

- 16 128-bit Q registers, Q0-Q15.

- 32 64-bit D registers, D0-D31.

- 32 32-bit S registers, S0-S31.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BPYPZ</sub>  
<div id="bpypz">

Smaller registers are packed into larger registers.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YHYWN</sub>  
<div id="yhywn">

The following graphic shows the mapping of Q, D and S registers in AArch32 state:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d43?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d43" />

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GXGJK</sub>  
<div id="gxgjk">

In AArch32 state:

- There are no S registers that correspond to Q8-Q15.

- D16-D31 pack into Q8-Q15.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MKXYB</sub>  
<div id="mkxyb">

If software executing in AArch64 state interprets D or S registers from AArch32 state, the software must unpack the D or S registers from the V registers before it uses them. For example, the following diagram shows the mapping of the AArch32 S0-S31 registers through the AArch32 D and Q registers into the AArch64 V, D and S registers:

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89cd8?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89cd8" />

</div>

</div>

</div>

###### D1.10.1.3 Mapping of the System registers between the Execution states

<div class="documents-inline-definition-list">

I <sub>MPMNZ</sub>  
<div id="mpmnz">

For a full list of mappings of writable AArch64 System registers to the AArch32 System registers, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_beigbcjb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_beigbcjb">Table K14-5</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BQSMK</sub>  
<div id="bqsmk">

The relationship between the AArch64 System registers and the AArch32 System registers is architecturally defined.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LPDQL</sub>  
<div id="lpdql">

Modifications made to AArch32 System registers affect only the parts of the AArch64 state registers that are mapped to the AArch32 System registers.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HTCVH</sub>  
<div id="htcvh">

Supervisory code, such as a hypervisor, executing in AArch64 state, can save, restore, and interpret the System registers belonging to a lower Exception level that is using AArch32.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LYHXS</sub>  
<div id="lyhxs">

In some cases, two AArch32 System registers are packed into a single AArch64 System register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QXNZN</sub>  
<div id="qxnzn">

If EL3 is implemented and is using AArch32, some System registers are banked between Secure and Non-secure states. In this type of banking, there is an instance of the register in Secure state and another instance of the register in Non-secure state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TVZJS</sub>  
<div id="tvzjs">

If any of the following are true, banking between Secure and Non-secure states is not supported:

- EL3 is not implemented.

- EL3 is implemented and is using AArch64.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JRZXQ</sub>  
<div id="jrzxq">

If EL3 is implemented and is using AArch64, the same, non-banked, registers are accessed in the following state:

- Secure EL1 with EL1 using AArch32.

- Non-secure EL1 with EL1 using AArch32.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HSRHJ</sub>  
<div id="hsrhj">

If EL3 is implemented and is using AArch64, it is not possible to architecturally determine whether an AArch64 register is mapped onto the Secure or the Non-secure instance of corresponding AArch32 register.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MCZCY</sub>  
<div id="mczcy">

If EL3 is implemented and is using AArch64, the interrupt asserted by the AArch64 CNTP\_\* timer is the same interrupt that is asserted by the Non-secure AArch32 CNTP\_\* timer when EL3 is using AArch32.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JSZYM</sub>  
<div id="jszym">

Although not required, Arm expects that implementations map many of the AArch64 registers for use by EL3 to the Secure instances of the banked AArch32 registers, and map many of the AArch64 registers for use by EL1 to the Non-secure instances of the banked AArch32 registers. However, if EL2 and EL3 are implemented and both support use of AArch32, this mapping is not possible for the following registers:

- IFAR - This is because when EL3 is using AArch32, HIFAR is an alias of the Secure IFAR.

- DFAR - This is because when EL3 is using AArch32, HDFAR is an alias of the Secure DFAR.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BYYWR</sub>  
<div id="byywr">

There are some AArch32 System registers that are only used in AArch32 state and do not have an equivalent AArch64 System register. However, there are AArch64 registers that can access, from a higher Exception level, the AArch32 registers that do not have an AArch64 state equivalent.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>VGXRB</sub>  
<div id="vgxrb">

For a full list of AArch64 registers that access AArch32 System registers with no AArch64 equivalent, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_beiehefe" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_beiehefe">Table K14-6</a>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WRKYQ</sub>  
<div id="wrkyq">

For a full list AArch64 registers that allow access to the AArch32 ID registers from AArch64 state, see <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_beibejha" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#tbl_beibejha">Table K14-7</a>.

</div>

</div>

###### D1.10.1.4 State of the general-purpose registers on taking an exception to AArch64 state

**D1.10.1.4.1 If the general-purpose register was accessible from AArch32 state**

<div class="documents-inline-definition-list">

R <sub>WWJWP</sub>  
<div id="wwjwp">

When an exception is taken from AArch32 state to AArch64 state and the general- purpose register was accessible from AArch32 state, the upper 32 bits have one of the following <span class="small">IMPLEMENTATION DEFINED</span> values and might vary dynamically within an implementation:

- The upper 32 bits retain the value that the same architectural register held before any AArch32 execution.

- The upper 32 bits are set to zero.

The <span class="small">IMPLEMENTATION DEFINED</span> behavior applies regardless of whether any execution occurred at the Exception level that was using AArch32.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TKQYW</sub>  
<div id="tkqyw">

For example, the <span class="small">IMPLEMENTATION DEFINED</span> behavior described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wwjwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wwjwp">R<sub>WWJWP</sub></a> applies even if AArch32 state was entered by an exception return from AArch64 state, and another exception was immediately taken to AArch64 state without any instruction execution in AArch32 state.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QFBYM</sub>  
<div id="qfbym">

When an exception is taken from AArch32 state to AArch64 state, software must regard the value of the upper 32 bits as a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice between the two values described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wwjwp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wwjwp">R<sub>WWJWP</sub></a>.

</div>

</div>

**D1.10.1.4.2 If the general-purpose register was not accessible from AArch32 state**

<div class="documents-inline-definition-list">

R <sub>RHRQX</sub>  
<div id="rhrqx">

If all of the following apply, when an exception is taken from AArch32 state to AArch64 state, the X15 register is treated as if it is accessible and therefore the upper 32 bits of X15 might either be set to zero or retain their previous value:

- The target Exception level is EL3.

- EL2 is not implemented or EL1 is in Secure state.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.RW is 0.

Otherwise, when an exception is taken from AArch32 state to AArch64 state, for a general-purpose register that was not accessible from AArch32 state, the register retains the value it had before any AArch32 execution.

</div>

</div>

**D1.10.1.4.3 Determining the upper 32 bits of AArch64 registers on taking an exception from AArch32 state**

<div class="documents-inline-definition-list">

R <sub>ZJBSH</sub>  
<div id="zjbsh">

Whether a general-purpose register has its upper 32 bits set to zero or retained on taking an exception from AArch32 to AArch64 is affected by all of the following:

- The AArch64 state target Exception level.

- The values of both:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.RW.

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.RW or HCR.RW, where HCR.RW is a notional bit that is RES 0.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DGVGF</sub>  
<div id="dgvgf">

The following table shows which general-purpose registers can have their upper 32 bits set to zero on taking an exception from AArch32 state to AArch64 state. In this table, a dash (-) indicates that the RW values are not valid for the targeted Exception level.

| SCR_EL3.RW | HCR_EL2.RW or HCR.RW | Registers when the target Exception level is:                                           |                 |        |
|------------|----------------------|-----------------------------------------------------------------------------------------|-----------------|--------|
|            |                      | EL3                                                                                     | EL2             | EL1    |
| 0          | 0                    | X0-X30                                                                                  | \-              | \-     |
| 0          | 1                    | Not valid because the RW bit values would imply that EL2 is AArch32 and EL1 is AArch64. |                 |        |
| 1          | 0                    | X0-X14, X16-X30                                                                         | X0-X14, X16-X30 | \-     |
| 1          | 1                    | X0-X14                                                                                  | X0-X14          | X0-X14 |

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WKWVT</sub>  
<div id="wkwvt">

If EL2 is not implemented, or the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS or SCR.NS bits prevent its use, the registers that can have their upper 32 bits set to zero on taking an exception from AArch32 state to AArch64 state are the same as when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.RW has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.RW.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WPVQR</sub>  
<div id="wpvqr">

The following table shows which general-purpose registers can retain their upper 32 bits on taking an exception from AArch32 state to AArch64 state. In this table, a dash (-) indicates that the RW values are not valid for the target Exception level.

| SCR_EL3.RW | HCR_EL2.RW or HCR.RW | Registers when the target Exception level is:                                           |         |         |
|------------|----------------------|-----------------------------------------------------------------------------------------|---------|---------|
|            |                      | EL3                                                                                     | EL2     | EL1     |
| 0          | 0                    | None                                                                                    | \-      | \-      |
| 0          | 1                    | Not valid because the RW bit values would imply that EL2 is AArch32 and EL1 is AArch64. |         |         |
| 1          | 0                    | X15                                                                                     | X15     | \-      |
| 1          | 1                    | X15-X30                                                                                 | X15-X30 | X15-X30 |

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LGSLY</sub>  
<div id="lgsly">

If EL2 is not implemented, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.NS prevents its use, the registers that can have their upper 32 bits retained on taking an exception to AArch64 state from AArch32 state are the same as when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.RW has the same value as <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>.RW.

</div>

</div>

###### D1.10.1.5 SPSR, ELR, and AArch64 SP relationships on changing Execution state

<div class="documents-inline-definition-list">

I <sub>PSRRS</sub>  
<div id="psrrs">

The following table shows SPSR and ELR registers that are architecturally mapped between AArch32 state and AArch64 state:

<div>

| AArch32 register | AArch64 register                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |
|------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| SPSR_svc         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1">SPSR_EL1</a> |
| SPSR_hyp         | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-22-SPSR-EL2--Saved-Program-Status-Register--EL2-?lang=en#reg_aarch64_spsr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-22-SPSR-EL2--Saved-Program-Status-Register--EL2-?lang=en#reg_aarch64_spsr_el2">SPSR_EL2</a> |
| ELR_hyp          | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-6-ELR-EL2--Exception-Link-Register--EL2-?lang=en#reg_aarch64_elr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-6-ELR-EL2--Exception-Link-Register--EL2-?lang=en#reg_aarch64_elr_el2">ELR_EL2</a>                    |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>CHHXX</sub>  
<div id="chhxx">

When an exception is taken from an Exception level using AArch32 to EL3 using AArch64 and EL2 has been using AArch32 state, the upper 32 bits of ELR_EL2 have one of the following <span class="small">IMPLEMENTATION DEFINED</span> values:

- The upper 32 bits retain the value that the same architectural register held before any AArch32 execution.

- The upper 32 bits are set to zero.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>WFDMR</sub>  
<div id="wfdmr">

The following AArch32 registers are used only during execution in AArch32 state. However, they retain their state if there is execution at EL1 and EL1 is using AArch64 state.

- SPSR_abt.

- SPSR_und.

- SPSR_irq.

- SPSR_fiq.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TBFWN</sub>  
<div id="tbfwn">

For the purposes of context switching, the registers in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wfdmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wfdmr">R<sub>WFDMR</sub></a> are accessible during execution in AArch64 state at Exception levels higher than EL1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WRPZP</sub>  
<div id="wrpzp">

If EL1 does not support execution in AArch32 state, the registers in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wfdmr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-10-Interprocessing/-D1-10-1-Register-mappings-between-AArch32-state-and-AArch64-state?lang=en#wfdmr">R<sub>WFDMR</sub></a> are <span class="small">RES0</span>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>MBVJZ</sub>  
<div id="mbvjz">

If an exception is taken from an Exception level using AArch32 to an Exception level using AArch64, the AArch64 stack pointers and Exception Link Registers associated with an Exception level that are not accessible during AArch32 execution at the Exception level from which the exception was taken, retain the state that they had before AArch32 execution. This applies to the following registers:

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-16-SP-EL1--Stack-Pointer--EL1-?lang=en#reg_aarch64_sp_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-16-SP-EL1--Stack-Pointer--EL1-?lang=en#reg_aarch64_sp_el1">SP_EL1</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-17-SP-EL2--Stack-Pointer--EL2-?lang=en#reg_aarch64_sp_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-17-SP-EL2--Stack-Pointer--EL2-?lang=en#reg_aarch64_sp_el2">SP_EL2</a>.

- <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1">ELR_EL1</a>.

</div>

</div>

###### D1.10.1.6 PSTATE.SM and PSTATE.ZA behaviors on changing Execution state

<div class="documents-inline-definition-list">

R <sub>SWQGH</sub>  
<div id="swqgh">

The values of PSTATE.{SM, ZA} do not change when any of the following occurs:

- An exception return from AArch64 to AArch32 Execution state.

- An exception taken from AArch32 to AArch64 Execution state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GXKNK</sub>  
<div id="gxknk">

In AArch32 state, the Effective value of PSTATE.SM is 0.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>MWQNV</sub>  
<div id="mwqnv">

When PSTATE.SM is 1, a change in Execution state from AArch64 to AArch32, or from AArch32 to AArch64, causes all implemented bits of the SVE registers (including SIMD&FP registers) and the FPSR to be reset to a fixed value.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>WYKRM</sub>  
<div id="wykrm">

The value of PSTATE.ZA does not change in AArch32 Execution state. Therefore, a transition between AArch64 and AArch32 Execution state when PSTATE.ZA is 1 has no effect on the contents of ZA storage, or the ZT0 register when <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-4-The-Armv9-3-architecture-extension?lang=en#feat_feat_sme2">FEAT_SME2</a> is implemented.

</div>

</div>
