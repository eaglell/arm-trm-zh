##### ​G5.8.4 TLB lockdown

##### G5.8.4 TLB lockdown

The Arm architecture recognizes that any TLB lockdown scheme is heavily dependent on the microarchitecture, making it inappropriate to define a common mechanism across all implementations. This means that:

- The architecture does not require TLB lockdown support.

- If TLB lockdown support is implemented, the lockdown mechanism is <span class="small">IMPLEMENTATION DEFINED</span>. However, key properties of the interaction of lockdown with the architecture must be documented as part of the implementation documentation.

This means that:

- The TLB Type Register, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-161-TLBTR--TLB-Type-Register?lang=en#reg_aarch32_tlbtr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-161-TLBTR--TLB-Type-Register?lang=en#reg_aarch32_tlbtr">TLBTR</a>, does not define the lockdown scheme in use.

- In AArch32 state, a region of the {`coproc` == `0b1111`, `CRn` == `c10`} encodings is reserved for <span class="small">IMPLEMENTATION DEFINED</span> TLB functions, such as TLB lockdown functions. The reserved encodings are those with:

  - `<CRm>` == {c0, c1, c4, c8}.

  - All values of `<opc2>` and `<opc1>`.

An implementation might use some of the {`coproc` == `0b1111`, `CRn` == `c10`} encodings that are reserved for <span class="small">IMPLEMENTATION DEFINED</span> TLB functions to implement additional TLB control functions. These functions might include:

- Unlock all locked TLB entries.

- Prefetch into a specific level of TLB. This is beyond the scope of the `PLI` and `PLD` hint instructions.

The inclusion of EL2 in an implementation does not affect the TLB lockdown requirements. However, in an implementation that includes EL2, exceptions generated as a result of TLB lockdown when executing in a Non-secure PL1 mode or in Non-secure User mode can be routed to either:

- Non-secure Abort mode, using the Non-secure Data Abort exception vector.

- Hyp mode, using the Hyp Trap exception vector.

For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-65-HCR--Hyp-Configuration-Register?lang=en#reg_aarch32_hcr">HCR</a>.
