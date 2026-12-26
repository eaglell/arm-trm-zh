##### ​D24.11.4
GCSCRE0_EL1, Guarded Control Stack Control Register
(EL0)

##### D24.11.4 GCSCRE0_EL1, Guarded Control Stack Control Register (EL0)

The GCSCRE0_EL1 characteristics are:

Purpose  
Controls the Guarded Control Stack at EL0.

<!-- -->

Configuration  
This register is present only when FEAT_GCS is implemented. Otherwise, direct accesses to GCSCRE0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSCRE0_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gcscre0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9ad?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9ad" />

</div>

<span id="field_aarch64_gcscre0_el1_fieldset_0_reserved">Bits \[63:11\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscre0_el1_fieldset_0_ntr">nTR, bit \[10\]</span>  
Trap GCS register accesses from EL0.

| **nTR** | **Meaning**                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `'0'`   | Read accesses to <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-5-GCSPR-EL0--Guarded-Control-Stack-Pointer-Register--EL0-?lang=en#reg_aarch64_gcspr_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-11-Guarded-Control-Stack-registers/-D24-11-5-GCSPR-EL0--Guarded-Control-Stack-Pointer-Register--EL0-?lang=en#reg_aarch64_gcspr_el0">GCSPR_EL0</a> at EL0 cause a Trap exception. |
| `'1'`   | This control does not cause any instructions to be trapped.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_gcscre0_el1_fieldset_0_stren">STREn, bit \[9\]</span>  
Execution of the following instructions are trapped:

- GCSSTR.
- GCSSTTR.

| **STREn** | **Meaning**                                                                  |
|-----------|------------------------------------------------------------------------------|
| `'0'`     | Execution of any of the specified instructions at EL0 cause a GCS exception. |
| `'1'`     | This control does not cause any instructions to be trapped.                  |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_gcscre0_el1_fieldset_0_pushmen">PUSHMEn, bit \[8\]</span>  
Trap GCSPUSHM instruction.

| **PUSHMEn** | **Meaning**                                                         |
|-------------|---------------------------------------------------------------------|
| `'0'`       | Execution of a GCSPUSHM instruction at EL0 causes a Trap exception. |
| `'1'`       | This control does not cause any instructions to be trapped.         |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_AArch64_GCSCRE0_EL1_fieldset_0_Reserved">Bits \[7:6\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscre0_el1_fieldset_0_rvchken">RVCHKEN, bit \[5\]</span>  
Return value check enable.

| **RVCHKEN** | **Meaning**                            |
|-------------|----------------------------------------|
| `'0'`       | Return value checking disabled at EL0. |
| `'1'`       | Return value checking enabled at EL0.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[4:1\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscre0_el1_fieldset_0_pcrsel">PCRSEL, bit \[0\]</span>  
Guarded Control Stack procedure call return enable selection.

| **PCRSEL** | **Meaning**                                       |
|------------|---------------------------------------------------|
| `'0'`      | Guarded Control Stack at EL0 is not PCR Selected. |
| `'1'`      | Guarded Control Stack at EL0 is PCR Selected.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing GCSCRE0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GCSCRE0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0101'` | `'010'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nGCS_EL0 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadGCSCRE0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadGCSCRE0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGCSCRE0_EL1();
    end;

###### `MSR GCSCRE0_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0101'` | `'010'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nGCS_EL0 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteGCSCRE0_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteGCSCRE0_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteGCSCRE0_EL1(X{64}(t));
    end;
