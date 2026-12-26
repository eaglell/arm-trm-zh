##### ​D24.2.226
VNCR_EL2, Virtual Nested Control Register

##### D24.2.226 VNCR_EL2, Virtual Nested Control Register

The VNCR_EL2 characteristics are:

Purpose  
When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_nv2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-5-The-Armv8-4-architecture-extension?lang=en#feat_feat_nv2">FEAT_NV2</a> is implemented, holds the base address that is used to define the memory location that is accessed by transformed reads and writes of System registers.

<!-- -->

Configuration  
This register is present only when FEAT_NV2 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to VNCR_EL2 are <span class="small">UNDEFINED</span>.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
VNCR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_vncr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a37d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a37d" />

</div>

<span id="field_aarch64_vncr_el2_fieldset_0_baddr">BADDR, bits \[63:12\]</span>  
Base Address. When a register read/write is transformed to be a Load or Store, the address of the load/store is to VNCR_EL2.BADDR:Offset\<11:0\>.

Bits\[63:n\] are RESS where n is one of the following:

- If <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_lva3">FEAT_LVA3</a> is implemented, n is 57.
- Otherwise, if <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-3-The-Armv8-2-architecture-extension?lang=en#feat_feat_lva">FEAT_LVA</a> is implemented, n is 53.
- If FEAT_LVA is not implemented, n is 49.

If the bits marked as RESS do not all have the same value as bit\[n-1\], then there is a <span class="small">CONSTRAINED UNPREDICTABLE</span> choice between:

- Generating a Translation fault when translating the transformed register read/write.
- The bits behave as the same value as bit\[n-1\] for all purposes other than reading back the register.
- The bits are treated as the same value as bit\[n-1\] for all purposes.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch64_vncr_el2_fieldset_0_reserved">Bits \[11:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing VNCR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, VNCR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0010'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_NV2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x0B0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadVNCR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadVNCR_EL2();
    end;

###### `MSR VNCR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'0010'` | `'0010'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_NV2) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x0B0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteVNCR_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteVNCR_EL2(X{64}(t));
    end;
