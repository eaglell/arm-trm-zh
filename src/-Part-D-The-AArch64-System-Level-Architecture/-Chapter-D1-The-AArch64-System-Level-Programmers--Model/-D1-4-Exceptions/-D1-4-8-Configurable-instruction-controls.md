##### ​D1.4.8 Configurable instruction
controls

##### D1.4.8 Configurable instruction controls

<div class="documents-inline-definition-list">

R <sub>QMWPZ</sub>  
<div id="qmwpz">

*Configurable instruction controls* are control bits held in System registers that determine whether attempting to execute an instruction generates a synchronous exception at the point in the instruction stream of that instruction, and the instruction is not executed.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZSSHJ</sub>  
<div id="zsshj">

Configurable instruction controls might be referred to by any of the following names:

- Instruction enables.

- Instruction disables.

- Trap controls.

The definitions of each type overlap, and in some cases is historical. Describing a register control field as an instruction enable, an instruction disable, or a trap control, gives no indication of how an exception that is generated as a consequence of the value of that field is handled or reported. Each configurable instruction control defines how the exception that is generated as a consequence of the configurable instruction control is handled or reported.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VWWGJ</sub>  
<div id="vwwgj">

An exception can only be generated as a result of a configurable instruction control if all the following apply:

- The instruction generating the exception does not also generate a higher priority exception.

- The instruction generating the exception is not <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in the PE state in which the instruction is executed.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JTXTF</sub>  
<div id="jtxtf">

It is <span class="small">UNPREDICTABLE</span> / <span class="small">CONSTRAINED UNPREDICTABLE</span> whether configurable instruction controls generate an exception when the instruction is <span class="small">UNPREDICTABLE</span> or <span class="small">CONSTRAINED UNPREDICTABLE</span> in the PE state in which the instruction is executed, with all of the following constraints:

- If the instruction description explicitly states that the configurable instruction control is applied with higher priority than the <span class="small">CONSTRAINED UNPREDICTABLE</span> behavior, then the configurable instruction control generates an exception.

- The <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors cannot lead to any behavior that is prohibited by the general definition of <span class="small">UNPREDICTABLE</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BJBMF</sub>  
<div id="bjbmf">

<span class="small">UNPREDICTABLE</span> and <span class="small">CONSTRAINED UNPREDICTABLE</span> instructions can generate exceptions as a result of configurable instruction controls, but the architecture does not require them to do so.

Note: Many <span class="small">CONSTRAINED UNPREDICTABLE</span> behaviors for instructions include an allowance that the <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction behaves the same way as a closely related instruction that is not <span class="small">CONSTRAINED UNPREDICTABLE</span>. In those cases, the instruction enable, disable, or trap control that causes an exception on the closely related instruction will cause the same exception on the <span class="small">CONSTRAINED UNPREDICTABLE</span> instruction.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>TFGPW</sub>  
<div id="tfgpw">

An implementation might provide more controls, in <span class="small">IMPLEMENTATION DEFINED</span> registers, to provide control of trapping of <span class="small">IMPLEMENTATION DEFINED</span> features.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QQLHG</sub>  
<div id="qqlhg">

When a configurable instruction control causes an exception, the exception is taken and the instruction is not executed, and therefore all the following are true:

- The preferred exception return address of the exception is the instruction that generates the exception.

- There are no changes to the registers accessed by the instruction, including as a result of side-effects of a register access.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SZCKN</sub>  
<div id="szckn">

When a configurable instruction control causes a conditional instruction to generate an exception in AArch32 state, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the exception applies to conditional AArch32 instructions that fail their condition code check.

</div>

</div>

###### D1.4.8.1 EL0 and EL1 configurable instruction controls

<div class="documents-inline-definition-list">

I <sub>TJPQP</sub>  
<div id="tjpqp">

The following EL0 and EL1 System registers contain configurable instruction controls:

<div>

