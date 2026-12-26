##### ​D24.11.1
GCSCR_EL1, Guarded Control Stack Control Register (EL1)

##### D24.11.1 GCSCR_EL1, Guarded Control Stack Control Register (EL1)

The GCSCR_EL1 characteristics are:

Purpose  
Controls the Guarded Control Stack at EL1.

<!-- -->

Configuration  
This register is present only when FEAT_GCS is implemented. Otherwise, direct accesses to GCSCR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GCSCR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gcscr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ace?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ace" />

</div>

<span id="field_aarch64_gcscr_el1_fieldset_0_reserved">Bits \[63:10\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscr_el1_fieldset_0_stren">STREn, bit \[9\]</span>  
Execution of the following instructions are trapped:

- GCSSTR.
- GCSSTTR if any of the following are true.
  - <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D1-The-AArch64-System-Level-Programmers--Model/-D1-5-Process-state--PSTATE?lang=en#pstate">PSTATE</a>.<a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-30-UAO--User-Access-Override?lang=en#reg_aarch64_uao" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-30-UAO--User-Access-Override?lang=en#reg_aarch64_uao">UAO</a> is 1.
  - If EL2 is implemented and enabled in the current Security state and the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.{NV,NV1} is {1,1}.

| **STREn** | **Meaning**                                                                   |
|-----------|-------------------------------------------------------------------------------|
| `'0'`     | Execution of any of the specified instructions at EL1 causes a GCS exception. |
| `'1'`     | This control does not cause any instructions to be trapped.                   |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_gcscr_el1_fieldset_0_pushmen">PUSHMEn, bit \[8\]</span>  
Trap GCSPUSHM instruction.

| **PUSHMEn** | **Meaning**                                                         |
|-------------|---------------------------------------------------------------------|
| `'0'`       | Execution of a GCSPUSHM instruction at EL1 causes a Trap exception. |
| `'1'`       | This control does not cause any instructions to be trapped.         |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_AArch64_GCSCR_EL1_fieldset_0_Reserved">Bit \[7\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscr_el1_fieldset_0_exlocken">EXLOCKEN, bit \[6\]</span>  
Exception state lock.

Prevents `MSR` instructions from writing to <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-5-ELR-EL1--Exception-Link-Register--EL1-?lang=en#reg_aarch64_elr_el1">ELR_EL1</a> or <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-21-SPSR-EL1--Saved-Program-Status-Register--EL1-?lang=en#reg_aarch64_spsr_el1">SPSR_EL1</a>.

| **EXLOCKEN** | **Meaning**                           |
|--------------|---------------------------------------|
| `'0'`        | EL1 exception state locking disabled. |
| `'1'`        | EL1 exception state locking enabled.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

<!-- -->

<span id="field_aarch64_gcscr_el1_fieldset_0_rvchken">RVCHKEN, bit \[5\]</span>  
Return value check enable.

| **RVCHKEN** | **Meaning**                            |
|-------------|----------------------------------------|
| `'0'`       | Return value checking disabled at EL1. |
| `'1'`       | Return value checking enabled at EL1.  |

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bits \[4:1\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gcscr_el1_fieldset_0_pcrsel">PCRSEL, bit \[0\]</span>  
Guarded Control Stack procedure call return enable selection.

| **PCRSEL** | **Meaning**                                       |
|------------|---------------------------------------------------|
| `'0'`      | Guarded Control Stack at EL1 is not PCR Selected. |
| `'1'`      | Guarded Control Stack at EL1 is PCR Selected.     |

The reset behavior of this field is:

- On a Warm reset, this field resets to `'0'`.

###### Accessing GCSCR_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `GCSCR_EL1` or `GCSCR_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GCSCR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nGCS_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x8D0);
        else
            X{64}(t) = DirectReadGCSCR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadGCSCR_EL2();
        else
            X{64}(t) = DirectReadGCSCR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGCSCR_EL1();
    end;

###### `MSR GCSCR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nGCS_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x8D0) = X{64}(t);
        else
            DirectWriteGCSCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            DirectWriteGCSCR_EL2(X{64}(t));
        else
            DirectWriteGCSCR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteGCSCR_EL1(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, GCSCR_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x8D0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                X{64}(t) = DirectReadGCSCR_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadGCSCR_EL1();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR GCSCR_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0010'` | `'0101'` | `'000'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x8D0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                DirectWriteGCSCR_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteGCSCR_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;
