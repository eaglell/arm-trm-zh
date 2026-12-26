##### ​C5.2.6
ELR_EL2, Exception Link Register (EL2)

##### C5.2.6 ELR_EL2, Exception Link Register (EL2)

The ELR_EL2 characteristics are:

Purpose  
When taking an exception to EL2, holds the address to return to.

<!-- -->

Configuration  
AArch64 System register ELR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-52-ELR-hyp--Exception-Link-Register--Hyp-mode-?lang=en#reg_aarch32_elr_hyp" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-52-ELR-hyp--Exception-Link-Register--Hyp-mode-?lang=en#reg_aarch32_elr_hyp">ELR_hyp[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to ELR_EL2 are <span class="small">UNDEFINED</span>.

This register has no effect if EL2 is not enabled in the current Security state.

This register is a Special-purpose register.

<!-- -->

Attributes  
ELR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_elr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aedf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aedf" />

</div>

<span id="field_aarch64_elr_el2_fieldset_0_addr">ADDR, bits \[63:0\]</span>  
Return address.

An exception return from EL2 using AArch64 makes ELR_EL2 become <span class="small">UNKNOWN</span>.

When EL2 is in AArch32 Execution state and an exception is taken from EL0, EL1, or EL2 to EL3 and AArch64 execution, the upper 32-bits of ELR_EL2 are either set to 0 or hold the same value that they did before AArch32 execution. Which option is adopted is determined by an implementation, and might vary dynamically within an implementation. Correspondingly software must regard the value as being an <span class="small">UNKNOWN</span> choice between the two values.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing ELR_EL2

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL2 using the accessor name `ELR_EL2` or `ELR_EL1` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, ELR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0100'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = DirectReadELR_EL1();
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadELR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadELR_EL2();
    end;

###### `MSR ELR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0100'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_GCS) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' && EffectiveHCR_EL2_NVx() IN {'xx1'} then
            EXLOCKException();
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
            DirectWriteELR_EL1(X{64}(t));
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if IsFeatureImplemented(FEAT_GCS) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' then
            EXLOCKException();
        else
            DirectWriteELR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteELR_EL2(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, ELR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '011' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x230);
        else
            X{64}(t) = DirectReadELR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadELR_EL2();
        else
            X{64}(t) = DirectReadELR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadELR_EL1();
    end;

###### `When FEAT_VHE is implemented MSR ELR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0000'` | `'001'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsFeatureImplemented(FEAT_GCS) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' && !(EffectiveHCR_EL2_NVx() IN {'x11'}) then
            EXLOCKException();
        elsif EffectiveHCR_EL2_NVx() == '011' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x230) = X{64}(t);
        else
            DirectWriteELR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if IsFeatureImplemented(FEAT_GCS) && GetCurrentEXLOCKEN() && !Halted() && PSTATE.EXLOCK == '1' && ELIsInHost(EL2) then
            EXLOCKException();
        elsif ELIsInHost(EL2) then
            DirectWriteELR_EL2(X{64}(t));
        else
            DirectWriteELR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteELR_EL1(X{64}(t));
    end;
