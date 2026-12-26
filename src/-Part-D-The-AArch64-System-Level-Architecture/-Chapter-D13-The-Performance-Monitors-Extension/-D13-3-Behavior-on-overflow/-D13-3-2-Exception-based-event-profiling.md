##### ​D13.3.2 Exception-based event
profiling

##### D13.3.2 Exception-based event profiling

<div class="documents-inline-definition-list">

R <sub>CXBNL</sub>  
<div id="cxbnl">

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep">FEAT_EBEP</a> is implemented, a *PMU Profiling exception* is supported.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>FNPMD</sub>  
<div id="fnpmd">

PMU Profiling exceptions are always taken asynchronously, and are precise. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-1-Exception-entry-terminology?lang=en#mdsec_definition_of_precise_exception_imprecise_exception" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-1-Exception-entry-terminology?lang=en#mdsec_definition_of_precise_exception_imprecise_exception">Definition of a precise exception and imprecise exception</a> for the definition of precise.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>JMSPM</sub>  
<div id="jmspm">

<a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_ebep">FEAT_EBEP</a> allows a PMU Profiling exception to be generated when a counter overflow bit is set to 1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PFDLQ</sub>  
<div id="pfdlq">

For backward compatibility, software has to enable the PMU Profiling exception. The exception is enabled for all implemented counters.

Enabling the PMU Profiling exception disables the PMU overflow interrupt request. The CTI Performance Monitors overflow trigger event is unchanged.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GWLVY</sub>  
<div id="gwlvy">

A PMU Profiling exception is *enabled* and taken to one of the following:

- EL1 if all of the following are true:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-9-PMECR-EL1--Performance-Monitors-Extended-Control-Register--EL1-?lang=en#reg_aarch64_pmecr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-9-PMECR-EL1--Performance-Monitors-Extended-Control-Register--EL1-?lang=en#reg_aarch64_pmecr_el1">PMECR_EL1</a>.PMEE is `0b11`.

  - EL2 is not implemented, EL2 is disabled in the current Security State, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>.PMEE is `0b01`.

  - EL2 is not implemented, EL2 is disabled in the current Security State, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 0.

  - EL3 is not implemented or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.PMEE is `0b01`.

- EL2 if all of the following are true:

  - EL2 is implemented and enabled in the current Security State.

  - One of the following is true:

    - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>.PMEE is `0b11`.

    - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-9-PMECR-EL1--Performance-Monitors-Extended-Control-Register--EL1-?lang=en#reg_aarch64_pmecr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-9-PMECR-EL1--Performance-Monitors-Extended-Control-Register--EL1-?lang=en#reg_aarch64_pmecr_el1">PMECR_EL1</a>.PMEE is `0b11`, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>.PMEE is `0b01`, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.TGE is 1.

  - EL3 is not implemented or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.PMEE is `0b01`.

- EL3 if all of the following are true:

  - EL3 is implemented.

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-18-MDCR-EL3--Monitor-Debug-Configuration-Register--EL3-?lang=en#reg_aarch64_mdcr_el3">MDCR_EL3</a>.PMEE is `0b11`.

The PMU Profiling exception is *disabled* otherwise.

The pseudocode function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-36-PMUExceptionEnabled?lang=en#asl_func_pmuexceptionenabled_0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-36-PMUExceptionEnabled?lang=en#asl_func_pmuexceptionenabled_0"><code>PMUExceptionEnabled</code></a>`()` shows this.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>SCBDZ</sub>  
<div id="scbdz">

An enabled PMU Profiling exception is *masked* when any of the following are true:

- The PE is executing in Debug state.

- The PE is executing at a higher Exception level than the target Exception level of the PMU Profiling exception.

- The PE is executing at EL2, the target Exception level of the PMU Profiling exception is EL2, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-17-MDCR-EL2--Monitor-Debug-Configuration-Register--EL2-?lang=en#reg_aarch64_mdcr_el2">MDCR_EL2</a>.PMEE is not `0b11`.

- The PE is executing at the target Exception level of the PMU Profiling exception, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.PM is 1 or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-9-PMECR-EL1--Performance-Monitors-Extended-Control-Register--EL1-?lang=en#reg_aarch64_pmecr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-9-PMECR-EL1--Performance-Monitors-Extended-Control-Register--EL1-?lang=en#reg_aarch64_pmecr_el1">PMECR_EL1</a>.KPME is 0.

Otherwise an enabled PMU Profiling exception is *unmasked*.

