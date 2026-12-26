##### ​D24.10.1
CNTFRQ_EL0, Counter-timer Frequency Register

##### D24.10.1 CNTFRQ_EL0, Counter-timer Frequency Register

The CNTFRQ_EL0 characteristics are:

Purpose  
This register is provided so that software can discover the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-1-About-the-Generic-Timer/-D12-1-2-The-system-counter?lang=en#effective_frequency_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-1-About-the-Generic-Timer/-D12-1-2-The-system-counter?lang=en#effective_frequency_aarch64">effective frequency</a> of the system counter. It must be programmed with this value as part of system initialization. The value of the register is not interpreted by hardware.

<!-- -->

Configuration  
AArch64 System register CNTFRQ_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-1-CNTFRQ--Counter-timer-Frequency-register?lang=en#reg_aarch32_cntfrq" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-7-Generic-Timer-registers/-G8-7-1-CNTFRQ--Counter-timer-Frequency-register?lang=en#reg_aarch32_cntfrq">CNTFRQ[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CNTFRQ_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
CNTFRQ_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_cntfrq_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed899ee?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed899ee" />

</div>

<span id="field_aarch64_cntfrq_el0_fieldset_0_reserved">Bits \[63:32\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_cntfrq_el0_fieldset_0_clockfreq">ClockFreq, bits \[31:0\]</span>  
Clock frequency. Indicates the <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-1-About-the-Generic-Timer/-D12-1-2-The-system-counter?lang=en#effective_frequency_aarch64" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D12-The-Generic-Timer-in-AArch64-state/-D12-1-About-the-Generic-Timer/-D12-1-2-The-system-counter?lang=en#effective_frequency_aarch64">effective frequency</a> of the system counter, in Hz.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing CNTFRQ_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CNTFRQ_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if CNTKCTL_EL1().[EL0PCTEN,EL0VCTEN] == '00' then
            AArch64_SystemAccessTraptoEL1orEL2(0x18);
        else
            X{64}(t) = DirectReadCNTFRQ_EL0();
        end;
    elsif EffectivelyAtEL0InHost() then
        if CNTHCTL_EL2().[EL0PCTEN,EL0VCTEN] == '00' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadCNTFRQ_EL0();
        end;
    elsif PSTATE.EL == EL1 then
        X{64}(t) = DirectReadCNTFRQ_EL0();
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadCNTFRQ_EL0();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadCNTFRQ_EL0();
    end;

###### `MSR CNTFRQ_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1110'` | `'0000'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif IsHighestEL(PSTATE.EL) then
        DirectWriteCNTFRQ_EL0(X{64}(t));
    else
        Undefined();
    end;
