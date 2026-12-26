##### ​C5.10.1
APAS, Associate PA space

##### C5.10.1 APAS, Associate PA space

The APAS characteristics are:

Purpose  
Associate a location with a specified PA space, for locations that are protected by a memory-side PAS filter.

<!-- -->

Configuration  
This instruction is present only when FEAT_RME_GPC3 is implemented and FEAT_AA64 is implemented. Otherwise, direct accesses to APAS are <span class="small">UNDEFINED</span>.

<!-- -->

Attributes  
APAS is a 64-bit System instruction.

###### Field descriptions

<div id="aarch64_apas_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ba4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ba4" />

</div>

<span id="field_aarch64_apas_fieldset_0_ns">NS, bit \[63\]</span>  
Together with the NSE field, selects the target physical address space.

| NSE   | NS    | Meaning                                                    |
|-------|-------|------------------------------------------------------------|
| `'0'` | `'0'` | If FEAT_Secure is implemented, Secure. Otherwise reserved. |
| `'0'` | `'1'` | Non-secure.                                                |
| `'1'` | `'0'` | Root.                                                      |
| `'1'` | `'1'` | Realm.                                                     |

<!-- -->

<span id="field_aarch64_apas_fieldset_0_nse">NSE, bit \[62\]</span>  
Together with the NS field, selects the target physical address space.

For a description of the values derived by evaluating NS and NSE together, see APAS.NS.

<!-- -->

<span id="field_aarch64_apas_fieldset_0_reserved">Bits \[61:56\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_apas_fieldset_0_pa">PA, bits \[55:6\]</span>  
Bits \[55:6\] of the Physical Address.

Bits of Xt corresponding to physical address bits above the implemented physical address size indicated in <a href="/documentation/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-D-The-AArch64-System-Level-Architecture/-Chapter-D24-AArch64-System-Register-Descriptions/-D24-2-General-system-control-registers/-D24-2-89-ID-AA64MMFR0-EL1--AArch64-Memory-Model-Feature-Register-0?lang=en#reg_aarch64_id_aa64mmfr0_el1">ID_AA64MMFR0_EL1</a>.PARange are <span class="small">RES0</span>. For example, if 44 bits of PA space are implemented, then Xt\[55:44\] are <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch64_APAS_fieldset_0_Reserved">Bits \[5:3\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch64_apas_fieldset_0_targetattributes">TargetAttributes, bits \[2:0\]</span>  
The Target Attributes field is encoded as follows:

| **TargetAttributes** | **Meaning**                                        |
|----------------------|----------------------------------------------------|
| `'000'`              | Default behavior applies.                          |
| `'001'..'111'`       | <span class="small">IMPLEMENTATION DEFINED</span>. |

###### Executing APAS

This instruction is not subject to any translation, permission checks, or granule protection checks.

This system instruction is an alias of the SYS instruction.

Accesses to this instruction use the following encodings in the System instruction encoding space:

###### `APAS <Xt>`

| **op0** | **op1** | **CRn**  | **CRm**  | **op2** |
|---------|---------|----------|----------|---------|
| `'01'`  | `'110'` | `'0111'` | `'0000'` | `'000'` |

    if !(IsFeatureImplemented(FEAT_RME_GPC3) && IsFeatureImplemented(FEAT_AA64)) then
        Undefined();
    elsif PSTATE.EL == EL0 then
        Undefined();
    elsif PSTATE.EL == EL1 then
        Undefined();
    elsif PSTATE.EL == EL2 then
        Undefined();
    elsif PSTATE.EL == EL3 then
        AArch64_APAS(X{64}(t));
    end;
