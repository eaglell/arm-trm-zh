##### ​D2.9.3 Watchpoint types and linking of
watchpoints

##### D2.9.3 Watchpoint types and linking of watchpoints

When a debugger programs a watchpoint, it must program that watchpoint so that:

- It is either:

  - Used in isolation. In this case, the watchpoint is called an *Unlinked watchpoint*.

  - Linked to a breakpoint with linking enabled. In this case, the watchpoint is called a *Linked watchpoint*.

- And is either:

  - An address match watchpoint.

  - An address mismatch watchpoint.

When a Linked watchpoint links to an Address matching breakpoint with linking enabled, the Linked watchpoint generates a Watchpoint exception only if the address of the instruction that made the matching access was executed from a specific address or in range of addresses.

When a Linked watchpoint links to a Context matching breakpoint with linking enabled, or a Linked watchpoint links to a Linked Address matching breakpoint with linking enabled that links to a Context matching breakpoint with linking enabled, the Linked watchpoint generates a Watchpoint exception only if the PE is in a particular context when the data address match occurs.

> <span class="documents-figcap"> Example D2-3 Linking a watchpoint and an Address matching breakpoint </span>
>
> <div>
>
> </div>
>
> For example, a debugger might:
>
> 1.  Program watchpoint number one with a data address.
>
> 2.  Program breakpoint number five to be a *Linked VMID Match breakpoint*.
>
> 3.  Link the watchpoint and the breakpoint together. A Watchpoint exception is generated only if both the data address matches and the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#chdhaiiai3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-16-Translation-Lookaside-Buffers/-D8-16-3-Use-of-ASIDs-and-VMIDs-to-reduce-TLB-maintenance-requirements?lang=en#chdhaiiai3">VMID</a> matches.

###### D2.9.3.1 Rules for linking watchpoints

The rules for watchpoint linking are as follows:

- Only Linked watchpoints can be linked.

- A Linked watchpoint can be linked to any breakpoint with linking enabled.

- A Linked watchpoint can link to any type of breakpoint with linking enabled. The *Linked Breakpoint Number* field, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1">DBGWCR&lt;n&gt;_EL1</a>.{LBNX, LBN}, for the Linked watchpoint specifies the particular breakpoint that the Linked watchpoint links to, and:

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1">DBGWCR&lt;n&gt;_EL1</a>.{SSCE, SSC, HMC, PAC} for the Linked watchpoint defines the execution conditions that the watchpoint generates Watchpoint exceptions for. See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-4-Execution-conditions-for-which-a-watchpoint-generates-Watchpoint-exceptions?lang=en#bcggchfb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-4-Execution-conditions-for-which-a-watchpoint-generates-Watchpoint-exceptions?lang=en#bcggchfb">Execution conditions for which a watchpoint generates Watchpoint exceptions</a>.

  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgbcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-2-DBGBCR-n--EL1--Debug-Breakpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgbcrn_el1">DBGBCR&lt;n&gt;_EL1</a>.{SSCE, SSC, HMC, PMC} for the breakpoint with linking enabled are ignored.

- A Linked watchpoint cannot link to another watchpoint. The {LBNX, LBN} fields always specify a breakpoint.

- If any of the following apply, then the behavior of the Linked watchpoint is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

  - The Linked watchpoint is linked to a breakpoint that does not support linking.

  - <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able">FEAT_ABLE</a> is not implemented and the Linked watchpoint is linked to a breakpoint that is not context aware.

  - <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_able">FEAT_ABLE</a> is not implemented and the Linked watchpoint is linked to an Address matching breakpoint.

  - The Linked watchpoint is linked to an unimplemented breakpoint.

  - The Linked watchpoint or Linked breakpoint is linked to a breakpoint that does not have linking enabled.

  See <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-7-Watchpoint-usage-constraints?lang=en#bcgjdcfj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-7-Watchpoint-usage-constraints?lang=en#bcgjdcfj">Watchpoint usage constraints</a>.

- If the access is due to a System register access instruction executed at EL1 and transformed into a memory access by the mechanism described in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-6-Enhanced-support-for-nested-virtualization?lang=en#mdsec_enhanced_support_for_nested_virtualization" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-14-Nested-virtualization/-D8-14-6-Enhanced-support-for-nested-virtualization?lang=en#mdsec_enhanced_support_for_nested_virtualization">Enhanced support for nested virtualization</a>, and the watchpoint is linked to a Context matching breakpoint with linking enabled, or a Linked Address matching breakpoint with linking enabled that is linked to a Context matching breakpoint with linking enabled, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether there is a watchpoint match.

- Multiple Linked watchpoints can link to a single breakpoint with linking enabled.

  > #### Note
  >
  > Multiple Address breakpoints can also link to a single breakpoint with linking enabled. <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-8-Breakpoint-exceptions?lang=en#bcggeabj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-8-Breakpoint-exceptions?lang=en#bcggeabj">Breakpoint exceptions</a> describes breakpoints.

- If an instruction address generates a breakpoint match for more than one enabled Address matching breakpoint with linking enabled, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether Watchpoint exceptions and debug events are generated.

<!-- -->

<!-- -->

<a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-8-Breakpoint-exceptions/-D2-8-3-Breakpoint-types-and-linking-of-breakpoints?lang=en#fig_bcghffhg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-8-Breakpoint-exceptions/-D2-8-3-Breakpoint-types-and-linking-of-breakpoints?lang=en#fig_bcghffhg">Figure D2-1</a> shows an example of permitted watchpoint linking.
