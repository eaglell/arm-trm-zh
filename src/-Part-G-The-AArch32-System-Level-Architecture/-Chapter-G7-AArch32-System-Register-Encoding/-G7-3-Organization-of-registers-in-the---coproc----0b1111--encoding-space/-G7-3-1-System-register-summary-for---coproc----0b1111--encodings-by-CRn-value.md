##### ​G7.3.1 System register summary for (
coproc == 0b1111) encodings by CRn
value

##### G7.3.1 System register summary for ( `coproc` == `0b1111`) encodings by CRn value

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#fig_cbhfcdbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#fig_cbhfcdbi">Figure G7-1</a> summarizes the grouping of the System registers in the (`coproc` == `0b1111`) encoding space, for an AArch32 VMSA implementation, by the value of `CRn` used for a 32-bit access to the register.

<div id="fig_cbhfcdbi" class="documents-fignone">

<div>

<span class="documents-figcap">Figure G7-1 AArch32 System register groupings for (coproc == 0b1111), for 32-bit registers</span>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a761?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a761" alt="AArch32 System register groupings for (coproc == 0b1111), for 32-bit registers" />

</div>

> #### Note
>
> For the System registers in the (`coproc` == `0b1111`) encoding space, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#fig_cbhfcdbi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#fig_cbhfcdbi">Figure G7-1</a> gives only an overview of the assigned encodings for 32-bit registers for each of the `CRn` values `c0` - `c15`. For more information, see:
>
> - The full list of registers in the (`coproc` == `0b1111`) encoding space, in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#babdafjj" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#babdafjj">Full list of AArch32 VMSA System registers in the ( coproc == <code>0b1111</code> ) encoding space</a>, for the definition of the assigned and unassigned encodings for that register.
>
> - The register definitions in <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions?lang=en#autogen_registers_aarch32">AArch32 System Register Descriptions</a> for any dependencies on the implemented Exception levels.

In general, System register accesses using an unallocated set of {`CRn`, `opc1`, `CRm`, `opc2`} values are <span class="small">UNDEFINED</span>. <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#cihbdhjc" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#cihbdhjc">Behavior of AArch32 VMSA System registers with ( coproc == <code>0b1111</code>, CRn == c0)</a> described the only exceptions to this rule.

The 32-bit System registers with (`coproc` == `0b1111`, CRn == c15), and the corresponding 64-bit System registers, are reserved for <span class="small">IMPLEMENTATION DEFINED</span> registers. For more information, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#cihjifef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#cihjifef">Reserved encodings in the AArch32 VMSA System register ( coproc == <code>0b1111</code> ) space</a>.

###### G7.3.1.1 The HSTR.Tn trap on ( `coproc` == `0b1111`) System registers

When the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr">HSTR</a>.T*n* is 1, Non-secure PL1 accesses to System registers in the (`coproc` == `0b1111`) encoding space using a `CRn` or `CRm` value that corresponds to the value of T*n* are trapped to EL2, even if the encoding is <span class="small">UNDEFINED</span> when the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr">HSTR</a>.T*n* is 0. This applies:

- For 32 bit register accesses when the value of `Rn` in the `MCR` or `MRC` instruction corresponds to T*n*.

- For 64 bit register accesses when the value of `Rm` in the `MCRR` or `MRRC` instruction corresponds to T*n*.

If there are matching System register encodings that are accessible from Non-secure EL0 then those accesses are also trapped to EL2 when the value of <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-75-HSTR--Hyp-System-Trap-Register?lang=en#reg_aarch32_hstr">HSTR</a>.T*n* is 1.

###### G7.3.1.2 Behavior of AArch32 VMSA System registers with ( `coproc` == `0b1111`, CRn == c0)

In the (`coproc` == `0b1111`) encoding space, the 32-bit System registers with (`CRn` == `c0`) provide device and feature identification.

<a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#tbl_cihcefac" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-2-Full-list-of-AArch32-VMSA-System-registers-in-the---coproc----0b1111--encoding-space?lang=en#tbl_cihcefac">Table G7-3</a> shows all of the architecturally required System registers with {`coproc` == `0b1111`, `CRn` == `c0`}. The behavior of 32-bit System register encodings in this group that are not shown in the table, and encodings that are part of an unimplemented Exception level, depends on the value of `opc1`, and possibly on the value of `CRm` and `opc2`, as follows:

`opc1` == 0  
All write accesses to the encodings are <span class="small">UNDEFINED</span>.

For read accesses:

- Encodings with `CRm` \>= 8 are <span class="small">UNDEFINED</span>.

- The following encodings return an <span class="small">UNKNOWN</span> value:

  - `CRm` == 3, `opc2` == {0, 1, 2}.

  - `CRm` == {4, 6, 7}, `opc2` == {0, 1}.

  - `CRm` == 5, `opc2` == {0, 1, 4, 5}.

- All other encodings are <span class="small">RES0</span>.

`opc1` \> 0  
All accesses to the encodings are <span class="small">UNDEFINED</span>.

See also <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#babjiajb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#babjiajb">Accesses to unallocated encodings in the ( coproc == <code>0b111x</code> ) encoding space</a>.

> #### Note
>
> Some of these registers were previously described as being part of the CPUID identification scheme, see <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#chdjeibi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-1-About-the-AArch32-System-registers/-G8-1-2-General-behavior-of-System-registers?lang=en#chdjeibi">The CPUID identification scheme</a>.

