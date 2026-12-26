##### ​D8.2.3 Translation table base address
register

##### D8.2.3 Translation table base address register

<div class="documents-inline-definition-list">

I <sub>TLWRN</sub>  
<div id="tlwrn">

For a translation stage, the translation table base address register, <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>, holds the translation table base address of the initial lookup.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DXLKR</sub>  
<div id="dxlkr">

For a translation stage that supports two VA ranges, two translation table base address registers are required.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>HPFDM</sub>  
<div id="hpfdm">

Software can use <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.TnSZ to configure the translation stage IA size to be smaller than the supported size.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QKFFR</sub>  
<div id="qkffr">

If EL2 is disabled or not implemented, then for the stage 1 EL1&0 regime, all of the following apply:

- The translation table base address held in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> register is a PA.

- The translation table base address returned by a Table descriptor is a PA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>QSWHS</sub>  
<div id="qswhs">

If EL2 is enabled, then for all address translation stages other than stage 1 in EL1&0, all of the following apply:

- The translation table base address held in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> register is a PA.

- The translation table base address returned by a Table descriptor is a PA.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>PNHHK</sub>  
<div id="pnhhk">

If EL2 is enabled, then for stage 1 address translations in EL1&0, all of the following apply:

- The stage 1 translation table base address held in the <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> register is an IPA.

- The stage 1 translation table base address returned by a Table descriptor is an IPA.

- Accesses to stage 1 translation tables are subject to a stage 2 translation.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GYQHZ</sub>  
<div id="gyqhz">

For an address translation stage, the translation table base address in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> is defined for the supported OA size of that stage.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>SXSYL</sub>  
<div id="sxsyl">

For the VMSAv8-64 translation system, the number of {I}PA bits held in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> is determined by the granule size and OA address size. The bits used for each granule size when using the maximum OA address size of 48 bits or 52 bits are shown in the following table. Software might be required to set one or more of the low-order base address bits to zero to align the table to the table size.

<div>

| Granule size       | Maximum OA size    | Translation table base address                                                                                                                                                                                                                                                                                                                                                                                                                                                | {I}PA bits held in TTBR_ELx |
|--------------------|--------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------|
| 4KB, 16KB, or 64KB | 52 bits            | <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>\[5:2\]   | {I}PA\[51:48\]              |
| 4KB                | 48 bits or 52 bits | <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>\[47:12\] | {I}PA\[47:12\]              |
| 16KB               | 48 bits or 52 bits | <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>\[47:14\] | {I}PA\[47:14\]              |
| 64KB               | 48 bits or 52 bits | <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a>\[47:16\] | {I}PA\[47:16\]              |

Table D8-10 {I}PA bits held in TTBR_ELx

</div>

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QTPMQ</sub>  
<div id="qtpmq">

If an address translation stage uses an OA size smaller than the maximum, then the upper bits of the translation table base address in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> corresponding to the upper bits of OA size are required to be set by software to zero.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>LXTNH</sub>  
<div id="lxtnh">

If <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#tcr_elx">TCR_ELx</a>.T*n*SZ specifies an IA size that is smaller than the maximum size resolved at the initial lookup level, then more low-order <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> bits are used to hold the translation table base address.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>VPBBF</sub>  
<div id="vpbbf">

If an address translation stage uses an OA size smaller than the maximum and if the bits above the configured OA size of the translation table base address in <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> are not set to zero, then an Address size fault is generated and reports all of the following:

- A translation level 0 lookup as generating the fault, regardless of whether or not the translation stage starts with a level 0 lookup.

- The translation stage that generated the fault.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DYDPX</sub>  
<div id="dydpx">

Direct writes to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a> occur in program order relative to one another, without the need for explicit synchronization. For any one translation, all indirect reads of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr0_elx">TTBR0_ELx</a> and <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr1_elx">TTBR1_ELx</a> that are made as part of the translation observe only one point in that order of direct writes.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>RBMTM</sub>  
<div id="rbmtm">

Consistent with the general requirements for direct writes to System registers, direct writes to <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-2-Register-name-disambiguation-by-Exception-level?lang=en#ttbr_elx">TTBR_ELx</a> are not required to be observed by indirect reads until completion of a Context synchronization event.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>QBVNF</sub>  
<div id="qbvnf">

> <span class="documents-figcap"> Example D8-1 Changing translation table base address and ASID value when TCR_EL1.A1=0 </span>
>
> <div>
>
> </div>
>
> The following is an example software sequence for changing translation table base address and ASID value when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-200-TCR-EL1--Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-200-TCR-EL1--Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr_el1">TCR_EL1</a>.A1=0:
>
>     Change TTBR1 to point only at global entries
>     Change TTBR0 (includes changing the ASID)
>     Change TTBR1 to point at tables containing non-global entries
>     ISB

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>GRBLY</sub>  
<div id="grbly">

> <span class="documents-figcap"> Example D8-2 Changing translation table base address and ASID value when TCR_EL1.A1=1 </span>
>
> <div>
>
> </div>
>
> The following is an example software sequence for changing translation table base address and ASID value when <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-200-TCR-EL1--Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-200-TCR-EL1--Translation-Control-Register--EL1-?lang=en#reg_aarch64_tcr_el1">TCR_EL1</a>.A1=1:
>
>     Change TTBR0 to point to no valid entries
>     Change TTBR1 (includes changing the ASID)
>     Change TTBR0 to point at tables containing valid entries
>     ISB

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>BSFJP</sub>  
<div id="bsfjp">

For more information, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#mdsec_system_registers_relevant_to_mmu_operation" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D8-The-AArch64-Virtual-Memory-System-Architecture/-D8-1-Address-translation/-D8-1-4-The-System-registers-relevant-to-MMU-operation?lang=en#mdsec_system_registers_relevant_to_mmu_operation">System registers relevant to MMU operation</a>.

</div>

</div>
