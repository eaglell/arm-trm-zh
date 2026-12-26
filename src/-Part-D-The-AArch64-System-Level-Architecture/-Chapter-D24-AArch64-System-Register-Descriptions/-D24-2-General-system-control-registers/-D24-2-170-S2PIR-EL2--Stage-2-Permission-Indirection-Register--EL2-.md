##### ​D24.2.170
S2PIR_EL2, Stage 2 Permission Indirection Register (EL2)

##### D24.2.170 S2PIR_EL2, Stage 2 Permission Indirection Register (EL2)

The S2PIR_EL2 characteristics are:

Purpose  
Stage 2 Permission Indirection Register for EL1&0 translation regime.

<!-- -->

Configuration  
This register is present only when FEAT_S2PIE is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to S2PIR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
S2PIR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_s2pir_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89890?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89890" />

</div>

<span id="field_aarch64_s2pir_el2_fieldset_0_permm">Perm\<m\>, bits \[4m+3:4m\], for m = 15 to 0</span>  
Represents stage 2 Base Permissions.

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

This field is permitted to be cached in a TLB.

When stage 2 Indirect Permission mechanism is disabled, the contents of this register are ignored.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing S2PIR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, S2PIR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'0010'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_S2PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x2B0);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadS2PIR_EL2();
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadS2PIR_EL2();
    end;

###### `MSR S2PIR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1010'` | `'0010'` | `'101'` |

    if !(IsFeatureImplemented(FEAT_S2PIE) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().PIEn == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x2B0) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().PIEn == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteS2PIR_EL2(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteS2PIR_EL2(X{64}(t));
    end;
