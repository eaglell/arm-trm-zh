##### ​C5.2.17
SP_EL2, Stack Pointer (EL2)

##### C5.2.17 SP_EL2, Stack Pointer (EL2)

The SP_EL2 characteristics are:

Purpose  
Holds the stack pointer associated with EL2. The value of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel">SPSel</a>.SP determines the current stack pointer.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to SP_EL2 are <span class="small">UNDEFINED</span>.

This register has no effect if EL2 is not enabled in the current Security state.

This register is a Special-purpose register.

<!-- -->

Attributes  
SP_EL2 is a 64-bit register.

###### Field descriptions

<div id="aarch64_sp_el2_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9c6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9c6" />

</div>

<span id="field_aarch64_sp_el2_fieldset_0_stackpointer">StackPointer, bits \[63:0\]</span>  
Stack pointer.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing SP_EL2

This accessibility information only applies to accesses using the MRS or MSR instructions.

When the value of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel">SPSel</a>.SP is 1, this register is also accessible at EL2 as the current stack pointer.

> #### Note
>
> When the value of <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-19-SPSel--Stack-Pointer-Select?lang=en#reg_aarch64_spsel">SPSel</a>.SP is 0, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-15-SP-EL0--Stack-Pointer--EL0-?lang=en#reg_aarch64_sp_el0">SP_EL0</a> is used as the current stack pointer at all Exception levels.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, SP_EL2`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0100'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        X{64}(t) = DirectReadSP_EL2();
    end;

###### `MSR SP_EL2, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'110'` | `'0100'` | `'0001'` | `'000'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        DirectWriteSP_EL2(X{64}(t));
    end;
