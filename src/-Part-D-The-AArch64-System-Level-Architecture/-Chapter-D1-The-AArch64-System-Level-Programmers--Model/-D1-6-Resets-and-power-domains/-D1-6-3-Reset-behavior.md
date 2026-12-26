##### ​D1.6.3 Reset behavior

##### D1.6.3 Reset behavior

<div class="documents-inline-definition-list">

I <sub>TWYCF</sub>  
<div id="twycf">

Immediately after a reset, much of the PE state is architecturally <span class="small">UNKNOWN</span>. However, some of the PE state is defined, see the individual register descriptions for more information. The state that is reset to known values is sufficient to permit predictable initial execution at the highest Exception level, such that this execution is then capable of initializing the remaining state of the system where necessary before use.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>JYLQV</sub>  
<div id="jylqv">

When a Cold or Warm reset is asserted, all of the following occur:

- The PE enters the highest implemented Exception level.

- The stack pointer for the highest implemented Exception level, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sp_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#sp_elx">SP_ELx</a>, is selected.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>ZBHGJ</sub>  
<div id="zbhgj">

When a Cold or Warm reset is deasserted, execution starts at an <span class="small">IMPLEMENTATION DEFINED</span> address, anywhere in the *Physical Address* (PA) range. The RVBAR associated with the highest implemented Exception level <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-167-RVBAR-EL1--Reset-Vector-Base-Address-Register--if-EL2-and-EL3-not-implemented-?lang=en#reg_aarch64_rvbar_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-167-RVBAR-EL1--Reset-Vector-Base-Address-Register--if-EL2-and-EL3-not-implemented-?lang=en#reg_aarch64_rvbar_el1">RVBAR_EL1</a>, <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-168-RVBAR-EL2--Reset-Vector-Base-Address-Register--if-EL3-not-implemented-?lang=en#reg_aarch64_rvbar_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-168-RVBAR-EL2--Reset-Vector-Base-Address-Register--if-EL3-not-implemented-?lang=en#reg_aarch64_rvbar_el2">RVBAR_EL2</a>, or <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-169-RVBAR-EL3--Reset-Vector-Base-Address-Register--if-EL3-implemented-?lang=en#reg_aarch64_rvbar_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-169-RVBAR-EL3--Reset-Vector-Base-Address-Register--if-EL3-implemented-?lang=en#reg_aarch64_rvbar_el3">RVBAR_EL3</a>, holds the address at which the PE starts execution.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QSCPY</sub>  
<div id="qscpy">

When a Cold or Warm reset is deasserted, the <span class="small">IMPLEMENTATION DEFINED</span> address from which the PE starts execution is typically set either by a hardwired configuration of the PE or by configuration input signals.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>RRJLM</sub>  
<div id="rrjlm">

When a Warm reset is asserted, all of the following are architecturally <span class="small">UNKNOWN</span>:

- All general-purpose, SVE, SIMD, and floating-point registers.

- The global exclusive monitor for the PE.

- The local exclusive monitor for the PE.

- System and Special-purpose registers with a reset value of architecturally <span class="small">UNKNOWN</span>.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>KWHDG</sub>  
<div id="kwhdg">

When a Cold or Warm reset is asserted, PSTATE.{SS, IL, nRW, EL, SP, D, A, I, F, DIT, EXLOCK, ZA, SM, PACM, UINJ} fields are set to known values.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>BGSHC</sub>  
<div id="bgshc">

When a Cold or Warm reset is asserted, the TLBs and caches are in an <span class="small">IMPLEMENTATION DEFINED</span> state.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XNNNH</sub>  
<div id="xnnnh">

When a Cold or Warm reset has been asserted and before the memory management system is enabled, the TLBs, caches or both might need to be invalidated by <span class="small">IMPLEMENTATION DEFINED</span> invalidation sequences.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TZHFZ</sub>  
<div id="tzhfz">

When a Cold or Warm reset has been asserted and before Normal memory accesses are permitted to be Cacheable, the TLBs, caches or both might need to be invalidated by <span class="small">IMPLEMENTATION DEFINED</span> invalidation sequences.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>KMCGN</sub>  
<div id="kmcgn">

If <span class="small">IMPLEMENTATION DEFINED</span> resets are implemented, each <span class="small">IMPLEMENTATION DEFINED</span> reset can treat the cache and TLB state differently.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TJGFQ</sub>  
<div id="tjgfq">

If <span class="small">IMPLEMENTATION DEFINED</span> resets are implemented, for each <span class="small">IMPLEMENTATION DEFINED</span> reset, the TLBs, caches, or both might require a different <span class="small">IMPLEMENTATION DEFINED</span> invalidation sequence.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>PHDMZ</sub>  
<div id="phdmz">

The <span class="small">IMPLEMENTATION DEFINED</span> invalidation sequence might be a NOP.

</div>

</div>

###### D1.6.3.1 External debug access to registers in reset

<div class="documents-inline-definition-list">

R <sub>VFMKQ</sub>  
<div id="vfmkq">

If External Debug reset is asserted, for each register that can be accessed by the external debug interface, a register access by the external debug interface has one of the following <span class="small">IMPLEMENTATION DEFINED</span> results:

- The external debug interface can access the register, and the access result is <span class="small">IMPLEMENTATION DEFINED</span>.

- The external debug interface cannot access the register.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QHHMQ</sub>  
<div id="qhhmq">

If either a Cold or Warm reset is asserted, accesses of registers or register fields might be direct accesses or indirect side-effects of an access.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>YKRBF</sub>  
<div id="ykrbf">

If either a Cold or Warm reset is asserted, external debug interface accesses of a register or register field have the following effects:

<div>

| Access | Register or register field reset behavior | Effect on register or register field                                                                        |
|--------|-------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Write  | Reset by the reset signal                 | Set to <span class="small">CONSTRAINED UNPREDICTABLE</span> choice of the reset value or the value written. |
| Write  | Not reset by the reset signal             | Set to the value written.                                                                                   |
| Read   | Reset by the reset signal                 | Returns an <span class="small">UNKNOWN</span> value.                                                        |
| Read   | Not reset by the reset signal             | Returns the value of the register or register field.                                                        |

</div>

</div>

</div>
