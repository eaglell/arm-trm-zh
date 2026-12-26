##### ​D24.2.205
TFSR_EL1, Tag Fault Status Register (EL1)

##### D24.2.205 TFSR_EL1, Tag Fault Status Register (EL1)

The TFSR_EL1 characteristics are:

Purpose  
Holds accumulated Tag Check Faults occurring at EL1 that are not taken precisely.

<!-- -->

Configuration  
This register is present only when FEAT_MTE_ASYNC is implemented or FEAT_MTE2 is implemented. Otherwise, direct accesses to TFSR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TFSR_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_tfsr_el1_fieldset_0">When FEAT_MTE_ASYNC is not implemented:</span>  
<div id="aarch64_tfsr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adf4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adf4" />

</div>

<span id="field_aarch64_tfsr_el1_fieldset_0_reserved">Bits \[63:0\]</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_aarch64_tfsr_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_tfsr_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a646?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a646" />

</div>

<span id="field_aarch64_tfsr_el1_fieldset_1_reserved">Bits \[63:2\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_tfsr_el1_fieldset_1_tf1">TF1, bit \[1\]</span>  
Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit\[55\] == `'1'` occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tfsr_el1_fieldset_1_tf0">TF0, bit \[0\]</span>  
Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit\[55\] == `'0'` occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TFSR_EL1

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.E2H is 1, without explicit synchronization, accesses from EL3 using the accessor name `TFSR_EL1` or `TFSR_EL12` are not guaranteed to be ordered with respect to accesses using the other accessor name.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TFSR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '011' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            X{64}(t) = NVMem(0x190);
        else
            X{64}(t) = DirectReadTFSR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            X{64}(t) = DirectReadTFSR_EL2();
        else
            X{64}(t) = DirectReadTFSR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTFSR_EL1();
    end;

###### `MSR TFSR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '011' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'111'} then
            NVMem(0x190) = X{64}(t);
        else
            DirectWriteTFSR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif ELIsInHost(EL2) then
            DirectWriteTFSR_EL2(X{64}(t));
        else
            DirectWriteTFSR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTFSR_EL1(X{64}(t));
    end;

###### `When FEAT_VHE is implemented MRS <Xt>, TFSR_EL12`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            X{64}(t) = NVMem(0x190);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                X{64}(t) = DirectReadTFSR_EL1();
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            X{64}(t) = DirectReadTFSR_EL1();
        else
            Undefined();
        end;
    end;

###### `When FEAT_VHE is implemented MSR TFSR_EL12, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'101'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif !IsFeatureImplemented(FEAT_VHE) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() == '101' then
            NVMem(0x190) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if ELIsInHost(EL2) then
            if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                DirectWriteTFSR_EL1(X{64}(t));
            end;
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        if ELIsInHost(EL2) then
            DirectWriteTFSR_EL1(X{64}(t));
        else
            Undefined();
        end;
    end;

###### `MRS <Xt>, TFSR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif HaveEL(EL3) && ((PSTATE.EL == EL1 && EffectiveHCR_EL2_NVx() IN {'1x1'}) || PSTATE.EL == EL2) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
                AArch64_SystemAccessTrap(EL2, 0x18);
            elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                X{64}(t) = DirectReadTFSR_EL1();
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTFSR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTFSR_EL2();
    end;

###### `MSR TFSR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0101'` | `'0110'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif HaveEL(EL3) && ((PSTATE.EL == EL1 && EffectiveHCR_EL2_NVx() IN {'1x1'}) || PSTATE.EL == EL2) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
                AArch64_SystemAccessTrap(EL2, 0x18);
            elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
                if EL3SDDUndef() then
                    Undefined();
                else
                    AArch64_SystemAccessTrap(EL3, 0x18);
                end;
            else
                DirectWriteTFSR_EL1(X{64}(t));
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTFSR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTFSR_EL2(X{64}(t));
    end;
