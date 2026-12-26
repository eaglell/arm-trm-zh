##### ​G8.7.1
CNTFRQ, Counter-timer Frequency register

##### G8.7.1 CNTFRQ, Counter-timer Frequency register

The CNTFRQ characteristics are:

Purpose  
This register is provided so that software can discover the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G6-The-Generic-Timer-in-AArch32-state/-G6-1-About-the-Generic-Timer-in-AArch32-state/-G6-1-2-The-system-counter?lang=en#effective_frequency_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G6-The-Generic-Timer-in-AArch32-state/-G6-1-About-the-Generic-Timer-in-AArch32-state/-G6-1-2-The-system-counter?lang=en#effective_frequency_aarch32">effective frequency</a> of the system counter. It must be programmed with this value as part of system initialization. The value of the register is not interpreted by hardware.

<!-- -->

Configuration  
AArch32 System register CNTFRQ bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-1-CNTFRQ-EL0--Counter-timer-Frequency-Register?lang=en#reg_aarch64_cntfrq_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-10-Generic-Timer-registers/-D24-10-1-CNTFRQ-EL0--Counter-timer-Frequency-Register?lang=en#reg_aarch64_cntfrq_el0">CNTFRQ_EL0[31:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to CNTFRQ are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTFRQ is a 32-bit register.

###### Field descriptions

<div id="aarch32_cntfrq_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad46?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad46" />

</div>

<span id="field_aarch32_cntfrq_fieldset_0_clockfreq">ClockFreq, bits \[31:0\]</span>  
Clock frequency. Indicates the <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G6-The-Generic-Timer-in-AArch32-state/-G6-1-About-the-Generic-Timer-in-AArch32-state/-G6-1-2-The-system-counter?lang=en#effective_frequency_aarch32" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G6-The-Generic-Timer-in-AArch32-state/-G6-1-About-the-Generic-Timer-in-AArch32-state/-G6-1-2-The-system-counter?lang=en#effective_frequency_aarch32">effective frequency</a> of the system counter, in Hz.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTFRQ

Accesses to this register use the following encodings in the System register encoding space:

###### `MRC{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1110'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        if IsFeatureImplemented(FEAT_AA64EL1) && !ELUsingAArch32(EL1) && EffectivelyAtEL0NotInHost() && CNTKCTL_EL1().[EL0PCTEN,EL0VCTEN] == '00' then
            AArch64_AArch32SystemAccessTraptoEL1orEL2(0x03);
        elsif IsFeatureImplemented(FEAT_AA32EL1) && ELUsingAArch32(EL1) && CNTKCTL().PL0PCTEN == '0' && CNTKCTL().PL0VCTEN == '0' then
            if EL2Enabled() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && HCR_EL2().TGE == '1' then
                AArch64_AArch32SystemAccessTrap(EL2, 0x03);
            elsif EL2Enabled() && IsFeatureImplemented(FEAT_AA32EL2) && ELUsingAArch32(EL2) && HCR().TGE == '1' then
                AArch32_TakeHypTrapException(0x00);
            else
                Undefined();
            end;
        elsif EffectivelyAtEL0InHost() && IsFeatureImplemented(FEAT_AA64EL2) && !ELUsingAArch32(EL2) && CNTHCTL_EL2().[EL0PCTEN,EL0VCTEN] == '00' then
            AArch64_AArch32SystemAccessTrap(EL2, 0x03);
        else
            R(t) = DirectReadCNTFRQ();
        end;
    elsif PSTATE.EL == EL1 then
        R(t) = DirectReadCNTFRQ();
    elsif PSTATE.EL == EL2 then
        R(t) = DirectReadCNTFRQ();
    elsif PSTATE.EL == EL3 then
        R(t) = DirectReadCNTFRQ();
    end;

###### `MCR{<c>}{<q>} <coproc>, {#}<opc1>, <Rt>, <CRn>, <CRm>{, {#}<opc2>}`

| **coproc** | **opc1** | **CRn**  | **CRm**  | **opc2** |
|------------|----------|----------|----------|----------|
| `'1111'`   | `'000'`  | `'1110'` | `'0000'` | `'000'`  |

    if !IsFeatureImplemented(FEAT_AA32) then
        Undefined();
    elsif IsHighestEL(PSTATE.EL) then
        DirectWriteCNTFRQ(R(t));
    else
        Undefined();
    end;
