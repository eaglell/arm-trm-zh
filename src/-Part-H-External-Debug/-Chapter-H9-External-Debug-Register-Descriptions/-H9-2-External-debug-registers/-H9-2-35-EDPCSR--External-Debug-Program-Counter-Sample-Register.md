##### ​H9.2.35
EDPCSR, External Debug Program Counter Sample Register

##### H9.2.35 EDPCSR, External Debug Program Counter Sample Register

The EDPCSR characteristics are:

Purpose  
Holds a sampled instruction address value.

<!-- -->

Configuration  
EDPCSR is in the Core power domain.

This register is present only when FEAT_PCSRv8 is implemented and FEAT_PCSRv8p2 is not implemented. Otherwise, direct accesses to EDPCSR are <span class="small">RES0</span>.

If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-2-The-Armv8-1-architecture-extension?lang=en#feat_feat_debugv8p1">FEAT_Debugv8p1</a> is implemented, the format of this register differs depending on the value of <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-48-EDSCR--External-Debug-Status-and-Control-Register?lang=en#reg_ext_edscr">EDSCR</a>.SC2.

> #### Note
>
> <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_pcsrv8p2">FEAT_PCSRv8p2</a> implements the PC Sample-based Profiling Extension in the Performance Monitors registers space.

<!-- -->

Attributes  
EDPCSR is a 64-bit register.

###### Field descriptions

<span id="fieldset_ext_edpcsr_sc2_0">SC2_0 variant used when FEAT_Debugv8p1 is not implemented or EDSCR.SC2 == `'0'`:</span>  
<div id="ext_edpcsr_sc2_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5c1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5c1" />

</div>

<span id="field_ext_edpcsr_sc2_0_edpcsrhi">EDPCSRhi, bits \[63:32\] (SC2_0 variant)</span>  
PC Sample high word, EDPCSRhi. If <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a>.HV == 0, then this field is RAZ, otherwise bits \[63:32\] of the sampled instruction address value. The translation regime that EDPCSR samples can be determined from <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a>.{NS,E2,E3}.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edpcsr_sc2_0_edpcsrlo">EDPCSRlo, bits \[31:0\]</span>  
PC Sample low word. EDPCSRlo, bits\[31:0\] of the sampled instruction address value.

EDPCSRlo reads as `0xFFFFFFFF` when any of the following are true:

- The PE is in Debug state.
- PC Sample-based profiling is prohibited.

If a branch instruction has retired since the PE left reset state, then the first read of EDPCSR\[31:0\] is permitted but not required to return `0xFFFFFFFF`.

EDPCSRlo reads as an <span class="small">UNKNOWN</span> value when any of the following are true:

- The PE is in reset state.
- No branch instruction has retired since the PE left reset state, Debug state, or a state where PC Sample-based Profiling is prohibited.
- No branch instruction has retired since the last read of EDPCSR\[31:0\].

For the cases where a read of EDPCSR\[31:0\] returns `0xFFFFFFFF` or an <span class="small">UNKNOWN</span> value, the read has the side-effect of setting EDPCSRhi, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a> to <span class="small">UNKNOWN</span> values.

Otherwise, a read of EDPCSR\[31:0\] returns bits \[31:0\] of the sampled instruction address value and has the side-effect of indirectly writing to EDPCSRhi, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a>. The translation regime that EDPCSR samples can be determined from <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a>.{NS,E2,E3}.

For a read of EDPCSR\[31:0\] from the memory-mapped interface, if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-34-EDLSR--External-Debug-Lock-Status-Register?lang=en#reg_ext_edlsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-34-EDLSR--External-Debug-Lock-Status-Register?lang=en#reg_ext_edlsr">EDLSR</a>.SLK == 1, meaning the <span class="small">OPTIONAL</span> Software Lock is locked, then the side-effect of the access does not occur and EDPCSRhi, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a> are unchanged.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="fieldset_ext_edpcsr_sc2_1">SC2_1 variant used when FEAT_Debugv8p1 is implemented and EDSCR.SC2 == `'1'`:</span>  
<div id="ext_edpcsr_sc2_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a8f0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a8f0" />

</div>

<span id="field_ext_edpcsr_sc2_1_ns">NS, bit \[63\]</span>  
Non-secure state sample. Indicates the Security state that is associated with the most recent EDPCSR sample or, when it is read as a single atomic 64-bit read, the current EDPCSR sample. The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

If EL3 is not implemented, this bit indicates the Effective value of <a href="/documentation/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegceecb" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-K-Appendixes/-Appendix-K14-Registers-Index/-K14-1-Introduction-and-register-disambiguation/-K14-1-1-Register-name-disambiguation-by-Execution-state?lang=en#cegceecb">SCR</a>.NS.