| Register name                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Register description                          |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------|
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-15-AMUSERENR-EL0--Activity-Monitors-User-Enable-Register?lang=en#reg_aarch64_amuserenr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-6-Activity-Monitors-registers/-D24-6-15-AMUSERENR-EL0--Activity-Monitors-User-Enable-Register?lang=en#reg_aarch64_amuserenr_el0">AMUSERENR_EL0</a>             | Activity Monitors User Enable Register        |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-36-CPACR-EL1--Architectural-Feature-Access-Control-Register?lang=en#reg_aarch64_cpacr_el1">CPACR_EL1</a>         | Architectural Feature Access Control Register |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-20-MDSCR-EL1--Monitor-Debug-System-Control-Register?lang=en#reg_aarch64_mdscr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-20-MDSCR-EL1--Monitor-Debug-System-Control-Register?lang=en#reg_aarch64_mdscr_el1">MDSCR_EL1</a>                                             | Monitor System Debug Control Register         |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-25-PMUSERENR-EL0--Performance-Monitors-User-Enable-Register?lang=en#reg_aarch64_pmuserenr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-25-PMUSERENR-EL0--Performance-Monitors-User-Enable-Register?lang=en#reg_aarch64_pmuserenr_el0">PMUSERENR_EL0</a> | Performance Monitors User Enable Register     |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-181-SCTLR-EL1--System-Control-Register--EL1-?lang=en#reg_aarch64_sctlr_el1">SCTLR_EL1</a>                                       | System Control Register (EL1)                 |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-200-TCR-EL1--Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-200-TCR-EL1--Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr_el1">TCR_EL1</a>                                       | Translation Control Register (EL1)            |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KYYYZ</sub>  
<div id="kyyyz">

An exception caused by configurable instruction controls in EL1 can be taken from either AArch64 state or AArch32 state.

</div>

</div>

###### D1.4.8.2 EL2 configurable instruction controls

<div class="documents-inline-definition-list">

I <sub>FFLBF</sub>  
<div id="fflbf">

The following EL2 System registers contain configurable instruction controls:

<div>

| Register name                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Register description                                         |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-38-CPTR-EL2--Architectural-Feature-Trap-Register--EL2-?lang=en#reg_aarch64_cptr_el2">CPTR_EL2</a>                                                      | Architectural Feature Trap Register, EL2                     |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-60-HAFGRTR-EL2--Hypervisor-Activity-Monitors-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hafgrtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-60-HAFGRTR-EL2--Hypervisor-Activity-Monitors-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hafgrtr_el2">HAFGRTR_EL2</a> | Hypervisor Activity Monitors Fine-Grained Read Trap Register |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>                                                                           | Hypervisor Configuration Register                            |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-63-HCRX-EL2--Extended-Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcrx_el2">HCRX_EL2</a>                                                    | Extended Hypervisor Configuration Register                   |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-68-HDFGRTR-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hdfgrtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-68-HDFGRTR-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hdfgrtr_el2">HDFGRTR_EL2</a>                         | Hypervisor Debug Fine-Grained Read Trap Register             |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-67-HDFGRTR2-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hdfgrtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-67-HDFGRTR2-EL2--Hypervisor-Debug-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hdfgrtr2_el2">HDFGRTR2_EL2</a>                | Hypervisor Debug Fine-Grained Read Trap Register 2           |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-70-HDFGWTR-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hdfgwtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-70-HDFGWTR-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hdfgwtr_el2">HDFGWTR_EL2</a>                       | Hypervisor Debug Fine-Grained Write Trap Register            |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-69-HDFGWTR2-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hdfgwtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-69-HDFGWTR2-EL2--Hypervisor-Debug-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hdfgwtr2_el2">HDFGWTR2_EL2</a>              | Hypervisor Debug Fine-Grained Write Trap Register 2          |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-72-HFGITR-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register?lang=en#reg_aarch64_hfgitr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-72-HFGITR-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register?lang=en#reg_aarch64_hfgitr_el2">HFGITR_EL2</a>                            | Hypervisor Fine-Grained Instruction Trap Register            |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-71-HFGITR2-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register-2?lang=en#reg_aarch64_hfgitr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-71-HFGITR2-EL2--Hypervisor-Fine-Grained-Instruction-Trap-Register-2?lang=en#reg_aarch64_hfgitr2_el2">HFGITR2_EL2</a>                   | Hypervisor Fine-Grained Instruction Trap Register 2          |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-74-HFGRTR-EL2--Hypervisor-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hfgrtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-74-HFGRTR-EL2--Hypervisor-Fine-Grained-Read-Trap-Register?lang=en#reg_aarch64_hfgrtr_el2">HFGRTR_EL2</a>                                          | Hypervisor Fine-Grained Read Trap Register                   |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-73-HFGRTR2-EL2--Hypervisor-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hfgrtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-73-HFGRTR2-EL2--Hypervisor-Fine-Grained-Read-Trap-Register-2?lang=en#reg_aarch64_hfgrtr2_el2">HFGRTR2_EL2</a>                                 | Hypervisor Fine-Grained Read Trap Register 2                 |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-76-HFGWTR-EL2--Hypervisor-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hfgwtr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-76-HFGWTR-EL2--Hypervisor-Fine-Grained-Write-Trap-Register?lang=en#reg_aarch64_hfgwtr_el2">HFGWTR_EL2</a>                                        | Hypervisor Fine-Grained Write Trap Register                  |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-75-HFGWTR2-EL2--Hypervisor-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hfgwtr2_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-75-HFGWTR2-EL2--Hypervisor-Fine-Grained-Write-Trap-Register-2?lang=en#reg_aarch64_hfgwtr2_el2">HFGWTR2_EL2</a>                               | Hypervisor Fine-Grained Write Trap Register 2                |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-78-HSTR-EL2--Hypervisor-System-Trap-Register?lang=en#reg_aarch64_hstr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-78-HSTR-EL2--Hypervisor-System-Trap-Register?lang=en#reg_aarch64_hstr_el2">HSTR_EL2</a>                                                                          | Hypervisor System Trap Register                              |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>                                                                        | Monitor Debug Configuration Register, EL2                    |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-183-SCTLR-EL2--System-Control-Register--EL2-?lang=en#reg_aarch64_sctlr_el2">SCTLR_EL2</a>                                                                       | System Control Register, EL2                                 |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-202-TCR-EL2--Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-202-TCR-EL2--Translation-Control-Register--EL2-?lang=en#reg_aarch64_tcr_el2">TCR_EL2</a>                                                                       | Translation Control Register, EL2                            |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JZJRG</sub>  
<div id="jzjrg">

