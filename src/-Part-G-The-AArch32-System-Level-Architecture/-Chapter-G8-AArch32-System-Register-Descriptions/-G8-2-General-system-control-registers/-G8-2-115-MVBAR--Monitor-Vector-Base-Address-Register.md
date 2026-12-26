##### ​G8.2.115
MVBAR, Monitor Vector Base Address Register

##### G8.2.115 MVBAR, Monitor Vector Base Address Register

The MVBAR characteristics are:

Purpose  
When EL3 is implemented and can use AArch32, holds the vector base address for any exception that is taken to Monitor mode.

Secure software must program the MVBAR with the required initial value as part of the PE boot sequence.

<!-- -->

Configuration  
This register is present only when FEAT_AA32EL3 is implemented. Otherwise, direct accesses to MVBAR are <span class="small">UNDEFINED</span>.

It is <span class="small">IMPLEMENTATION DEFINED</span> whether MVBAR\[0\] has a fixed value and ignored writes, or takes the last value written to it.

On a Warm reset into EL3 using AArch32, the reset value of MVBAR is an <span class="small">IMPLEMENTATION DEFINED</span> choice between the following:

- MVBAR\[31:5\] = an <span class="small">IMPLEMENTATION DEFINED</span> value, which might be <span class="small">UNKNOWN</span>, MVBAR\[4:1\] = <span class="small">RES0</span>, and MVBAR\[0\] = 0.
- MVBAR\[31:1\] = an <span class="small">IMPLEMENTATION DEFINED</span> value that is bits\[31:1\] of the AArch32 reset address, and MVBAR\[0\] = 1.

<!-- -->

Attributes  
MVBAR is a 32-bit register.

###### Field descriptions

<span id="fieldset_aarch32_mvbar_fieldset_0">When programmed with a vector base address:</span>  
<div id="aarch32_mvbar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a111?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a111" />

</div>

<span id="field_aarch32_mvbar_fieldset_0_vba">VBA, bits \[31:5\]</span>  
Vector Base Address. Bits\[31:5\] of the base address of the exception vectors for exceptions taken to this Exception level. Bits\[4:0\] of an exception vector are the exception offset.

<span id="field_aarch32_mvbar_fieldset_0_reserved">Reserved, bits \[4:0\]</span>  
Reserved, see Configurations.

###### Accessing MVBAR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1100'` | `'0000'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL3) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if IsHighestEL(EL1) then
            R(t) = DirectReadRVBAR();
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        if IsHighestEL(EL2) then
            R(t) = DirectReadRVBAR();
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadMVBAR();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1100'` | `'0000'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL3) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T12 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T12 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif IsFeatureImplemented(FEAT_AA64EL3) && !ELUsingAArch32(EL3) && IsCurrentSecurityState(SS_Secure) then
            AArch64_AArch32SystemAccessTrap(EL3, 0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if CP15SDISABLE == HIGH then
            Undefined();
        elsif CP15SDISABLE2 == HIGH then
            Undefined();
        else
            DirectWriteMVBAR(R(t));
        end;
    end;
