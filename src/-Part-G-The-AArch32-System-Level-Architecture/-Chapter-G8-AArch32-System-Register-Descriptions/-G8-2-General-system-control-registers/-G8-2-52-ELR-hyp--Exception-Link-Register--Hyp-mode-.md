##### ​G8.2.52
ELR_hyp, Exception Link Register (Hyp mode)

##### G8.2.52 ELR_hyp, Exception Link Register (Hyp mode)

The ELR_hyp characteristics are:

Purpose  
When taking an exception to Hyp mode, holds the address to return to.

<!-- -->

Configuration  
AArch32 System register ELR_hyp bits \[31:0\] are architecturally mapped to AArch64 System register <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-6-ELR-EL2--Exception-Link-Register--EL2-?lang=en#reg_aarch64_elr_el2" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C5-The-A64-System-Instruction-Class/-C5-2-Special-purpose-registers/-C5-2-6-ELR-EL2--Exception-Link-Register--EL2-?lang=en#reg_aarch64_elr_el2">ELR_EL2[31:0]</a>.

This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to ELR_hyp are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
ELR_hyp is a 32-bit register.

###### Field descriptions

<div id="aarch32_elr_hyp_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac10?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac10" />

</div>

<span id="field_aarch32_elr_hyp_fieldset_0_addr">ADDR, bits \[31:0\]</span>  
Return address.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing ELR_hyp

ELR_hyp is accessible only at Hyp mode and Monitor mode.

Accesses to this register use the following encodings in the System register encoding space:

###### `MRS{<c>}{<q>} <Rd>, ELR_hyp`

| **R** | **M** | **M1**   |
|-------|-------|----------|
| `'0'` | `'1'` | `'1110'` |

###### `MSR{<c>}{<q>} ELR_hyp, <Rn>`

| **R** | **M** | **M1**   |
|-------|-------|----------|
| `'0'` | `'1'` | `'1110'` |