| **NS** | **Meaning**                      |
|--------|----------------------------------|
| `'0'`  | Sample is from Secure state.     |
| `'1'`  | Sample is from Non-secure state. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edpcsr_sc2_1_el">EL, bits \[62:61\]</span>  
Exception level status sample. Indicates the Exception level that is associated with the most recent EDPCSR sample or, when it is read as a single atomic 64-bit read, the current EDPCSR sample. The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

| **EL** | **Meaning**         |
|--------|---------------------|
| `'00'` | Sample is from EL0. |
| `'01'` | Sample is from EL1. |
| `'10'` | Sample is from EL2. |
| `'11'` | Sample is from EL3. |

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edpcsr_sc2_1_reserved">Bits \[60:56\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_ext_edpcsr_sc2_1_edpcsrhi">EDPCSRhi, bits \[55:32\] (SC2_1 variant)</span>  
PC Sample high word, EDPCSRhi. Bits \[55:32\] of the sampled instruction address value. The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_ext_edpcsr_sc2_1_edpcsrlo">EDPCSRlo, bits \[31:0\]</span>  
PC Sample low word. EDPCSRlo, bits\[31:0\] of the sampled instruction address value.

EDPCSRlo reads as `0xFFFFFFFF` when any of the following are true:

- The PE is in Debug state.
- PC Sample-based profiling is prohibited.

If a branch instruction has retired since the PE left reset state, then the first read of EDPCSR\[31:0\] is permitted but not required to return `0xFFFFFFFF`.

EDPCSRlo reads as an <span class="small">UNKNOWN</span> value when any of the following are true:

- The PE is in reset state.
- No branch instruction has retired since the PE left reset state, Debug state, or a state where PC Sample-based Profiling is prohibited.
- No branch instruction has retired since the last read of EDPCSR\[31:0\].

For the cases where a read of EDPCSR\[31:0\] returns `0xFFFFFFFF` or an <span class="small">UNKNOWN</span> value, the read has the side-effect of setting EDPCSRhi, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a> to <span class="small">UNKNOWN</span> values.

Otherwise, a read of EDPCSR\[31:0\] returns bits \[31:0\] of the sampled instruction address value and has the side-effect of indirectly writing to EDPCSRhi, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a>. The translation regime that EDPCSR samples can be determined from EDPCSR.{NS,EL}.

For a read of EDPCSR\[31:0\] from the memory-mapped interface, if <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-34-EDLSR--External-Debug-Lock-Status-Register?lang=en#reg_ext_edlsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-34-EDLSR--External-Debug-Lock-Status-Register?lang=en#reg_ext_edlsr">EDLSR</a>.SLK == 1, meaning the <span class="small">OPTIONAL</span> Software Lock is locked, then the side-effect of the access does not occur and EDPCSRhi, <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-16-EDCIDSR--External-Debug-Context-ID-Sample-Register?lang=en#reg_ext_edcidsr">EDCIDSR</a>, and <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H9-External-Debug-Register-Descriptions/-H9-2-External-debug-registers/-H9-2-50-EDVIDSR--External-Debug-Virtual-Context-Sample-Register?lang=en#reg_ext_edvidsr">EDVIDSR</a> are unchanged.

The reset behavior of this field is:

- On a Cold reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing EDPCSR

<span class="small">IMPLEMENTATION DEFINED</span> extensions to external debug might make the value of this register <span class="small">UNKNOWN</span>, see <a href="/documentation/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-H-External-Debug/-Chapter-H7-The-PC-Sample-based-Profiling-Extension/-H7-1-About-the-PC-Sample-based-Profiling-Extension/-H7-1-3-Permitted-behavior-that-might-make-the-PC-Sample-based-profiling-registers-UNKNOWN?lang=en#babcbgef">‘Permitted behavior that might make the PC Sample-based profiling registers <span class="small">UNKNOWN</span>’</a>

EDPCSR\[63:32\] and EDPCSR\[31:0\] are accessed at 32-bit memory mapped addresses that are not contiguous.

EDPCSR can be accessed through the external debug interface:

| **Component** | **Offset** | **Instance** | **Range** |
|---------------|------------|--------------|-----------|
| Debug         | `0x0A0`    | EDPCSR       | 31:0      |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.

| **Component** | **Offset** | **Instance** | **Range** |
|---------------|------------|--------------|-----------|
| Debug         | `0x0AC`    | EDPCSR       | 63:32     |

Accessible as follows:

- When DoubleLockStatus(), or !IsCorePowered(), or OSLockStatus(), accesses to this register generate an error response.
- Otherwise, accesses to this register are RO.
