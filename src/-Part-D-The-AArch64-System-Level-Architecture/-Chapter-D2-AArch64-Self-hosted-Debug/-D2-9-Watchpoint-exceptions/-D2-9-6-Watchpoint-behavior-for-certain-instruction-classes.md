##### ​D2.9.6 Watchpoint behavior for certain
instruction classes

##### D2.9.6 Watchpoint behavior for certain instruction classes

Under normal operating conditions, the following do not generate Watchpoint exceptions:

- Instruction cache maintenance instructions.

- Address translation instructions.

- TLB maintenance instructions.

- Prefetch memory instructions.

- All data cache maintenance instructions except `DC IVAC.`

> #### Note
>
> Despite their mnemonics, the <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-40-DC-ZVA--Data-Cache-Zero-by-VA?lang=en#reg_aarch64_dc_zva">DC ZVA</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-31-DC-GVA--Data-Cache-set-Allocation-Tag-by-VA?lang=en#reg_aarch64_dc_gva">DC GVA</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-32-DC-GZVA--Data-Cache-set-Allocation-Tags-and-Zero-by-VA?lang=en#reg_aarch64_dc_gzva">DC GZVA</a> instructions are not data cache maintenance instructions.

However, the debug architecture allows for <span class="small">IMPLEMENTATION DEFINED</span> controls, such as those in ACTLR registers, to enable watchpoints on an <span class="small">IMPLEMENTATION DEFINED</span> subset of these instructions. Whether a watchpoint treats the instruction as a load or a store, and the access size of instruction cache, address translation, and TLB operations are <span class="small">IMPLEMENTATION DEFINED</span>.

The access size of the <span class="small">IMPLEMENTATION DEFINED</span> instruction cache, address translation, and TLB operations which generate Watchpoint exceptions are <span class="small">IMPLEMENTATION DEFINED</span>.

See also the following subsections:

<div>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#bcgjgafi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#bcgjgafi">Watchpoint behavior on accesses by Store-Exclusive instructions</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#bcgggfdg" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#bcgggfdg">Watchpoint behavior on accesses by the DC IVAC instruction and the DC ZVA, DC GVA, and DC GZVA instructions</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#cegbhhifb7" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#cegbhhifb7">Watchpoint behavior on accesses by SVE and SME instructions</a>

- <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#babddfieh6" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#babddfieh6">Watchpoint behavior on accesses by Allocation tag load and store instructions</a>

</div>

###### D2.9.6.1 Watchpoint behavior on accesses by Store-Exclusive instructions

If a watchpoint matches on a data access caused by a Store-Exclusive instruction, then:

- If the store fails because an Exclusives monitor does not permit it, it is <span class="small">IMPLEMENTATION DEFINED</span> whether the watchpoint generates a Watchpoint exception.

- Otherwise, the watchpoint generates a Watchpoint exception.

###### D2.9.6.2 Watchpoint behavior on accesses by the DC IVAC instruction and the DC ZVA, DC GVA, and DC GZVA instructions

`DC ZVA`, `DC GVA` and `DC GZVA` operations can generate Watchpoint exceptions.

If <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-38-DC-IVAC--Data-or-unified-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_ivac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-3-A64-System-instructions-for-cache-maintenance/-C5-3-38-DC-IVAC--Data-or-unified-Cache-line-Invalidate-by-VA-to-PoC?lang=en#reg_aarch64_dc_ivac">DC IVAC</a> is not treated as a `NOP`, it can generate Watchpoint exceptions.

`DC IVAC`, `DC ZVA`, `DC GZVA` and `DC GVA` operations are treated as data stores by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-3-Debug-System-registers/-D24-3-11-DBGWCR-n--EL1--Debug-Watchpoint-Control-Registers--n---0---63?lang=en#reg_aarch64_dbgwcrn_el1">DBGWCR&lt;n&gt;_EL1</a>.LSC.

> #### Note
>
> For the size of data accesses performed by the `DC IVAC` instruction and the `DC ZVA` instruction, see <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-5-Watchpoint-data-address-comparisons?lang=en#bcgfghff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-5-Watchpoint-data-address-comparisons?lang=en#bcgfghff">Watchpoint data address comparisons</a>. The size of all data accesses must be considered because watchpoints can be programmed to match on individual bytes.

