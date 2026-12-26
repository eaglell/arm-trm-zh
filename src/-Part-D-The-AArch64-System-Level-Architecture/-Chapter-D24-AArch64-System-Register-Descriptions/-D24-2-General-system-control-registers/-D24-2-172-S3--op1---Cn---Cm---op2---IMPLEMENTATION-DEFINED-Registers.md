##### ​D24.2.172
S3_<op1>_<Cn>_<Cm>_<op2>,
IMPLEMENTATION DEFINED Registers

##### D24.2.172 S3\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, <span class="small">IMPLEMENTATION DEFINED</span> Registers

The S3\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\> characteristics are:

Purpose  
This area of the instruction set space is reserved for <span class="small">IMPLEMENTATION DEFINED</span> registers.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to S3\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\> are <span class="small">UNDEFINED</span>.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sysreg128" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-3-Armv9-A-architecture-extensions/-A2-3-5-The-Armv9-4-architecture-extension?lang=en#feat_feat_sysreg128">FEAT_SYSREG128</a> is implemented, each register in this space is a 128-bit register that can also be accessed as a 64-bit value. If it is accessed as a 64-bit register, accesses read and write bits \[63:0\] and do not modify bits \[127:64\].

<!-- -->

Attributes  
S3\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\> is a:

- 128-bit register when FEAT_SYSREG128 is implemented.
- 64-bit register otherwise.

###### Field descriptions

<span id="fieldset_aarch64_s3_op1_cn_cm_op2_fieldset_0">When FEAT_SYSREG128 is implemented:</span>  
<div id="aarch64_s3_op1_cn_cm_op2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4e4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4e4" />

</div>

<span id="field_aarch64_s3_op1_cn_cm_op2_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[127:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="fieldset_aarch64_s3_op1_cn_cm_op2_fieldset_1">Otherwise:</span>  
<div id="aarch64_s3_op1_cn_cm_op2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89add?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89add" />

</div>

<span id="field_aarch64_s3_op1_cn_cm_op2_fieldset_1_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Accessing S3\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, S3_<op1>_C<Cn>_C<Cm>_<op2>`

| **op0** | **op1**    | **CRn**  | **CRm**   | **op2**    |
|---------|------------|----------|-----------|------------|
| `'11'`  | `op1[2:0]` | `'1x11'` | `Cm[3:0]` | `op2[2:0]` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().TIDCP == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() then
            if HCR_EL2().TIDCP == '1' then
                if AArch64_EL0ImpDefTrapToEL2(op0, op1, CRn, CRm, op2, t) then
                    AArch64_SystemAccessTrap(EL2, 0x18);
                else
                    Undefined();
                end;
            elsif AArch64_EL0ImpDefTrap(op0, op1, CRn, CRm, op2, t) then
                AArch64_EL0SystemAccessImpDefTrap(op0, op1, CRn, CRm, op2, t, 0x18);
            elsif AArch64_EL0ImpDefUndef(op0, op1, CRn, CRm, op2, t) then
                Undefined();
            else
                AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
            end;
        else
            AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
    elsif PSTATE.EL == EL3 then
        AArch64_ImpDefSysRegRead(op0, op1, CRn, CRm, op2, t);
    end;

###### `MSR S3_<op1>_C<Cn>_C<Cm>_<op2>, <Xt>`

| **op0** | **op1**    | **CRn**  | **CRm**   | **op2**    |
|---------|------------|----------|-----------|------------|
| `'11'`  | `op1[2:0]` | `'1x11'` | `Cm[3:0]` | `op2[2:0]` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().TIDCP == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        elsif EL2Enabled() then
            if HCR_EL2().TIDCP == '1' then
                if AArch64_EL0ImpDefTrapToEL2(op0, op1, CRn, CRm, op2, t) then
                    AArch64_SystemAccessTrap(EL2, 0x18);
                else
                    Undefined();
                end;
            elsif AArch64_EL0ImpDefTrap(op0, op1, CRn, CRm, op2, t) then
                AArch64_EL0SystemAccessImpDefTrap(op0, op1, CRn, CRm, op2, t, 0x18);
            elsif AArch64_EL0ImpDefUndef(op0, op1, CRn, CRm, op2, t) then
                Undefined();
            else
                AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
            end;
        else
            AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
    elsif PSTATE.EL == EL3 then
        AArch64_ImpDefSysRegWrite(op0, op1, CRn, CRm, op2, t);
    end;

