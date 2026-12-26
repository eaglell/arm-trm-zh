##### ​D24.2.53
GMID_EL1, Multiple tag transfer ID Register

##### D24.2.53 GMID_EL1, Multiple tag transfer ID Register

The GMID_EL1 characteristics are:

Purpose  
Indicates the block size that is accessed by the LDGM and STGM System instructions.

<!-- -->

Configuration  
This register is present only when FEAT_MTE2 is implemented. Otherwise, direct accesses to GMID_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
GMID_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_gmid_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bec?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bec" />

</div>

<span id="field_aarch64_gmid_el1_fieldset_0_reserved">Bits \[63:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_gmid_el1_fieldset_0_bs">BS, bits \[3:0\]</span>  
Log<sub>2</sub> of the block size in words. The minimum supported size is 16B (value == 2) and the maximum is 256B (value == 6).

The value of this field is an <span class="small">IMPLEMENTATION DEFINED</span> choice of:

| **BS**   | **Meaning**                 |
|----------|-----------------------------|
| `'0010'` | The block size is 4 words.  |
| `'0011'` | The block size is 8 words.  |
| `'0100'` | The block size is 16 words. |
| `'0101'` | The block size is 32 words. |
| `'0110'` | The block size is 64 words. |

Access to this field is RO.

###### Accessing GMID_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, GMID_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'001'` | `'0000'` | `'0000'` | `'100'` |

    if !IsFeatureImplemented(FEAT_MTE2) then
        UnimplementedIDRegister();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID5 == '1' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_IDST) then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TID5 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID5 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadGMID_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && IsFeatureImplemented(FEAT_IDTE3) && SCR_EL3().TID5 == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadGMID_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadGMID_EL1();
    end;