The pseudocode function <a href="/documentation/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-37-PMUExceptionMasked?lang=en#asl_func_pmuexceptionmasked_3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-J-Architectural-Pseudocode/-Chapter-J1-A-profile-Architecture-Pseudocode/-J1-2-Pseudocode-for-AArch64-operation/-J1-2-37-PMUExceptionMasked?lang=en#asl_func_pmuexceptionmasked_3"><code>PMUExceptionMasked</code></a>`()` shows this.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PPSLS</sub>  
<div id="ppsls">

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-3-Behavior-on-overflow/-D13-3-2-Exception-based-event-profiling?lang=en#tbl_babdhfgee0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-3-Behavior-on-overflow/-D13-3-2-Exception-based-event-profiling?lang=en#tbl_babdhfgee0">Table D13-1</a> shows the PMU Profiling exception enable and masking for each Exception level. For this table, EL2 is enabled in the current Security state.

Each column in the left side of the table represents the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/Glossary?lang=en#effective_value">Effective value</a> of a control bit. Each column in the right side of the table represents an Exception level the exception is taken from. In each cell for each of these columns on each row representing a combination of control bits:

IRQ  
Means the exception is disabled and the PMU interrupt request (**PMUIRQ**) is enabled.

Dis  
Means the exception is disabled and the PMU interrupt request is disabled.

Msk  
Means the exception is enabled and masked.

ELx  
Means the exception is enabled and taken to ELx.

<div>

| MDCR_EL3 | MDCR_EL2 | HCR_EL2 | PMECR_EL1 |      | PSTATE | Taken from |     |     |     |
|----------|----------|---------|-----------|------|--------|------------|-----|-----|-----|
| PMEE     | PMEE     | TGE     | PMEE      | KPME | PM     | EL3        | EL2 | EL1 | EL0 |
| `0b00`   | `XX`     | 0       | `XX`      | `X`  | `X`    | IRQ        | IRQ | IRQ | IRQ |
| `0b00`   | `XX`     | 1       | `XX`      | `X`  | `X`    | IRQ        | IRQ | n/a | IRQ |
| `0b01`   | `0b00`   | 0       | `XX`      | `X`  | `X`    | IRQ        | IRQ | IRQ | IRQ |
| `0b01`   | `0b00`   | 1       | `XX`      | `X`  | `X`    | IRQ        | IRQ | n/a | IRQ |
| `0b01`   | `0b01`   | 0       | `0b00`    | `X`  | `X`    | IRQ        | IRQ | IRQ | IRQ |
| `0b01`   | `0b01`   | 0       | `0b10`    | `X`  | `X`    | Dis        | Dis | Dis | Dis |
| `0b01`   | `0b01`   | 0       | `0b11`    | 0    | `X`    | Msk        | Msk | Msk | EL1 |
| `0b01`   | `0b01`   | 0       | `0b11`    | 1    | 0      | Msk        | Msk | EL1 | EL1 |
| `0b01`   | `0b01`   | 0       | `0b11`    | 1    | 1      | Msk        | Msk | Msk | EL1 |
| `0b01`   | `0b01`   | 1       | `0b00`    | `X`  | `X`    | IRQ        | IRQ | n/a | IRQ |
| `0b01`   | `0b01`   | 1       | `0b10`    | `X`  | `X`    | Dis        | Dis | n/a | Dis |
| `0b01`   | `0b01`   | 1       | `0b11`    | `X`  | `X`    | Msk        | Msk | n/a | EL2 |
| `0b01`   | `0b10`   | 0       | `XX`      | `X`  | `X`    | Dis        | Dis | Dis | Dis |
| `0b01`   | `0b10`   | 1       | `XX`      | `X`  | `X`    | Dis        | Dis | n/a | Dis |
| `0b01`   | `0b11`   | 0       | `XX`      | 0    | `X`    | Msk        | Msk | EL2 | EL2 |
| `0b01`   | `0b11`   | 0       | `XX`      | 1    | 0      | Msk        | EL2 | EL2 | EL2 |
| `0b01`   | `0b11`   | 0       | `XX`      | 1    | 1      | Msk        | Msk | EL2 | EL2 |
| `0b01`   | `0b11`   | 1       | `XX`      | 0    | `X`    | Msk        | Msk | n/a | EL2 |
| `0b01`   | `0b11`   | 1       | `XX`      | 1    | 0      | Msk        | EL2 | n/a | EL2 |
| `0b01`   | `0b11`   | 1       | `XX`      | 1    | 1      | Msk        | Msk | n/a | EL2 |
| `0b10`   | `XX`     | 0       | `XX`      | `X`  | `X`    | Dis        | Dis | Dis | Dis |
| `0b10`   | `XX`     | 1       | `XX`      | `X`  | `X`    | Dis        | Dis | n/a | Dis |
| `0b11`   | `XX`     | 0       | `XX`      | 0    | `X`    | Msk        | EL3 | EL3 | EL3 |
| `0b11`   | `XX`     | 0       | `XX`      | 1    | 0      | EL3        | EL3 | EL3 | EL3 |
| `0b11`   | `XX`     | 0       | `XX`      | 1    | 1      | Msk        | EL3 | EL3 | EL3 |
| `0b11`   | `XX`     | 1       | `XX`      | 0    | `X`    | Msk        | EL3 | n/a | EL3 |
| `0b11`   | `XX`     | 1       | `XX`      | 1    | 0      | EL3        | EL3 | n/a | EL3 |
| `0b11`   | `XX`     | 1       | `XX`      | 1    | 1      | Msk        | EL3 | n/a | EL3 |

