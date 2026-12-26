##### ​D24.2.214
TPIDRRO_EL0, EL0 Read-Only Software Thread ID Register

##### D24.2.214 TPIDRRO_EL0, EL0 Read-Only Software Thread ID Register

The TPIDRRO_EL0 characteristics are:

Purpose  
Provides a location where software executing at EL1 or higher can store thread identifying information that is visible to software executing at EL0, for OS management purposes.

The PE makes no use of this register.

<!-- -->

Configuration  
AArch64 System register TPIDRRO_EL0 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-163-TPIDRURO--PL0-Read-Only-Software-Thread-ID-Register?lang=en#reg_aarch32_tpidruro" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-163-TPIDRURO--PL0-Read-Only-Software-Thread-ID-Register?lang=en#reg_aarch32_tpidruro">TPIDRURO[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to TPIDRRO_EL0 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TPIDRRO_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_tpidrro_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b4c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b4c" />

</div>

<span id="field_aarch64_tpidrro_el0_fieldset_0_threadid">ThreadID, bits \[63:0\]</span>  
Thread ID. Thread identifying information stored by software running at this Exception level.

###### Accessing TPIDRRO_EL0

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TPIDRRO_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0000'` | `'011'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif EffectivelyAtEL0NotInHost() then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TPIDRRO_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadTPIDRRO_EL0();
        end;
    elsif EffectivelyAtEL0InHost() then
        X{64}(t) = DirectReadTPIDRRO_EL0();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TPIDRRO_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadTPIDRRO_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadTPIDRRO_EL0();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTPIDRRO_EL0();
    end;

###### `MSR TPIDRRO_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'1101'` | `'0000'` | `'011'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().TPIDRRO_EL0 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            DirectWriteTPIDRRO_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteTPIDRRO_EL0(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteTPIDRRO_EL0(X{64}(t));
    end;