###### G7.3.1.3 Reserved encodings in the AArch32 VMSA System register ( `coproc` == `0b1111`) space

AArch32 state reserves a number of regions in the (coproc == `0b1111`) encoding space for <span class="small">IMPLEMENTATION DEFINED</span> System registers. These reservations are defined in terms of the encoding of 32-bit accesses to the System register encoding space. That is, they are defined by the reserved 32-bit {`CRn`, `opc1`, `CRm`, `opc2`} encodings.

Reserved encodings that do not have an <span class="small">IMPLEMENTATION DEFINED</span> function are <span class="small">UNDEFINED</span>.

The following subsections give more information about these reserved encodings:

<div>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdbgaff" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdbgaff">Reserved 32-bit encodings with { <code>coproc</code> == <code>0b1111</code>, <code>CRn</code> == <code>c9</code>}</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdjaaaf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdjaaaf">Reserved 32-bit encodings with { <code>coproc</code> == <code>0b1111</code>, <code>CRn</code> == <code>c10</code>}</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdibbdf" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdibbdf">Reserved 32-bit encodings with { <code>coproc</code> == <code>0b1111</code>, <code>CRn</code> == <code>c11</code>}</a>

- <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdjahab" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G7-AArch32-System-Register-Encoding/-G7-3-Organization-of-registers-in-the---coproc----0b1111--encoding-space/-G7-3-1-System-register-summary-for---coproc----0b1111--encodings-by-CRn-value?lang=en#chdjahab">Reserved 32-bit encodings with { <code>coproc</code> == <code>0b1111</code>, <code>CRn</code> == <code>c15</code>}</a>

</div>

**G7.3.1.3.1 Reserved 32-bit encodings with { `coproc` == `0b1111`, `CRn` == `c9`}**

In the AArch32 encoding space, for 32-bit encodings with {`coproc` == `0b1111`, `CRn` == `c9`}, the following encodings are reserved for <span class="small">IMPLEMENTATION DEFINED</span> purposes:

- Encodings with {`coproc` == `0b1111`, `CRn` == `c9`, `opc1` == {0 - 7}, `opc2`== {0 - 7}, `CRm` == {`c0` - `c2`, `c5` - `c8`}} are reserved for <span class="small">IMPLEMENTATION DEFINED</span> branch predictor, cache, and TCM operations.

- Encodings with {`coproc` == `0b1111`, `CRn` == `c9`, `opc1` == {0 - 7}, `opc2`== {0 - 7}, `CRm` == `c15` } are reserved for <span class="small">IMPLEMENTATION DEFINED</span> performance monitors.

  > #### Note
  >
  > These are distinct from the <span class="small">OPTIONAL</span> Arm Performance Monitors Extension, the registers for which use the encoding space {`coproc` == `0b1111`, `CRn` == `c9`, `opc1` == {0 - 7}, `opc2`== {0 - 7}, `CRm` == {`c12` - `c14`}}.

**G7.3.1.3.2 Reserved 32-bit encodings with { `coproc` == `0b1111`, `CRn` == `c10`}**

In the AArch32 encoding space, for 32-bit encodings with {`coproc` == `0b1111`, `CRn` == `c10`}, the following encodings are reserved for <span class="small">IMPLEMENTATION DEFINED</span> purposes:

- Encodings with {`coproc` == `0b1111`, `CRn` == `c10`, `opc` == {0 - 7}, `CRm` == {`c0`, `c1`, `c4`, `c8`}} are reserved for <span class="small">IMPLEMENTATION DEFINED</span> TLB lockdown operations.

**G7.3.1.3.3 Reserved 32-bit encodings with { `coproc` == `0b1111`, `CRn` == `c11`}**

In the AArch32 encoding space, for 32-bit encodings with {`coproc` == `0b1111`, `CRn` == `c11`}, the following encodings are reserved for <span class="small">IMPLEMENTATION DEFINED</span> purposes:

- Encodings with {`coproc` == `0b1111`, `CRn` == `c11`, `opc` == {0 - 7}, `CRm` == {`c0` - `c8`, `c15`}} are reserved for <span class="small">IMPLEMENTATION DEFINED</span> DMA operations for TCM access.

The remainder of the AArch32 {`coproc` == `0b1111`, `CRn` == `c11`} encoding space is <span class="small">UNDEFINED</span>.

**G7.3.1.3.4 Reserved 32-bit encodings with { `coproc` == `0b1111`, `CRn` == `c15`}**

The AArch32 System register encodings are reserved with (`coproc` == `0b1111`, `CRn` == `c15`) for <span class="small">IMPLEMENTATION DEFINED</span> purposes, and there are no restrictions on the use of these encodings. The documentation of the Arm implementation must describe fully any registers implemented in the {`coproc` == `0b1111`, `CRn` == `c15`} encoding space. Normally, for processor implementations by Arm, this information is included in the *Technical Reference Manual* for the processor.

Typically, an implementation uses the {`coproc` == `0b1111`, `CRn` == `c15`} encodings to provide test features, and any required configuration options that are not covered by this Manual.

This reservation means that the AArch32 64-bit encodings with {`coproc` == `0b1111`, `CRm` == `c15`} are also reserved for <span class="small">IMPLEMENTATION DEFINED</span> purposes, without any restrictions on the use of these encodings.
