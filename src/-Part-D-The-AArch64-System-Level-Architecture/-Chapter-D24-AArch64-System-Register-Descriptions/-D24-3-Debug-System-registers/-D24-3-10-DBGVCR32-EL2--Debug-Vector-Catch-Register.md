##### ​D24.3.10
DBGVCR32_EL2, Debug Vector Catch Register

##### D24.3.10 DBGVCR32_EL2, Debug Vector Catch Register

The DBGVCR32_EL2 characteristics are:

Purpose  
Allows access to the AArch32 register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr">DBGVCR</a> from AArch64 state only. Its value has no effect on execution in AArch64 state.

<!-- -->

Configuration  
AArch64 System register DBGVCR32_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-3-Debug-System-registers/-G8-3-25-DBGVCR--Debug-Vector-Catch-Register?lang=en#reg_aarch32_dbgvcr">DBGVCR[31:0]</a>.

This register is present only when FEAT_AA32EL1 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to DBGVCR32_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented but EL3 is implemented, and EL1 is capable of using AArch32, then this register is not <span class="small">RES0</span>.

<!-- -->

Attributes  
DBGVCR32_EL2 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_dbgvcr32_el2_fieldset_0">When EL3 is implemented:</span>  
<div id="aarch64_dbgvcr32_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3b1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3b1" />

</div>

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_nsf">NSF, bit \[31\]</span>  
FIQ vector catch enable in Non-secure state.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_nsi">NSI, bit \[30\]</span>  
IRQ vector catch enable in Non-secure state.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_DBGVCR32_EL2_fieldset_0_Reserved">Bit \[29\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_nsd">NSD, bit \[28\]</span>  
Data Abort exception vector catch enable in Non-secure state.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_nsp">NSP, bit \[27\]</span>  
Prefetch Abort vector catch enable in Non-secure state.

The exception vector offset is `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_nss">NSS, bit \[26\]</span>  
Supervisor Call (SVC) vector catch enable in Non-secure state.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_nsu">NSU, bit \[25\]</span>  
Undefined Instruction vector catch enable in Non-secure state.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bits \[24:8\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_sf">SF, bit \[7\]</span>  
FIQ vector catch enable in Secure state.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_si">SI, bit \[6\]</span>  
IRQ vector catch enable in Secure state.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_sd">SD, bit \[4\]</span>  
Data Abort exception vector catch enable in Secure state.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_sp">SP, bit \[3\]</span>  
Prefetch Abort vector catch enable in Secure state.

The exception vector offset is `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_ss">SS, bit \[2\]</span>  
Supervisor Call (SVC) vector catch enable in Secure state.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_0_su">SU, bit \[1\]</span>  
Undefined Instruction vector catch enable in Secure state.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch64_dbgvcr32_el2_fieldset_1">When EL3 is not implemented:</span>  
<div id="aarch64_dbgvcr32_el2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac54?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac54" />

</div>

<span id="field_aarch64_dbgvcr32_el2_fieldset_1_reserved">Bits \[63:8\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dbgvcr32_el2_fieldset_1_f">F, bit \[7\]</span>  
FIQ vector catch enable.

The exception vector offset is `0x1C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_1_i">I, bit \[6\]</span>  
IRQ vector catch enable.

The exception vector offset is `0x18`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_AArch64_DBGVCR32_EL2_fieldset_1_Reserved">Bit \[5\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_dbgvcr32_el2_fieldset_1_d">D, bit \[4\]</span>  
Data Abort exception vector catch enable.

The exception vector offset is `0x10`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_1_p">P, bit \[3\]</span>  
Prefetch Abort vector catch enable.

The exception vector offset `0x0C`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_1_s">S, bit \[2\]</span>  
Supervisor Call (SVC) vector catch enable.

The exception vector offset is `0x08`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_dbgvcr32_el2_fieldset_1_u">U, bit \[1\]</span>  
Undefined Instruction vector catch enable.

The exception vector offset is `0x04`.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

Bit \[0\]  
Reserved, <span class="small">RES0</span>.

###### Accessing DBGVCR32_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, DBGVCR32_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'100'` | `'0000'` | `'0111'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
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
        if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadDBGVCR32_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadDBGVCR32_EL2();
    end;

###### `MSR DBGVCR32_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'10'`  | `'100'` | `'0000'` | `'0111'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_AA32EL1) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && MDCR_EL3().TDA == '1' then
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
        if HaveEL(EL3) && MDCR_EL3().TDA == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteDBGVCR32_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteDBGVCR32_EL2(X{64}(t));
    end;
