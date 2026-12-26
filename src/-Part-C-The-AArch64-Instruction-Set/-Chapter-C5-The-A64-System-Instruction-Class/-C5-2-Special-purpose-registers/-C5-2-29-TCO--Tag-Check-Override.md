##### ​C5.2.29 TCO,
Tag Check Override

##### C5.2.29 TCO, Tag Check Override

The TCO characteristics are:

Purpose  
When FEAT_MTE is implemented, this register allows tag checks to be disabled globally.

When <a href="/documentation/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-A-Arm-Architecture-Introduction-and-Overview/-Chapter-A2-A-profile-Architecture-Extensions/-A2-2-Armv8-A-architecture-extensions/-A2-2-6-The-Armv8-5-architecture-extension?lang=en#feat_feat_mte2">FEAT_MTE2</a> is not implemented, it is <span class="small">IMPLEMENTATION DEFINED</span> if accesses to this register access PSTATE.TCO or are RAZ/WI.

<!-- -->

Configuration  
This register is present only when FEAT_MTE is implemented. Otherwise, direct accesses to TCO are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
TCO is a 64-bit register.

###### Field descriptions

<div id="aarch64_tco_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ada4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ada4" />

</div>

<span id="field_aarch64_tco_fieldset_0_reserved">Bits \[63:26\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_tco_fieldset_0_tco">TCO, bit \[25\]</span>  
Allows memory tag checks to be globally disabled.

| **TCO** | **Meaning**                                        |
|---------|----------------------------------------------------|
| `'0'`   | Loads and Stores are not affected by this control. |
| `'1'`   | Loads and Stores are unchecked.                    |

<!-- -->

<span id="field_AArch64_TCO_fieldset_0_Reserved">Bits \[24:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing TCO

For information about the operation of the MSR (immediate) accessor, see <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C6-A64-Base-Instruction-Descriptions/-C6-2-Alphabetical-list-of-A64-base-instructions/-C6-2-290-MSR--immediate-?lang=en#isa_msr_imm">MSR (immediate)</a>.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, TCO`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'111'` |

    if !IsFeatureImplemented(FEAT_MTE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        X{64}(t) = Zeros{38}::PSTATE.TCO::Zeros{25};
    elsif PSTATE.EL == EL1 then
        X{64}(t) = Zeros{38}::PSTATE.TCO::Zeros{25};
    elsif PSTATE.EL == EL2 then
        X{64}(t) = Zeros{38}::PSTATE.TCO::Zeros{25};
    elsif PSTATE.EL == EL3 then
        X{64}(t) = Zeros{38}::PSTATE.TCO::Zeros{25};
    end;

###### `MSR TCO, <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'011'` | `'0100'` | `'0010'` | `'111'` |

    if !IsFeatureImplemented(FEAT_MTE) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        PSTATE.TCO = X{64}(t)[25];
    elsif PSTATE.EL == EL1 then
        PSTATE.TCO = X{64}(t)[25];
    elsif PSTATE.EL == EL2 then
        PSTATE.TCO = X{64}(t)[25];
    elsif PSTATE.EL == EL3 then
        PSTATE.TCO = X{64}(t)[25];
    end;

###### `MSR TCO, #<imm>`

| **op0** | **op1** | **CRn**  | **op2** |
|---------|---------|----------|---------|
| `'00'`  | `'011'` | `'0100'` | `'100'` |
