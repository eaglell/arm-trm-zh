##### ​C5.2.15
SP_EL0, Stack Pointer (EL0)

##### C5.2.15 SP_EL0, Stack Pointer (EL0)

The SP_EL0 characteristics are:

Purpose  
Holds the stack pointer associated with EL0. At higher Exception levels, this is used as the current stack pointer when the value of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel">SPSel</a>.SP is 0.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SP_EL0 are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
SP_EL0 is a 64-bit register.

###### Field descriptions

<div id="aarch64_sp_el0_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a81b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a81b" />

</div>

<span id="field_aarch64_sp_el0_fieldset_0_stackpointer">StackPointer, bits \[63:0\]</span>  
Stack pointer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SP_EL0

When the value of PSTATE.SP is 0, this register is accessible at all Exception levels as the current stack pointer.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SP_EL0`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if PSTATE.SP == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadSP_EL0();
        end;
    elsif PSTATE.EL == EL2 then
        if PSTATE.SP == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadSP_EL0();
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.SP == '0' then
            Undefined();
        else
            X{64}(t) = DirectReadSP_EL0();
        end;
    end;

###### `MSR SP_EL0, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if PSTATE.SP == '0' then
            Undefined();
        else
            DirectWriteSP_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL2 then
        if PSTATE.SP == '0' then
            Undefined();
        else
            DirectWriteSP_EL0(X{64}(t));
        end;
    elsif PSTATE.EL == EL3 then
        if PSTATE.SP == '0' then
            Undefined();
        else
            DirectWriteSP_EL0(X{64}(t));
        end;
    end;
