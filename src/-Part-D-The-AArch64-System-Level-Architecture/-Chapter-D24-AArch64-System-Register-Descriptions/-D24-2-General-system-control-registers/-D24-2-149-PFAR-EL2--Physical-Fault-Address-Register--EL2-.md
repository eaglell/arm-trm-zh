##### ​D24.2.149
PFAR_EL2, Physical Fault Address Register (EL2)

##### D24.2.149 PFAR_EL2, Physical Fault Address Register (EL2)

The PFAR_EL2 characteristics are:

Purpose  
Records the faulting physical address for a synchronous External abort, or SError exception taken to EL2.

<!-- -->

Configuration  
This register is present only when FEAT_PFAR is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to PFAR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
PFAR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_pfar_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a47c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a47c" />

</div>

<span id="fieldset_aarch64_pfar_el2_fieldset_0_ns">NS, bit \[63\]</span>  
<span id="field_aarch64_pfar_el2_fieldset_0_ns_ns">When FEAT_RME_GDI is implemented:</span>  
Together with PFAR_EL2.NSE and PFAR_EL2.NSE2, reports the physical address space of the access that triggered the exception.

| NSE2  | NSE   | NS    | Meaning                                                    |
|-------|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'0'` | `'1'` | Non-secure.                                                |
| `'0'` | `'1'` | `'0'` | Reserved.                                                  |
| `'0'` | `'1'` | `'1'` | Realm.                                                     |
| `'1'` | `'0'` | `'0'` | System Agent.                                              |
| `'1'` | `'0'` | `'1'` | NS Protected.                                              |
| `'1'` | `'1'` | `'0'` | Reserved.                                                  |
| `'1'` | `'1'` | `'1'` | Reserved.                                                  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_PFAR_EL2_fieldset_0_NS_NS">When FEAT_RME is implemented:</span>  
Together with PFAR_EL2.NSE, reports the physical address space of the access that triggered the exception.

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Reserved.                                                  |
| `'1'` | `'1'` | Realm.                                                     |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

When EL3 is implemented or FEAT_Secure is implemented:  
Non-secure. Reports the physical address space of the access that triggered the exception.

| **NS** | **Meaning**                        |
|--------|------------------------------------|
| `'0'`  | Secure physical address space.     |
| `'1'`  | Non-secure physical address space. |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pfar_el2_fieldset_0_ns_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pfar_el2_fieldset_0_nse">NSE, bit \[62\]</span>  
<span id="field_aarch64_pfar_el2_fieldset_0_nse_nse">When FEAT_RME is implemented:</span>  
Together with PFAR_EL2.NS, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS and NSE together, see MFAR_EL3.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pfar_el2_fieldset_0_nse_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pfar_el2_fieldset_0_nse2">NSE2, bit \[61\]</span>  
<span id="field_aarch64_pfar_el2_fieldset_0_nse2_nse2">When FEAT_RME_GDI is implemented and FEAT_MEC is implemented:</span>  
Together with PFAR_EL2.NS and PFAR_EL2.NSE, reports the physical address space of the access that triggered the exception.

For a description of the values derived by evaluating NS, NSE, and NSE2 together, see PFAR_EL2.NS.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pfar_el2_fieldset_0_nse2_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pfar_el2_fieldset_0_reserved">Bits \[60:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pfar_el2_fieldset_0_pa55_52">PA\[55:52\], bits \[55:52\]</span>  
<span id="field_aarch64_pfar_el2_fieldset_0_pa55_52_pa55_52">When FEAT_D128 is implemented:</span>  
When FEAT_D128 is implemented, extension to PFAR_EL2.PA\[47:0\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pfar_el2_fieldset_0_pa55_52_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_pfar_el2_fieldset_0_pa51_48">PA\[51:48\], bits \[51:48\]</span>  
<span id="field_aarch64_pfar_el2_fieldset_0_pa51_48_pa51_48">When FEAT_LPA is implemented:</span>  
When FEAT_LPA is implemented, extension to PFAR_EL2.PA\[47:0\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_pfar_el2_fieldset_0_pa51_48_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_pfar_el2_fieldset_0_pa">PA, bits \[47:0\]</span>  
Physical Address. Bits \[47:0\] of the aborting physical address.

For implementations with fewer than 48 physical address bits, the corresponding upper bits in this field are <span class="small">RES0</span>.

The recorded address can be any address within the same naturally-aligned fault granule as the faulting physical address, where the size of the fault granule is <span class="small">IMPLEMENTATION DEFINED</span> and no larger than the larger than:

- The size of the range of values permitted to be recorded in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-48-FAR-EL2--Fault-Address-Register--EL2-?lang=en#reg_aarch64_far_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-48-FAR-EL2--Fault-Address-Register--EL2-?lang=en#reg_aarch64_far_el2">FAR_EL2</a>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing PFAR_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `PFAR_EL2` or `PFAR_EL1` are not guaranteed to be ordered with respect to accesses using the other accessor name.

PFAR_EL2 is not valid and reads <span class="small">UNKNOWN</span> if <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-45-ESR-EL2--Exception-Syndrome-Register--EL2-?lang=en#reg_aarch64_esr_el2">ESR_EL2</a>.PFV is recorded as 0.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, PFAR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0110'` | `'0000'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_PFAR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PFAREn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PFAREn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadPFAR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadPFAR_EL2();
    end;

###### `MSR PFAR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0110'` | `'0000'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_PFAR) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PFAREn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PFAREn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWritePFAR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWritePFAR_EL2(X{64}(t));
    end;
