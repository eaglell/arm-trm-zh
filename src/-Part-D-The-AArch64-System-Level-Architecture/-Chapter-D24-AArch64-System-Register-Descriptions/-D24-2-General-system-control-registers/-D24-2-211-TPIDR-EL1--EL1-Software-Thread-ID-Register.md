##### ​D24.2.211
TPIDR_EL1, EL1 Software Thread ID Register

##### D24.2.211 TPIDR_EL1, EL1 Software Thread ID Register

The TPIDR_EL1 characteristics are:

Purpose  
Provides a location where software executing at EL1 can store thread identifying information, for OS management purposes.

The PE makes no use of this register.

<!-- -->

Configuration  
AArch64 System register TPIDR_EL1 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-162-TPIDRPRW--PL1-Software-Thread-ID-Register?lang=en#reg_aarch32_tpidrprw" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-162-TPIDRPRW--PL1-Software-Thread-ID-Register?lang=en#reg_aarch32_tpidrprw">TPIDRPRW[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to TPIDR_EL1 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TPIDR_EL1 is a 64-bit register.

###### Field descriptions

<div id="aarch64_tpidr_el1_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a09c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a09c" />

</div>

<span id="field_aarch64_tpidr_el1_fieldset_0_threadid">ThreadID, bits \[63:0\]</span>  
Thread ID. Thread identifying information stored by software running at this Exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TPIDR_EL1

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TPIDR_EL1`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1101'` | `'0000'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGRTR_EL2().TPIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            X{64}(t) = DirectReadTPIDR_EL1();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadTPIDR_EL1();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTPIDR_EL1();
    end;

###### `MSR TPIDR_EL1, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'1101'` | `'0000'` | `'100'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EL2Enabled() && IsFeatureImplemented(FEAT_FGT) && (!HaveEL(EL3) || SCR_EL3().FGTEn == '1') && HFGWTR_EL2().TPIDR_EL1 == '1' then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            DirectWriteTPIDR_EL1(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteTPIDR_EL1(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteTPIDR_EL1(X{64}(t));
    end;