Table D13-1 PMU Profiling exception enable and masking for each Exception level

</div>

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KBPMJ</sub>  
<div id="kbpmj">

If the PMU Profiling exception is enabled and unmasked, and any of the following apply, then a PMU Profiling exception is taken asynchronously:

- An event counter \<n\> is implemented, the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters/-D13-5-1-Enabling-PMU-counters?lang=en#global_enable_control" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-5-Controlling-the-PMU-counters/-D13-5-1-Enabling-PMU-counters?lang=en#global_enable_control">global enable control</a> for the event counter is 1, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1">PMINTENSET_EL1</a>.P\<n\> is 1, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0">PMOVSSET_EL0</a>.P\<n\> is 1.

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0">PMCR_EL0</a>.E is 1, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1">PMINTENSET_EL1</a>.C is 1, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0">PMOVSSET_EL0</a>.C is 1.

- <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr">FEAT_PMUv3_ICNTR</a> is implemented, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-8-PMCR-EL0--Performance-Monitors-Control-Register?lang=en#reg_aarch64_pmcr_el0">PMCR_EL0</a>.E is 1, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-17-PMINTENSET-EL1--Performance-Monitors-Interrupt-Enable-Set-Register?lang=en#reg_aarch64_pmintenset_el1">PMINTENSET_EL1</a>.F0 is 1, and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0">PMOVSSET_EL0</a>.F0 is 1.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GMXLL</sub>  
<div id="gmxll">

The prioritization of the asynchronous PMU Profiling exception over other exceptions is <span class="small">IMPLEMENTATION DEFINED</span>, as stated by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#bkhsw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#bkhsw">R<sub>BKHSW</sub></a> in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-4-Exceptions/-D1-4-6-Asynchronous-exception-types?lang=en#beiccadh">Asynchronous exception types</a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DKCTL</sub>  
<div id="dkctl">

An unmasked and enabled PMU Profiling exception taken asynchronously is taken in finite time.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>HFTPJ</sub>  
<div id="hftpj">

When all the following are true for a value \<n\>, a PMU Profiling exception will be taken before instruction **C** completes execution:

- Instruction **A** does one of the following:

  - Directly reads <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0">PMOVSSET_EL0</a> or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-19-PMOVSCLR-EL0--Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_pmovsclr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-19-PMOVSCLR-EL0--Performance-Monitors-Overflow-Flag-Status-Clear-Register?lang=en#reg_aarch64_pmovsclr_el0">PMOVSCLR_EL0</a> and observes that bit \<n\> is 1.

  - Directly writes <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-20-PMOVSSET-EL0--Performance-Monitors-Overflow-Flag-Status-Set-Register?lang=en#reg_aarch64_pmovsset_el0">PMOVSSET_EL0</a> setting bit \<n\> to 1.

- A Context synchronization event **B** is in program order after **A**.

- **C** is the first instruction in program order after **B**.

- When **C** starts execution, the PMU Profiling exception is enabled and unmasked, and all other conditions for generating a PMU Profiling exception in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-3-Behavior-on-overflow/-D13-3-2-Exception-based-event-profiling?lang=en#kbpmj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D13-The-Performance-Monitors-Extension/-D13-3-Behavior-on-overflow/-D13-3-2-Exception-based-event-profiling?lang=en#kbpmj">R<sub>KBPMJ</sub></a> relating to bit \<n\> apply:

  - If \<n\> is the index of an implemented event counter, then these are the conditions for event counter \<n\>.

  - If \<n\> is 31, then these are the conditions for the cycle counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-2-PMCCNTR-EL0--Performance-Monitors-Cycle-Count-Register?lang=en#reg_aarch64_pmccntr_el0">PMCCNTR_EL0</a>.

  - If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_pmuv3_icntr">FEAT_PMUv3_ICNTR</a> is implemented and \<n\> is 32, then these are the conditions for the instruction counter <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-5-Performance-Monitors-registers/-D24-5-14-PMICNTR-EL0--Performance-Monitors-Instruction-Counter-Register?lang=en#reg_aarch64_pmicntr_el0">PMICNTR_EL0</a>.

  Other values of \<n\> are not applicable in this rule.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KLVCH</sub>  
<div id="klvch">

A PMU Profiling exception is taken to the exception vector at the offset associated with synchronous exceptions, even when the PMU Profiling exception is taken asynchronously.

</div>

</div>
