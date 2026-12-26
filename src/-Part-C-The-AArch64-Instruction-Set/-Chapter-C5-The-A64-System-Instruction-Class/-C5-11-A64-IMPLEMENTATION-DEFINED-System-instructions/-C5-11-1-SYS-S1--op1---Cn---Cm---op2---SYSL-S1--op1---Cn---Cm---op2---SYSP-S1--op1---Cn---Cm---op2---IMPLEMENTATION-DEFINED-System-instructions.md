##### ​C5.11.1 SYS
S1_<op1>_<Cn>_<Cm>_<op2>, SYSL
S1_<op1>_<Cn>_<Cm>_<op2>, SYSP
S1_<op1>_<Cn>_<Cm>_<op2>, IMPLEMENTATION
DEFINED System instructions

##### C5.11.1 SYS S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSL S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSP S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, <span class="small">IMPLEMENTATION DEFINED</span> System instructions

The SYS S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSL S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSP S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\> characteristics are:

Purpose  
This area of the System instruction encoding space is reserved for <span class="small">IMPLEMENTATION DEFINED</span> System instructions.

<!-- -->

Configuration  
This instruction is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SYS S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSL S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSP S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\> are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
SYS S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSL S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSP S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\> is a:

- 128-bit System instruction when FEAT_SYSINSTR128 is implemented.
- 64-bit System instruction otherwise.

###### Field descriptions

<span id="fieldset_aarch64_s1_op1_cn_cm_op2_fieldset_0">When FEAT_SYSINSTR128 is implemented:</span>  
<div id="aarch64_s1_op1_cn_cm_op2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f21?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f21" />

</div>

<span id="field_aarch64_s1_op1_cn_cm_op2_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[127:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

<!-- -->

<span id="fieldset_aarch64_s1_op1_cn_cm_op2_fieldset_1">Otherwise:</span>  
<div id="aarch64_s1_op1_cn_cm_op2_fieldset_1_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89afe?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89afe" />

</div>

<span id="field_aarch64_s1_op1_cn_cm_op2_fieldset_1_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[63:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

###### Executing SYS S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSL S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>, SYSP S1\_\<op1\>\_\<Cn\>\_\<Cm\>\_\<op2\>

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `SYS #<op1>, <Cn>, <Cm>, #<op2>{, <Xt>}`

| **op0** | **op1**    | **CRn**  | **CRm**   | **op2**    |
|---------|------------|----------|-----------|------------|
| `'01'`  | `op1[2:0]` | `'1x11'` | `Cm[3:0]` | `op2[2:0]` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().TIDCP == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
    elsif PSTATE.EL == EL3 then
        AArch64_ImpDefSysInstr(op0, op1, CRn, CRm, op2, t);
    end;

###### `SYSL <Xt>, #<op1>, <Cn>, <Cm>, #<op2>`

| **op0** | **op1**    | **CRn**  | **CRm**   | **op2**    |
|---------|------------|----------|-----------|------------|
| `'01'`  | `op1[2:0]` | `'1x11'` | `Cm[3:0]` | `op2[2:0]` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().TIDCP == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
    elsif PSTATE.EL == EL3 then
        AArch64_ImpDefSysInstrWithResult(op0, op1, CRn, CRm, op2, t);
    end;

###### `When FEAT_SYSINSTR128 is implemented SYSP #<op1>, <Cn>, <Cm>, #<op2>{, <Xt>, <Xt2>}`

| **op0** | **op1**    | **CRn**  | **CRm**   | **op2**    |
|---------|------------|----------|-----------|------------|
| `'01'`  | `op1[2:0]` | `'1x11'` | `Cm[3:0]` | `op2[2:0]` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if SCTLR_EL1().TIDCP == '1' then
            AArch64_SystemAccessTraptoEL1orEL2(0x14);
        else
            AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif EffectivelyAtEL0InHost() then
        if SCTLR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        else
            AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && HCR_EL2().TIDCP == '1' then
            AArch64_SystemAccessTrap(EL2, 0x14);
        else
            AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
        end;
    elsif PSTATE.EL == EL2 then
        AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
    elsif PSTATE.EL == EL3 then
        AArch64_ImpDefSysInstr128(op0, op1, CRn, CRm, op2, t, t2);
    end;