###### `When FEAT_SYSREG128 is implemented MRRS <Xt>, <Xt+1>, S3_<op1>_C<Cn>_C<Cm>_<op2>`

| **op0** | **op1**    | **CRn**  | **CRm**   | **op2**    |
|---------|------------|----------|-----------|------------|
| `'11'`  | `op1[2:0]` | `'1x11'` | `Cm[3:0]` | `op2[2:0]` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().TIDCP == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x14);
        elsif EffectivelyAtEL0NotInHost() && (!IsSCTLR2EL1Enabled() || SCTLR2_EL1().EnIDCP128 == '0') then
            AArch64_SystemAccessTraptoEL1orEL2(0x14);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EffectivelyAtEL0InHost() && (!IsSCTLR2EL2Enabled() || SCTLR2_EL2().EnIDCP128 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && HCR_EL2().TIDCP == '1' then
            if AArch64_EL0ImpDefTrapToEL2(op0, op1, CRn, CRm, op2, t) then
                AArch64_SystemAccessTrap(EL2, 0x14);
            else
                Undefined();
            end;
        elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        elsif EffectivelyAtEL0NotInHost() && EL2Enabled() then
            if AArch64_EL0ImpDefTrap(op0, op1, CRn, CRm, op2, t) then
                AArch64_EL0SystemAccessImpDefTrap(op0, op1, CRn, CRm, op2, t, 0x14);
            elsif AArch64_EL0ImpDefUndef(op0, op1, CRn, CRm, op2, t) then
                Undefined();
            else
                AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
            end;
        else
            AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL3 then
        AArch64_ImpDefSysRegRead128(op0, op1, CRn, CRm, op2, t, t2);
    end;

###### `When FEAT_SYSREG128 is implemented MSRR S3_<op1>_C<Cn>_C<Cm>_<op2>, <Xt>, <Xt+1>`

| **op0** | **op1**    | **CRn**  | **CRm**   | **op2**    |
|---------|------------|----------|-----------|------------|
| `'11'`  | `op1[2:0]` | `'1x11'` | `Cm[3:0]` | `op2[2:0]` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if EffectivelyAtEL0NotInHost() && SCTLR_EL1().TIDCP == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x14);
        elsif EffectivelyAtEL0NotInHost() && (!IsSCTLR2EL1Enabled() || SCTLR2_EL1().EnIDCP128 == '0') then
            AArch64_SystemAccessTraptoEL1orEL2(0x14);
        elsif EffectivelyAtEL0InHost() && SCTLR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EffectivelyAtEL0InHost() && (!IsSCTLR2EL2Enabled() || SCTLR2_EL2().EnIDCP128 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && EffectivelyAtEL0NotInHost() && HCR_EL2().TIDCP == '1' then
            if AArch64_EL0ImpDefTrapToEL2(op0, op1, CRn, CRm, op2, t) then
                AArch64_SystemAccessTrap(EL2, 0x14);
            else
                Undefined();
            end;
        elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        elsif EffectivelyAtEL0NotInHost() && EL2Enabled() then
            if AArch64_EL0ImpDefTrap(op0, op1, CRn, CRm, op2, t) then
                AArch64_EL0SystemAccessImpDefTrap(op0, op1, CRn, CRm, op2, t, 0x14);
            elsif AArch64_EL0ImpDefUndef(op0, op1, CRn, CRm, op2, t) then
                Undefined();
            else
                AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
            end;
        else
            AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif EL2Enabled() && (!IsHCRXEL2Enabled() || HCRX_EL2().EnIDCP128 == '0') then
            AArch64_SystemAccessTrap(EL2, 0x14);
        elsif HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && SCR_EL3().EnIDCP128 == '0' then
            if EL3SDDUndef() then
                Undefined();
            else
                AArch64_SystemAccessTrap(EL3, 0x14);
            end;
        else
            AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL3 then
        AArch64_ImpDefSysRegWrite128(op0, op1, CRn, CRm, op2, t, t2);
    end;
