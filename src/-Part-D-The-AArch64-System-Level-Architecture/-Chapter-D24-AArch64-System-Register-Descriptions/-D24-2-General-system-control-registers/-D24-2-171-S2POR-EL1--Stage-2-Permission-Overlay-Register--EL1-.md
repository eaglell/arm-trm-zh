##### ​D24.2.171
S2POR_EL1, Stage 2 Permission Overlay Register (EL1)

##### D24.2.171 S2POR_EL1, Stage 2 Permission Overlay Register (EL1)

The S2POR_EL1 characteristics are:

Purpose  
Stage 2 Permission Overlay Register for EL1&0 translation regime.

<!-- -->

Configuration  
This register is present only when FEAT_S2POE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to S2POR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
S2POR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_s2por_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a44c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a44c" />

</div>

<span id="field_aarch64_s2por_el1_fieldset_0_permm">Perm\<m\>, bits \[4m+3:4m\], for m = 15 to 0</span>  
Configures stage 2 Overlay Permissions.

| **Perm\<m\>** | **Meaning**                      |
|---------------|----------------------------------|
| `'0000'`      | No Access.                       |
| `'0001'`      | Reserved - treated as No Access. |
| `'0010'`      | MRO.                             |
| `'0011'`      | MRO-TL1.                         |
| `'0100'`      | WO.                              |
| `'0101'`      | Reserved - treated as No Access. |
| `'0110'`      | MRO-TL0.                         |
| `'0111'`      | MRO-TL01.                        |
| `'1000'`      | RO.                              |
| `'1001'`      | RO+uX.                           |
| `'1010'`      | RO+pX.                           |
| `'1011'`      | RO+puX.                          |
| `'1100'`      | RW.                              |
| `'1101'`      | RW+uX.                           |
| `'1110'`      | RW+pX.                           |
| `'1111'`      | RW+puX.                          |

This field is not permitted to be cached in a TLB.

When stage 2 Permission Overlay mechanism is disabled, this register is ignored.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing S2POR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, S2POR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0010'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_S2POE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TRVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().nS2POR_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x2B8);
        else
            X{64}(t) = DirectReadS2POR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadS2POR_EL1();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadS2POR_EL1();
    end;

###### `MSR S2POR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1010'` | `'0010'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_S2POE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && !(EffectivelyAtEL0InHost() || EffectivelyAtEL0NotInHost() || PSTATE.EL == EL3) && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TVM == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().nS2POR_EL1 == '0' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        elsif HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x2B8) = X{64}(t);
        else
            DirectWriteS2POR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteS2POR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteS2POR_EL1(X{64}(t));
    end;
