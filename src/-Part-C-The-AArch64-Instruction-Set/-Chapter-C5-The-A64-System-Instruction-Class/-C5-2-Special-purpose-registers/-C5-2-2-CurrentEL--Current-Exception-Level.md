##### ​C5.2.2
CurrentEL, Current Exception Level

##### C5.2.2 CurrentEL, Current Exception Level

The CurrentEL characteristics are:

Purpose  
Holds the current Exception level.

<!-- -->

Configuration  
This register is present only when FEAT_AA64 is implemented. Otherwise, direct accesses to CurrentEL are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
CurrentEL is a 64-bit register.

###### Field descriptions

<div id="aarch64_currentel_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a268?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a268" />

</div>

<span id="field_aarch64_currentel_fieldset_0_reserved">Bits \[63:4\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_currentel_fieldset_0_el">EL, bits \[3:2\]</span>  
Current Exception level.

| **EL** | **Meaning** |
|--------|-------------|
| `'00'` | EL0.        |
| `'01'` | EL1.        |
| `'10'` | EL2.        |
| `'11'` | EL3.        |

When the Effective value of <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-61-HCR-EL2--Hypervisor-Configuration-Register?lang=en#reg_aarch64_hcr_el2">HCR_EL2</a>.NV is 1, EL1 read accesses to the CurrentEL register return the value of `'10'` in this field.

The reset behavior of this field is:

- On a Warm reset:
  - When the highest implemented Exception level is EL1, this field resets to `'01'`.
  - When the highest implemented Exception level is EL2, this field resets to `'10'`.
  - Otherwise, this field resets to `'11'`.

<!-- -->

<span id="field_AArch64_CurrentEL_fieldset_0_Reserved">Bits \[1:0\]</span>  
Reserved, <span class="small">RES0</span>.

###### Accessing CurrentEL

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS <Xt>, CurrentEL`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'11'`  | `'000'` | `'0100'` | `'0010'` | `'010'` |

    if !IsFeatureImplemented(FEAT_AA64) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        if EffectiveHCR_EL2_NVx() IN {'xx1'} then
            X{64}(t) = Zeros{60}::'10'::Zeros{2};
        else
            X{64}(t) = Zeros{60}::PSTATE.EL::Zeros{2};
        end;
    elsif PSTATE.EL == EL2 then
        X{64}(t) = Zeros{60}::PSTATE.EL::Zeros{2};
    elsif PSTATE.EL == EL3 then
        X{64}(t) = Zeros{60}::PSTATE.EL::Zeros{2};
    end;