###### D2.9.6.3 Watchpoint behavior on accesses by SVE and SME instructions

<div class="documents-inline-definition-list">

R <sub>ZRWTZ</sub>  
<div id="zrwtz">

For SVE predicated vector load or store instructions which are not First-fault vector loads or Non-fault vector loads, when the instruction performs a non-speculative single-copy atomic access matching a configured watchpoint due to an *Active element*, a Watchpoint exception is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>GLRCD</sub>  
<div id="glrcd">

For SVE predicated non-contiguous vector load or store instructions, if the instruction performs an access due to an *Inactive element*, a Watchpoint exception is not generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>DYGMS</sub>  
<div id="dygms">

For SVE Non-fault vector load instructions, when the instruction performs an access, a Watchpoint exception is not generated other than as permitted by <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#lvlyv" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D2-AArch64-Self-hosted-Debug/-D2-9-Watchpoint-exceptions/-D2-9-6-Watchpoint-behavior-for-certain-instruction-classes?lang=en#lvlyv">R<sub>LVLYV</sub></a>.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LKKQG</sub>  
<div id="lkkqg">

For SVE Non-fault vector load instructions, when the instruction performs a non-speculative single-copy atomic access matching a configured watchpoint due to an *Active element*, the access is reported in the FFR.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>TLSCX</sub>  
<div id="tlscx">

For SVE First-fault vector load instructions, when the instruction performs a non-speculative single-copy atomic access matching a configured watchpoint due to the *First active element*, a *Watchpoint event* is generated.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>XBBLW</sub>  
<div id="xbblw">

For SVE First-fault vector load instructions, when the instruction performs a non-speculative single-copy atomic access matching a configured watchpoint due to an *Active element* that is not the *First active element*, a Watchpoint exception is not generated and the access is reported in the FFR.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>CKZFP</sub>  
<div id="ckzfp">

Watchpoints are not a mechanism for preventing access to memory.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>ZHXGG</sub>  
<div id="zhxgg">

For SVE Non-fault and First-fault vector load instructions that do not generate a Watchpoint exception, an access that matches a configured watchpoint can return the data and set the appropriate FFR elements to FALSE.

</div>

</div>

<div class="documents-inline-definition-list">

D <sub>TDYYR</sub>  
<div id="tdyyr">

A *relaxed watchpoint access* is a memory access or set of contiguous memory accesses generated by any of:

- SIMD&FP load/store instruction when the PE is in Streaming SVE mode.

- SVE contiguous vector load/store instruction.

- SME load/store instruction.

</div>

</div>

<div class="documents-inline-definition-list">

R <sub>LVLYV</sub>  
<div id="lvlyv">

If all the following are true for a *relaxed watchpoint access*, then it is <span class="small">CONSTRAINED UNPREDICTABLE</span> whether or not a watchpoint is triggered:

- The watchpoint matches a range where the lowest accessed address is rounded down to the nearest multiple of 16 bytes and the highest accessed address is rounded up to the nearest multiple of 16 bytes minus 1.

- The watchpoint does not match the range of the original access or set of contiguous accesses.

- Either the watchpoint generates a Watchpoint exception, or <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_edhsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-10-The-Armv8-9-architecture-extension?lang=en#feat_feat_edhsr">FEAT_EDHSR</a> is implemented.

</div>

</div>

<div class="documents-inline-definition-list">

I <sub>YVSFL</sub>  
<div id="yvsfl">

If a Watchpoint exception is triggered by a match on a rounded access address range that would not have been triggered by the original access address range, then this may report a false-positive match. The debugger should attempt to detect and step over false-positive matches. The architecture does not permit missed, or false-negative matches.

</div>

</div>

###### D2.9.6.4 Watchpoint behavior on accesses by Allocation tag load and store instructions

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte">FEAT_MTE</a> is implemented, an instruction that loads or stores an Allocation Tag is considered a load or store to each location in the associated Tag Granule for the purpose of triggering Watchpoint exceptions.
