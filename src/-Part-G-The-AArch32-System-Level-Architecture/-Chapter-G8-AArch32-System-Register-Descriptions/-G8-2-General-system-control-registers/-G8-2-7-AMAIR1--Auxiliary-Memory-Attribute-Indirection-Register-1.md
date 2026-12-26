##### ​G8.2.7
AMAIR1, Auxiliary Memory Attribute Indirection Register
1

##### G8.2.7 AMAIR1, Auxiliary Memory Attribute Indirection Register 1

The AMAIR1 characteristics are:

Purpose  
When using the Long-descriptor format translation tables for stage 1 translations, provides <span class="small">IMPLEMENTATION DEFINED</span> memory attributes for the memory regions specified by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1">MAIR1</a>.

<!-- -->

Configuration  
This register is banked between AMAIR1 and AMAIR1_S and AMAIR1_NS.

AArch32 System register AMAIR1 bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-17-AMAIR-EL1--Auxiliary-Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_amair_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-17-AMAIR-EL1--Auxiliary-Memory-Attribute-Indirection-Register--EL1-?lang=en#reg_aarch64_amair_el1">AMAIR_EL1[63:32]</a>.

This register is present only when FEAT_AA32EL1 is implemented. Otherwise, direct accesses to AMAIR1 are <span class="small">UNDEFINED</span>.

When EL3 is using AArch32, write access to AMAIR1(S) is disabled when the **CP15SDISABLE** signal is asserted HIGH.

<!-- -->

Attributes  
AMAIR1 is a 32-bit register.

This register has the following instances:

- AMAIR1, when EL3 is not implemented or FEAT_AA64 is implemented.
- AMAIR1_S, when FEAT_AA32EL3 is implemented.
- AMAIR1_NS, when FEAT_AA32EL3 is implemented.

###### Field descriptions

<div id="aarch32_amair1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0c0?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0c0" />

</div>

This register is <span class="small">RES0</span> in the following cases:

- When an implementation does not provide any <span class="small">IMPLEMENTATION DEFINED</span> memory attributes.
- When the Long-descriptor translation table format is not used.

If EL3 is implemented and is using AArch32:

- AMAIR1(S) gives the value for memory accesses from Secure state.
- AMAIR1(NS) gives the value for memory accesses from Non-secure states other than Hyp mode.

Any <span class="small">IMPLEMENTATION DEFINED</span> memory attributes are additional qualifiers for the memory locations and must not change the architected behavior specified by <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-111-MAIR0--Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_mair0">MAIR0</a> and <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-112-MAIR1--Memory-Attribute-Indirection-Register-1?lang=en#reg_aarch32_mair1">MAIR1</a>.

In a typical implementation, <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-6-AMAIR0--Auxiliary-Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_amair0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-6-AMAIR0--Auxiliary-Memory-Attribute-Indirection-Register-0?lang=en#reg_aarch32_amair0">AMAIR0</a> and AMAIR1 split into eight one-byte fields, corresponding to the MAIRn.Attr\<n\> fields, but the architecture does not require them to do so.

<span id="field_aarch32_amair1_fieldset_0_implementation_defined"><span class="small">IMPLEMENTATION DEFINED</span>, bits \[31:0\]</span>  
<span class="small">IMPLEMENTATION DEFINED</span>.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing AMAIR1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1010'` | `'0011'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TRVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TRVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadAMAIR1_NS();
        else
            R(t) = DirectReadAMAIR1();
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            R(t) = DirectReadAMAIR1_NS();
        else
            R(t) = DirectReadAMAIR1();
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' then
            R(t) = DirectReadAMAIR1_S();
        else
            R(t) = DirectReadAMAIR1_NS();
        end;
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1010'` | `'0011'` | `'001'`  |

    if !IsFeatureImplemented(FEAT_AA32EL1) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HSTR_EL2().T10 == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HSTR().T10 == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TVM == '1' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TVM == '1' then
            AArch32_TakeHypTrapException(0x03);
        elsif HaveEL(EL3) && IsFeatureImplemented(FEAT_AA32EL3) && ELUsingAArch32(EL3) then
            DirectWriteAMAIR1_NS(R(t));
        else
            DirectWriteAMAIR1(R(t));
        end;
    elsif PSTATE.EL == EL2 then
        if HaveEL(EL3) && ELUsingAArch32(EL3) then
            DirectWriteAMAIR1_NS(R(t));
        else
            DirectWriteAMAIR1(R(t));
        end;
    elsif PSTATE.EL == EL3 then
        if SCR().NS == '0' && CP15SDISABLE == HIGH then
            Undefined();
        elsif SCR().NS == '0' && CP15SDISABLE2 == HIGH then
            Undefined();
        else
            if SCR().NS == '0' then
                DirectWriteAMAIR1_S(R(t));
            else
                DirectWriteAMAIR1_NS(R(t));
            end;
        end;
    end;
