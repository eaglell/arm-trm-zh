##### ​G8.2.68
HIFAR, Hyp Instruction Fault Address Register

##### G8.2.68 HIFAR, Hyp Instruction Fault Address Register

The HIFAR characteristics are:

Purpose  
Holds the virtual address of the faulting address that caused a synchronous Prefetch Abort exception that is taken to Hyp mode.

<!-- -->

Configuration  
AArch32 System register HIFAR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-48-FAR-EL2--Fault-Address-Register--EL2-?lang=en#reg_aarch64_far_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-48-FAR-EL2--Fault-Address-Register--EL2-?lang=en#reg_aarch64_far_el2">FAR_EL2[63:32]</a>.

AArch32 System register HIFAR bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-102-IFAR--Instruction-Fault-Address-Register?lang=en#reg_aarch32_ifar">IFAR[31:0]</a> (IFAR_S) when EL2 is implemented and EL3 is implemented.

This register is present only when FEAT_AA32EL2 is implemented. Otherwise, direct accesses to HIFAR are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

<!-- -->

Attributes  
HIFAR is a 32-bit register.

###### Field descriptions

<div id="aarch32_hifar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a110?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a110" />

</div>

<span id="field_aarch32_hifar_fieldset_0_va">VA, bits \[31:0\]</span>  
VA of faulting address of synchronous Prefetch Abort exception taken to Hyp mode.

On a Data Abort exception, this register is <span class="small">UNKNOWN</span>.

Any execution in a Non-secure EL1 or Non-secure EL0 mode makes this register <span class="small">UNKNOWN</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing HIFAR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0110'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T6 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T6 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadHIFAR();
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            R(t) = DirectReadHIFAR();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'100'`  | `'0110'` | `'0000'` | `'010'`  |

    if !IsFeatureImplemented(FEAT_AA32EL2) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T6 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T6 == '1' then
            AArch32_TakeHypTrapException(0x03);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteHIFAR(R(t));
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            Undefined();
        else
            DirectWriteHIFAR(R(t));
        end;
    end;
