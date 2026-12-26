##### ​G8.2.46
DFAR, Data Fault Address Register

##### G8.2.46 DFAR, Data Fault Address Register

The DFAR characteristics are:

Purpose  
Holds the virtual address of the faulting address that caused a synchronous Data Abort exception.

<!-- -->

Configuration  
This register is banked between DFAR and DFAR_S and DFAR_NS.

AArch32 System register DFAR bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-47-FAR-EL1--Fault-Address-Register--EL1-?lang=en#reg_aarch64_far_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-47-FAR-EL1--Fault-Address-Register--EL1-?lang=en#reg_aarch64_far_el1">FAR_EL1[31:0]</a>.

AArch32 System register DFAR bits \[31:0\] (DFAR_S) are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-67-HDFAR--Hyp-Data-Fault-Address-Register?lang=en#reg_aarch32_hdfar">HDFAR[31:0]</a> when FEAT_AA32EL2 is implemented and FEAT_AA32EL3 is implemented.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to DFAR are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
DFAR is a 32-bit register.

This register has the following instances:

- DFAR, when EL3 is not implemented or FEAT_AA64 is implemented.
- DFAR_S, when FEAT_AA32EL3 is implemented.
- DFAR_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<div id="aarch32_dfar_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8addf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8addf" />

</div>

<span id="field_aarch32_dfar_fieldset_0_va">VA, bits \[31:0\]</span>  
VA of faulting address of synchronous Data Abort exception.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing DFAR

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0110'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T6 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T6 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadDFAR_NS();
        else
            R(t) = DirectReadDFAR();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadDFAR_NS();
        else
            R(t) = DirectReadDFAR();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadDFAR_S();
        else
            R(t) = DirectReadDFAR_NS();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'0110'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T6 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T6 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteDFAR_NS(R(t));
        else
            DirectWriteDFAR(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            DirectWriteDFAR_NS(R(t));
        else
            DirectWriteDFAR(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            DirectWriteDFAR_S(R(t));
        else
            DirectWriteDFAR_NS(R(t));
        end;
    end;
