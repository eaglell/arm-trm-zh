##### ​D24.2.212
TPIDR_EL2, EL2 Software Thread ID Register

##### D24.2.212 TPIDR_EL2, EL2 Software Thread ID Register

The TPIDR_EL2 characteristics are:

Purpose  
Provides a location where software executing at EL2 can store thread identifying information, for OS management purposes.

The PE makes no use of this register.

<!-- -->

Configuration  
AArch64 System register TPIDR_EL2 bits \[31:0\] are architecturally mapped to AArch32 System register <a href="/documentation/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-77-HTPIDR--Hyp-Software-Thread-ID-Register?lang=en#reg_aarch32_htpidr" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-G-The-AArch32-System-Level-Architecture/-Chapter-G8-AArch32-System-Register-Descriptions/-G8-2-General-system-control-registers/-G8-2-77-HTPIDR--Hyp-Software-Thread-ID-Register?lang=en#reg_aarch32_htpidr">HTPIDR[31:0]</a>.

This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to TPIDR_EL2 are <span class="small">UNDEFINED</span>.

If EL2 is not implemented and accesses to this register are not <span class="small">UNDEFINED</span>, this register is <span class="small">RES0</span> from EL3.

This register has no effect if EL2 is not enabled in the current Security state.

<!-- -->

Attributes  
TPIDR_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_tpidr_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4c4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4c4" />

</div>

<span id="field_aarch64_tpidr_el2_fieldset_0_threadid">ThreadID, bits \[63:0\]</span>  
Thread ID. Thread identifying information stored by software running at this Exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TPIDR_EL2

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TPIDR_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1101'` | `'0000'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            X{64}(t) = NVMem(0x090);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = DirectReadTPIDR_EL2();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTPIDR_EL2();
    end;

###### `MSR TPIDR_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'100'` | `'1101'` | `'0000'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'1x1'} then
            NVMem(0x090) = X{64}(t);
        elsif EffectiveHCR_EL2_NVx() IN {'xx1'} then
            AArch64_SystemAccessTrap(EL2, 0x18);
        else
            Undefined();
        end;
    elsif PSTATE.EL == EL2 then
        DirectWriteTPIDR_EL2(X{64}(t));
    elsif PSTATE.EL == EL3 then
        DirectWriteTPIDR_EL2(X{64}(t));
    end;