An exception caused by configurable instruction controls in EL2 can be taken from either AArch64 state or AArch32 state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SNLNY</sub>  
<div id="snlny">

EL2 configurable instruction controls are ignored in Secure state if Secure EL2 is not implemented or not enabled.

</div>

</div>

###### D1.4.8.3 EL3 configurable instruction controls

<div class="documents-inline-definition-list">

R <sub>LTKXZ</sub>  
<div id="ltkxz">

The following EL3 System registers contain configurable instruction controls:

<div>

| Register name                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Register description                      |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-39-CPTR-EL3--Architectural-Feature-Trap-Register--EL3-?lang=en#reg_aarch64_cptr_el3">CPTR_EL3</a> | Architectural Feature Trap Register, EL3  |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-50-FGWTE3-EL3--Fine-Grained-Write-Traps-EL3?lang=en#reg_aarch64_fgwte3_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-50-FGWTE3-EL3--Fine-Grained-Write-Traps-EL3?lang=en#reg_aarch64_fgwte3_el3">FGWTE3_EL3</a>                 | Fine-Grained Write Traps EL3              |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>                   | Monitor Debug Configuration Register, EL3 |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-184-SCTLR-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-184-SCTLR-EL3--System-Control-Register--EL3-?lang=en#reg_aarch64_sctlr_el3">SCTLR_EL3</a>                  | System Control Register, EL3              |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-174-SCR-EL3--Secure-Configuration-Register?lang=en#reg_aarch64_scr_el3">SCR_EL3</a>                            | Secure Configuration Register             |
| <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-203-TCR-EL3--Translation-Control-Register--EL3-?lang=en#reg_aarch64_tcr_el3">TCR_EL3</a>                  | Translation Control Register, EL3         |

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>NMCCJ</sub>  
<div id="nmccj">

An exception caused by configurable instruction controls in EL3 can be taken from either AArch64 state or AArch32 state.

</div>

</div>
