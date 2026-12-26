##### ​G8.2.8
APSR, Application Program Status Register

##### G8.2.8 APSR, Application Program Status Register

The APSR characteristics are:

Purpose  
Hold program status and control information.

> #### Note
>
> Some of the fields in this register are permitted to return the value of the PSTATE field on a read. This is an exception to the general rule that an <span class="small">UNKNOWN</span> field must not return information that cannot be obtained, at the current Privilege level, by an architected mechanism.

For more information see <a href="/documentation/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjagbhbh" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-E-The-AArch32-Application-Level-Architecture/-Chapter-E1-The-AArch32-Application-Level-Programmers--Model/-E1-2-The-Application-level-programmers--model-in-AArch32-state/-E1-2-4-Process-state--PSTATE?lang=en#cjagbhbh">‘The Application Program Status Register, APSR’</a>.

<!-- -->

Configuration  
This register is present only when FEAT_AA32 is implemented. Otherwise, direct accesses to APSR are <span class="small">UNDEFINED</span>.

This register is a Special-purpose register.

<!-- -->

Attributes  
APSR is a 32-bit register.

###### Field descriptions

<div id="aarch32_apsr_fieldset_0_fieldset_diagram" class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acc1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acc1" />

</div>

<span id="field_aarch32_apsr_fieldset_0_n">N, bit \[31\]</span>  
Negative condition flag. Set to bit\[31\] of the result of the last flag-setting instruction. If the result is regarded as a two’s complement signed integer, then N is set to 1 if the result was negative, and N is set to 0 if the result was positive or zero.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_z">Z, bit \[30\]</span>  
Zero condition flag. Set to 1 if the result of the last flag-setting instruction was zero, and to 0 otherwise. A result of zero often indicates an equal result from a comparison.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_c">C, bit \[29\]</span>  
Carry condition flag. Set to 1 if the last flag-setting instruction resulted in a carry condition, for example an unsigned overflow on an addition.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_v">V, bit \[28\]</span>  
Overflow condition flag. Set to 1 if the last flag-setting instruction resulted in an overflow condition, for example a signed overflow on an addition.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_q">Q, bit \[27\]</span>  
Cumulative saturation bit. Set to 1 to indicate that overflow or saturation occurred in some instructions.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_reserved">Bits \[26:23\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="fieldset_aarch32_apsr_fieldset_0_pan">PAN, bit \[22\]</span>  
<span id="field_aarch32_apsr_fieldset_0_pan_pan">When FEAT_PAN is implemented:</span>  
Privileged Access Never. This field is <span class="small">UNKNOWN</span>, but is permitted to return the value of PSTATE.PAN field. On writes, this field is treated as Do-Not-Modify.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<span id="field_aarch32_apsr_fieldset_0_pan_reserved">Otherwise:</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_AArch32_APSR_fieldset_0_Reserved">Bits \[21:20\]</span>  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_ge">GE, bits \[19:16\]</span>  
Greater than or Equal flags, for parallel addition and subtraction.

<!-- -->

Bits \[15:10\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_e">E, bit \[9\]</span>  
Endianness. This field is <span class="small">UNKNOWN</span>, but is permitted to return the value of PSTATE.E field. On writes, this field is treated as Do-Not-Modify.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_a">A, bit \[8\]</span>  
SError exception mask. This field is <span class="small">UNKNOWN</span>, but is permitted to return the value of PSTATE.A field. On writes, this field is treated as Do-Not-Modify.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_i">I, bit \[7\]</span>  
IRQ interrupt mask. This field is <span class="small">UNKNOWN</span>, but is permitted to return the value of PSTATE.I field. On writes, this field is treated as Do-Not-Modify.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_f">F, bit \[6\]</span>  
FIQ interrupt mask. This field is <span class="small">UNKNOWN</span>, but is permitted to return the value of PSTATE.F field. On writes, this field is treated as Do-Not-Modify.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

<!-- -->

Bit \[5\]  
Reserved, <span class="small">RES0</span>.

<!-- -->

<span id="field_aarch32_apsr_fieldset_0_m4_0">M\[4:0\], bits \[4:0\]</span>  
Mode. This field is <span class="small">UNKNOWN</span>, but is permitted to return the value of PSTATE.M\[4:0\] field. On writes, this field is treated as Do-Not-Modify.

The reset behavior of this field is:

- On a Warm reset, this field resets to an architecturally <span class="small">UNKNOWN</span> value.

###### Accessing APSR

APSR can be read using the MRS instruction and written using the MSR (register) or MSR (immediate) instructions.

The MSR (register) and MRS instructions used to access APSR are data-independent-time instructions as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
