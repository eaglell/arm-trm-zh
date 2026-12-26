#### ​G1.18 Reset into AArch32 state

#### G1.18 Reset into AArch32 state

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-6-Resets-and-power-domains?lang=en#mdsec_resets_and_power_domains" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-6-Resets-and-power-domains?lang=en#mdsec_resets_and_power_domains">Resets and power domains</a> describes the Armv8 reset model, including the defined levels of reset.

When reset is deasserted, the PE starts executing instructions in the highest implemented Exception level.

If that Exception level is using AArch32, then it starts execution:

- In Secure state, if the implementation includes EL3.

- With interrupts disabled:

  - In Hyp mode, if the highest implemented Exception level is EL2.

  - In Supervisor mode, otherwise.

> #### Note
>
> - This section describes the architectural requirements for a reset into AArch32 state. It takes no account of whether Arm licenses any particular combination of Exception levels and Execution state. For more information about the licensed combinations, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-1-Exception-levels?lang=en#beiegadj">Exception levels</a>.
>
> - The Execution state in which the highest implemented Execution level starts executing instructions on coming out of reset might be determined by a configuration input signal.

Reset returns some PE state to architecturally-defined or <span class="small">IMPLEMENTATION DEFINED</span> values, and makes other state <span class="small">UNKNOWN</span>, as described in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-18-Reset-into-AArch32-state/-G1-18-1-PE-state-on-reset-into-AArch32-state?lang=en#chdfddff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G1-The-AArch32-System-Level-Programmers--Model/-G1-18-Reset-into-AArch32-state/-G1-18-1-PE-state-on-reset-into-AArch32-state?lang=en#chdfddff">PE state on reset into AArch32 state</a>.

For more information about behavior when resetting into an Exception level using AArch32, see:

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-5-Behavior-of-caches-at-reset?lang=en#beijejbj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G4-The-AArch32-System-Level-Memory-Model/-G4-4-AArch32-cache-and-branch-predictor-support/-G4-4-5-Behavior-of-caches-at-reset?lang=en#beijejbj">Behavior of caches at reset</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-2-The-effects-of-disabling-address-translation-stages-on-VMSAv8-32-behavior/-G5-2-4-Enabling-stages-of-address-translation?lang=en#beiibddh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-2-The-effects-of-disabling-address-translation-stages-on-VMSAv8-32-behavior/-G5-2-4-Enabling-stages-of-address-translation?lang=en#beiibddh">Enabling stages of address translation</a>.

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-8-Translation-Lookaside-Buffers/-G5-8-3-TLB-behavior-at-reset?lang=en#chddbjie" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G5-The-AArch32-Virtual-Memory-System-Architecture/-G5-8-Translation-Lookaside-Buffers/-G5-8-3-TLB-behavior-at-reset?lang=en#chddbjie">TLB behavior at reset</a>.

- <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-7-Reset-and-debug?lang=en#chdecead" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H6-Debug-Reset-and-Powerdown-Support/-H6-7-Reset-and-debug?lang=en#chdecead">Reset and debug</a>.

When reset is deasserted, if the PE resets into an Exception level that is using AArch32, it is <span class="small">IMPLEMENTATION DEFINED</span> whether execution starts:

- From an <span class="small">IMPLEMENTATION DEFINED</span> address.

- If reset is into EL3 or EL1, from the low or high reset vector address, as determined by the reset value of the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-127-SCTLR--System-Control-Register?lang=en#reg_aarch32_sctlr">SCTLR</a>.V bit. This reset value can be determined by an <span class="small">IMPLEMENTATION DEFINED</span> configuration input signal.

  > #### Note
  >
  > This option might be implemented for compatibility with earlier versions of the architecture.

Software might be able to identify the reset address:

- If reset is into EL3, by reading the reset value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar">MVBAR</a>. That is, after coming out of reset, by reading <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-115-MVBAR--Monitor-Vector-Base-Address-Register?lang=en#reg_aarch32_mvbar">MVBAR</a> before the boot software has updated it. It is <span class="small">IMPLEMENTATION DEFINED</span> whether this discovery mechanism is supported.

- If reset is into EL2 or EL1, by reading <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar">RVBAR</a>. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar">RVBAR</a> can only be implemented at the highest implemented Exception level, and only if that Exception level is not EL3.

If <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar">RVBAR</a> is not implemented, and at all Exception levels other than the highest implemented Exception level, the encoding for <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-125-RVBAR--Reset-Vector-Base-Address-Register?lang=en#reg_aarch32_rvbar">RVBAR</a> is <span class="small">UNDEFINED</span>.

The Arm architecture does not define any way of returning to a previous Execution state from a reset.
