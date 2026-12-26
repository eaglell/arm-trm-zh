##### ​D24.2.213
TPIDR_EL3, EL3 Software Thread ID Register

##### D24.2.213 TPIDR_EL3, EL3 Software Thread ID Register

The TPIDR_EL3 characteristics are:

Purpose  
Provides a location where software executing at EL3 can store thread identifying information, for OS management purposes.

The PE makes no use of this register.

<!-- -->

Configuration  
This register is present only when EL3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to TPIDR_EL3 are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
TPIDR_EL3 is a 64-bit register.

###### Field descriptions

<div id="aarch64_tpidr_el3_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89dd1?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89dd1" />

</div>

<span id="field_aarch64_tpidr_el3_fieldset_0_threadid">ThreadID, bits \[63:0\]</span>  
Thread ID. Thread identifying information stored by software running at this Exception level.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing TPIDR_EL3

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TPIDR_EL3`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1101'` | `'0000'` | `'010'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadTPIDR_EL3();
    end;

###### `MSR TPIDR_EL3, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'1101'` | `'0000'` | `'010'` |

    if !(HaveEL(EL3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        if IsFeatureImplemented(FEAT_FGWTE3) && FGWTE3_EL3().TPIDR_EL3 == '1' then
            AArch64_SystemAccessTrap(EL3, 0x18);
        else
            DirectWriteTPIDR_EL3(X{64}(t));
        end;
    end;
