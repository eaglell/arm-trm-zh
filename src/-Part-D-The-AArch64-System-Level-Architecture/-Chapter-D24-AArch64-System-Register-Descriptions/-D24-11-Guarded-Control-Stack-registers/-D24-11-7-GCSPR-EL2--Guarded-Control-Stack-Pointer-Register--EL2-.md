##### ​D24.11.7
GCSPR_EL2, Guarded Control Stack Pointer Register (EL2)

##### D24.11.7 GCSPR_EL2, Guarded Control Stack Pointer Register (EL2)

The GCSPR_EL2 characteristics are:

Purpose  
Contains the Guarded Control Stack Pointer at EL2.

<!-- -->

Configuration  
This register is present only when FEAT_GCS is implemented. Otherwise, direct accesses to GCSPR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
GCSPR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gcspr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89987?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89987" />

</div>

<span id="field_aarch64_gcspr_el2_fieldset_0_ptr63_3">PTR\[63:3\], bits \[63:3\]</span>  
EL2 Guarded Control Stack Pointer bits \[63:3\].

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_gcspr_el2_fieldset_0_reserved">Bits \[2:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing GCSPR_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `GCSPR_EL2` or `GCSPR_EL1` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GCSPR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0101'` | `'001'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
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
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadGCSPR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGCSPR_EL2();
    end;

###### `MSR GCSPR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0101'` | `'001'` |

    if !IsFeatureImplemented(FEAT_GCS) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().GCSEn == '0' then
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
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteGCSPR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteGCSPR_EL2(X{64}(t));
    end;

###### `MRS <Xt>, GCSPR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0101'` | `'001'` |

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
            X{64}(t) = NVMem(0x8C0);
        else
            X{64}(t) = DirectReadGCSPR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadGCSPR_EL2();
        else
            X{64}(t) = DirectReadGCSPR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGCSPR_EL1();
    end;

###### `MSR GCSPR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0010'` | `'0101'` | `'001'` |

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
            NVMem(0x8C0) = X{64}(t);
        else
            DirectWriteGCSPR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().GCSEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            DirectWriteGCSPR_EL2(X{64}(t));
        else
            DirectWriteGCSPR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteGCSPR_EL1(X{64}(t));
    end;
