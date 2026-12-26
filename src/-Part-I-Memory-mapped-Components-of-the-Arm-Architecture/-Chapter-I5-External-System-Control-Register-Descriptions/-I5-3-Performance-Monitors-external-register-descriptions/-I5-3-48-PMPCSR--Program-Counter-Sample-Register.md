##### ​I5.3.48
PMPCSR, Program Counter Sample Register

##### I5.3.48 PMPCSR, Program Counter Sample Register

The PMPCSR characteristics are:

Purpose  
PC Sample-based Profiling Extension register that holds a sampled instruction address value.

<!-- -->

Configuration  
This register is present only when FEAT_PMUv3_EXT is implemented and FEAT_PCSRv8p2 is implemented. Otherwise, direct accesses to PMPCSR are <span class="small">RES0</span>.

PMPCSR is in the Core power domain.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-1-The-Armv8-0-architecture-extension?lang=en#feat_feat_pmuv3_ext32">FEAT_PMUv3_EXT32</a> is implemented, support for 64-bit atomic reads is <span class="small">IMPLEMENTATION DEFINED</span>. If 64-bit atomic reads are implemented, a 64-bit read of PMPCSR has the same side-effect as a 32-bit read of PMPCSR\[31:0\] followed by a 32-bit read of PMPCSR\[63:32\], returning the combined value. For example, if the PE is in Debug state, then a 64-bit atomic read returns bits\[31:0\] == `0xFFFFFFFF` and bits\[63:32\] <span class="small">UNKNOWN</span>.

<!-- -->

Attributes  
PMPCSR is a 64-bit register.

###### Field descriptions

<div id="pmu_pmpcsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898f2?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898f2" />

</div>

<span id="fieldset_pmu_pmpcsr_fieldset_0_ns">NS, bit \[63\]</span>  
<span id="field_pmu_pmpcsr_fieldset_0_ns_ns">When FEAT_RME is implemented:</span>  
Together with the NSE field, indicates the Security state that is associated with the most recent PMPCSR sample or, when it is read as a single atomic 64-bit read, the current PMPCSR sample.

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

<span id="field_PMU_PMPCSR_fieldset_0_NS_NS">Otherwise:</span>  
Non-secure state sample. Indicates the Security state that is associated with the most recent PMPCSR sample or, when it is read as a single atomic 64-bit read, the current PMPCSR sample.

If EL3 is not implemented, this bit indicates the Effective value of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegceecb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegceecb">SCR</a>.NS.

| **NS** | **Meaning**                      |
|--------|----------------------------------|
| `'0'`  | Sample is from Secure state.     |
| `'1'`  | Sample is from Non-secure state. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_pmu_pmpcsr_fieldset_0_el">EL, bits \[62:61\]</span>  
Exception level status sample. Indicates the Exception level that is associated with the most recent PMPCSR sample or, when it is read as a single atomic 64-bit read, the current PMPCSR sample.

| **EL** | **Meaning**         |
|--------|---------------------|
| `'00'` | Sample is from EL0. |
| `'01'` | Sample is from EL1. |
| `'10'` | Sample is from EL2. |
| `'11'` | Sample is from EL3. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_pmu_pmpcsr_fieldset_0_reserved">Bit \[60\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_pmu_pmpcsr_fieldset_0_nse">NSE, bit \[59\]</span>  
<span id="field_pmu_pmpcsr_fieldset_0_nse_nse">When FEAT_RME is implemented:</span>  
Together with the NS field, indicates the Security state that is associated with the most recent PMPCSR sample or, when it is read as a single atomic 64-bit read, the current PMPCSR sample.

For a description of the values derived by evaluating NS and NSE together, see PMPCSR.NS.

<span id="field_pmu_pmpcsr_fieldset_0_nse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_PMU_PMPCSR_fieldset_0_Reserved">Bits \[58:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_pmu_pmpcsr_fieldset_0_pcsample55_32">PCSample\[55:32\], bits \[55:32\]</span>  
Bits\[55:32\] of the sampled instruction address value. The translation regime that PMPCSR samples can be determined from PMPCSR.{NS,EL}.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_pmu_pmpcsr_fieldset_0_pcsample31_0">PCSample\[31:0\], bits \[31:0\]</span>  
Bits\[31:0\] of the sampled instruction address value.

PMPCSR\[31:0\] reads as `0xFFFFFFFF` when any of the following are true:

- The PE is in Debug state.
- PC Sample-based profiling is prohibited.

If a branch instruction has retired since the PE left reset state, then the first read of PMPCSR\[31:0\] is permitted but not required to return `0xFFFFFFFF`.

PMPCSR\[31:0\] reads as an <span class="small">UNKNOWN</span> value when any of the following are true:

- The PE is in reset state.
- No branch instruction has retired since the PE left reset state, Debug state, or a state where PC Sample-based Profiling is prohibited.
- No branch instruction has retired since the last read of PMPCSR\[31:0\].

For the cases where a read of PMPCSR\[31:0\] returns `0xFFFFFFFF` or an <span class="small">UNKNOWN</span> value, the read has the side-effect of setting PMPCSR\[63:32\], <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr">PMCID1SR</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr">PMCID2SR</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr">PMVIDSR</a> to <span class="small">UNKNOWN</span> values.

Otherwise, a read of PMPCSR\[31:0\] returns bits \[31:0\] of the sampled instruction address value and has the side-effect of indirectly writing to PMPCSR\[63:32\], <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr">PMCID1SR</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr">PMCID2SR</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr">PMVIDSR</a>. The translation regime that PMPCSR samples can be determined from PMPCSR.{NS,EL}.

For a read of PMPCSR\[31:0\] from the memory-mapped interface, if PMLSR.SLK == 1, meaning the <span class="small">OPTIONAL</span> Software Lock is locked, then the side-effect of the access does not occur and PMPCSR\[63:32\], <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-13-PMCID1SR--CONTEXTIDR-EL1-Sample-Register?lang=en#reg_pmu_pmcid1sr">PMCID1SR</a>, <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-14-PMCID2SR--CONTEXTIDR-EL2-Sample-Register?lang=en#reg_pmu_pmcid2sr">PMCID2SR</a>, and <a href="/documentation/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-I-Memory-mapped-Components-of-the-Arm-Architecture/-Chapter-I5-External-System-Control-Register-Descriptions/-I5-3-Performance-Monitors-external-register-descriptions/-I5-3-60-PMVIDSR--VMID-Sample-Register?lang=en#reg_pmu_pmvidsr">PMVIDSR</a> are unchanged.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PMPCSR

<span class="small">IMPLEMENTATION DEFINED</span> extensions to external debug might make the value of this register <span class="small">UNKNOWN</span>, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef">‘Permitted behavior that might make the PC Sample-based profiling registers <span class="small">UNKNOWN</span>’</a>.

> #### Note
>
> A 32-bit access to PMPCSR\[63:32\] does not update the PC sample registers. Only a 64-bit access to PMPCSR\[63:0\] or a 32-bit access to PMPCSR\[31:0\] updates the PC sample registers. This includes the value a subsequent 32-bit read of PMPCSR\[63:32\] will return.

Accesses to this register use the following encodings:

\[63:0\] Accessible at offset `0x200` from the PMU block

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

\[63:0\] Accessible at offset `0x220` from the PMU block

- When DoubleLockStatus() or !IsCorePowered(), accesses to this register generate an error response.
- When (FEAT_PMUv3_EXTPMN is not implemented, or !IsMostSecureAccess(addrdesc), or PMCCR().OSLO == `'0'`) and OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
