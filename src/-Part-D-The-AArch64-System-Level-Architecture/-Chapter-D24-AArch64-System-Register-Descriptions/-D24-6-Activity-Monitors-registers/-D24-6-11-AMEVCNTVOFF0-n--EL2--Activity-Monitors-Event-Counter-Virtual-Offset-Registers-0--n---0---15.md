##### ​D24.6.11 AMEVCNTVOFF0<n>_EL2,
Activity Monitors Event Counter Virtual Offset Registers 0, n = 0 -
15

##### D24.6.11 AMEVCNTVOFF0\<n\>\_EL2, Activity Monitors Event Counter Virtual Offset Registers 0, n = 0 - 15

The AMEVCNTVOFF0\<n\>\_EL2 characteristics are:

Purpose  
Holds the 64-bit virtual offset for architected activity monitor events.

<!-- -->

Configuration  
This register is present only when FEAT_AMUv1p1 is implemented. Otherwise, direct accesses to AMEVCNTVOFF0\<n\>\_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
AMEVCNTVOFF0\<n\>\_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_amevcntvoff0_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899cd?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899cd" />

</div>

<span id="field_aarch64_amevcntvoff0_el2_fieldset_0_voffset">VOffset, bits \[63:0\]</span>  
Virtual offset.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing AMEVCNTVOFF0\<n\>\_EL2

If \<n\> is not 0, 2 or 3, reads and writes of AMEVCNTVOFF0\<n\>\_EL2 are <span class="small">UNDEFINED</span>.

The register with index n is accessed using the encoding with index m, when n == m.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, AMEVCNTVOFF0<m>_EL2 ; Where m = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**  |
|---------|---------|----------|---------------|----------|
| `'11'`  | `'100'` | `'1101'` | `'100'::m[3]` | `m[2:0]` |

    let m:integer = UInt(CRm[0]::op2[2:0]);

    if !IsFeatureImplemented(FEAT_AMUv1p1) then
        Undefined();
    elsif m >= 4 then
        Undefined();
    elsif !(m IN {0, 2, 3}) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().AMVOFFEN == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0xA00 + (8 * m));
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().AMVOFFEN == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            X{64}(t) = DirectReadAMEVCNTVOFF0_EL2(m);
        end;
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadAMEVCNTVOFF0_EL2(m);
    end;

###### `MSR AMEVCNTVOFF0<m>_EL2, <Xt> ; Where m = 0-15`

| **op0** | **op1** | **CRn**  | **CRm**       | **op2**  |
|---------|---------|----------|---------------|----------|
| `'11'`  | `'100'` | `'1101'` | `'100'::m[3]` | `m[2:0]` |

    let m:integer = UInt(CRm[0]::op2[2:0]);

    if !IsFeatureImplemented(FEAT_AMUv1p1) then
        Undefined();
    elsif m >= 4 then
        Undefined();
    elsif !(m IN {0, 2, 3}) then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && CPTR_EL3().TAM == '1' then
        Undefined();
    elsif HaveEL(EL3) && PSTATE.EL == EL2 && EL3SDDUndefPriority() && SCR_EL3().AMVOFFEN == '0' then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0xA00 + (8 * m)) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().AMVOFFEN == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        elsif HaveEL(EL3) && CPTR_EL3().TAM == '1' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x18);
            end;
        else
            DirectWriteAMEVCNTVOFF0_EL2(m, X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        DirectWriteAMEVCNTVOFF0_EL2(m, X{64}(t));
    end;
