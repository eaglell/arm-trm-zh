##### ​D24.2.138
MFAR_EL3, Physical Fault Address Register (EL3)

##### D24.2.138 MFAR_EL3, Physical Fault Address Register (EL3)

The MFAR_EL3 characteristics are:

Purpose  
Records the faulting physical address for a Granule Protection Check, synchronous External abort, or SError exception taken to EL3.

<!-- -->

Configuration  
This register is present only when (FEAT_PFAR is implemented or FEAT_RME is implemented) and FEAT_AA64 is implemented. Otherwise, direct accesses to MFAR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
MFAR_EL3 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_mfar_el3_fieldset_0">When FEAT_RME is implemented and DecodeESR_ELx_EC(EL3) == Exception_GPC:</span>  
<div id="aarch64_mfar_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a552?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a552" />

</div>

<span id="field_aarch64_mfar_el3_fieldset_0_ns">NS, bit \[63\]</span>  
Together with MFAR_EL3.NSE, reports the physical address space of the access that triggered the exception.

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_0_nse">NSE, bit \[62\]</span>  
Together with MFAR_EL3.NS, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS and NSE together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_0_reserved">Bits \[61:56\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mfar_el3_fieldset_0_fpa55_52">FPA\[55:52\], bits \[55:52\]</span>  
<span id="field_aarch64_mfar_el3_fieldset_0_fpa55_52_fpa55_52">When FEAT_D128 is implemented:</span>  
When FEAT_D128 is implemented, extension to MFAR_EL3.FPA\[47:12\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_0_fpa55_52_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mfar_el3_fieldset_0_fpa51_48">FPA\[51:48\], bits \[51:48\]</span>  
<span id="field_aarch64_mfar_el3_fieldset_0_fpa51_48_fpa51_48">When FEAT_LPA is implemented:</span>  
When FEAT_LPA is implemented, extension to MFAR_EL3.FPA\[47:12\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_0_fpa51_48_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mfar_el3_fieldset_0_fpa">FPA, bits \[47:12\]</span>  
Bits \[47:12\] of the Faulting Physical Address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_MFAR_EL3_fieldset_0_Reserved">Bits \[11:0\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_mfar_el3_fieldset_1">When FEAT_PFAR is implemented and (DecodeESR_ELx_EC(EL3) == Exception_SError or (DecodeESR_ELx_EC(EL3) IN {Exception_InstructionAbort, Exception_DataAbort} and DecodeESR_ELx_FSC(EL3) IN {Fault_SyncExternal, Fault_SyncExternalOnWalk})):</span>  
<div id="aarch64_mfar_el3_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b369?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b369" />

</div>

<span id="fieldset_aarch64_mfar_el3_fieldset_1_ns">NS, bit \[63\]</span>  
<span id="field_aarch64_mfar_el3_fieldset_1_ns_ns">When FEAT_RME_GDI is implemented:</span>  
Together with MFAR_EL3.NSE and MFAR_EL3.NSE2, reports the physical address space of the access that triggered the exception.

| NSE2  | NSE   | NS    | Meaning                                                    |
|-------|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'0'` | `'1'` | Non-secure.                                                |
| `'0'` | `'1'` | `'0'` | Root.                                                      |
| `'0'` | `'1'` | `'1'` | Realm.                                                     |
| `'1'` | `'0'` | `'0'` | System Agent.                                              |
| `'1'` | `'0'` | `'1'` | NS Protected.                                              |
| `'1'` | `'1'` | `'0'` | Reserved.                                                  |
| `'1'` | `'1'` | `'1'` | Reserved.                                                  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_MFAR_EL3_fieldset_1_NS_NS">When FEAT_RME is implemented:</span>  
Together with MFAR_EL3.NSE, reports the physical address space of the access that triggered the exception.

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Otherwise:  
Non-secure. Reports the physical address space of the access that triggered the exception.

| **NS** | **Meaning**                        |
|--------|------------------------------------|
| `'0'`  | Secure physical address space.     |
| `'1'`  | Non-secure physical address space. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="fieldset_aarch64_mfar_el3_fieldset_1_nse">NSE, bit \[62\]</span>  
<span id="field_aarch64_mfar_el3_fieldset_1_nse_nse">When FEAT_RME is implemented:</span>  
Together with MFAR_EL3.NS, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS and NSE together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_1_nse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mfar_el3_fieldset_1_nse2">NSE2, bit \[61\]</span>  
<span id="field_aarch64_mfar_el3_fieldset_1_nse2_nse2">When FEAT_RME_GDI is implemented:</span>  
Together with MFAR_EL3.NS and MFAR_EL3.NSE, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS, NSE, and NSE2 together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_1_nse2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mfar_el3_fieldset_1_reserved">Bits \[60:56\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mfar_el3_fieldset_1_pa55_52">PA\[55:52\], bits \[55:52\]</span>  
<span id="field_aarch64_mfar_el3_fieldset_1_pa55_52_pa55_52">When FEAT_D128 is implemented:</span>  
When FEAT_D128 is implemented, extension to MFAR_EL3.PA\[47:0\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_1_pa55_52_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="fieldset_aarch64_mfar_el3_fieldset_1_pa51_48">PA\[51:48\], bits \[51:48\]</span>  
<span id="field_aarch64_mfar_el3_fieldset_1_pa51_48_pa51_48">When FEAT_LPA is implemented:</span>  
When FEAT_LPA is implemented, extension to MFAR_EL3.PA\[47:0\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_mfar_el3_fieldset_1_pa51_48_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_mfar_el3_fieldset_1_pa">PA, bits \[47:0\]</span>  
Physical Address. Bits \[47:0\] of the aborting physical address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

The recorded address can be any address within the same naturally-aligned fault granule as the faulting physical address, where the size of the fault granule is <span class="small">IMPLEMENTATION DEFINED</span> and no larger than the larger than:

- The size of the range of values permitted to be recorded in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-49-FAR-EL3--Fault-Address-Register--EL3-?lang=en#reg_aarch64_far_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-49-FAR-EL3--Fault-Address-Register--EL3-?lang=en#reg_aarch64_far_el3">FAR_EL3</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing MFAR_EL3

MFAR_EL3 is not valid and reads <span class="small">UNKNOWN</span> if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3">ESR_EL3</a>.EC is recorded indicating an Abort or SError exception and <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-46-ESR-EL3--Exception-Syndrome-Register--EL3-?lang=en#reg_aarch64_esr_el3">ESR_EL3</a>.PFV is recorded as 0.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, MFAR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0110'` | `'0000'` | `'101'` |

    if !((IsFeatureImplemented(FEAT_PFAR) || IsFeatureImplemented(FEAT_RME)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadMFAR_EL3();
    end;

###### `MSR MFAR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0110'` | `'0000'` | `'101'` |

    if !((IsFeatureImplemented(FEAT_PFAR) || IsFeatureImplemented(FEAT_RME)) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteMFAR_EL3(X{64}(t));
    end;
