##### ​C3.10.15 Floating-point integer binary
logarithm

##### C3.10.15 Floating-point integer binary logarithm

The floating-point integer binary logarithm instruction returns the signed integer base 2 logarithm of each floating-point input element \|x\| after normalization.

The instruction produces the unbiased exponent of x used in the representation of the floating-point value. For positive x, x = significand × 2<sup>exponent</sup>.

The integer results are placed in elements of the destination vector, which have the same width as the floating-point input elements:

- If x is normal, the result is the base 2 logarithm of x.

- If x is subnormal, the result corresponds to the normalized representation.

- If x is infinite, the result is 2<sup>(esize-1)</sup>-1.

- If x is ±0.0 or NaN, the result is -2<sup>(esize-1)</sup>.

*Inactive elements* in the destination vector register are not modified.

<div>

| Mnemonic | Instruction                                | See                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|----------|--------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `FLOGB`  | Floating-point base 2 logarithm as integer | <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-198-FLOGB?lang=en#isa_flogb_z_p_z" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-198-FLOGB?lang=en#isa_flogb_z_p_z">FLOGB</a> |

Table C3-214 Floating-point integer binary logarithm instruction

</div>
