##### ​D24.2.204
TFSRE0_EL1, Tag Fault Status Register (EL0).

##### D24.2.204 TFSRE0_EL1, Tag Fault Status Register (EL0).

The TFSRE0_EL1 characteristics are:

Purpose  
Holds accumulated Tag Check Faults occurring at EL0 that are not taken precisely.

<!-- -->

Configuration  
This register is present only when FEAT_MTE_ASYNC is implemented or FEAT_MTE2 is implemented. Otherwise, direct accesses to TFSRE0_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TFSRE0_EL1 is a 64-bit register.

###### Field descriptions

<span id="fieldset_aarch64_tfsre0_el1_fieldset_0">When FEAT_MTE_ASYNC is not implemented:</span>  
<div id="aarch64_tfsre0_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b73?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b73" />

</div>

<span id="field_aarch64_tfsre0_el1_fieldset_0_reserved">Bits \[63:0\]</span>  
Reserved, RAZ.

<!-- -->

<span id="fieldset_aarch64_tfsre0_el1_fieldset_1">Otherwise:</span>  
<div id="aarch64_tfsre0_el1_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a108?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a108" />

</div>

<span id="field_aarch64_tfsre0_el1_fieldset_1_reserved">Bits \[63:2\]</span>  
Reserved, <span class="small">RES0</span>.

<span id="field_aarch64_tfsre0_el1_fieldset_1_tf1">TF1, bit \[1\]</span>  
Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit\[55\] == `'1'` occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch64_tfsre0_el1_fieldset_1_tf0">TF0, bit \[0\]</span>  
Tag Check Fault. Asynchronously set to 1 when a Tag Check Fault using a virtual address with bit\[55\] == `'0'` occurs.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TFSRE0_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TFSRE0_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0110'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTFSRE0_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadTFSRE0_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTFSRE0_EL1();
    end;

###### `MSR TFSRE0_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0101'` | `'0110'` | `'001'` |

    if !(IsFeatureImplemented(FEAT_MTE_ASYNC) || IsFeatureImplemented(FEAT_MTE2)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && !ELIsInHost(EL0) && !(IsFeatureImplemented(FEAT_MTE2) && HCR_EL2().ATA == '1') then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTFSRE0_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && !(IsFeatureImplemented(FEAT_MTE2) && SCR_EL3().ATA == '1') then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteTFSRE0_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteTFSRE0_EL1(X{64}(t));
    end;
