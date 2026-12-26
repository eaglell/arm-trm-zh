##### ​C8.2.285 INCB,
INCD, INCH, INCW (scalar)

##### C8.2.285 INCB, INCD, INCH, INCW (scalar)

Increment scalar by multiple of predicate constraint element count

This instruction determines the number of Active elements implied by the named predicate constraint, multiplies that by an immediate in the range 1 to 16 inclusive, and then uses the result to increment the scalar destination.

The named predicate constraint limits the number of Active elements in a single predicate to:

- A fixed number (VL1 to VL256)
- The largest power of two (POW2)
- The largest multiple of three or four (MUL3 or MUL4)
- All available, implicitly a multiple of two (ALL).

Unspecified or out of range constraint encodings generate an empty predicate or zero element count rather than Undefined Instruction exception.

It has encodings from 4 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_byte" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_byte">Byte</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_doubleword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_doubleword">Doubleword</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_halfword" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_halfword">Halfword</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_word" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-285-INCB--INCD--INCH--INCW--scalar-?lang=en#isa_incb_r_rs_iclass_word">Word</a>

###### Byte

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ad83?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ad83" />

</div>

###### Encoding

<div>

    INCB  <Xdn>{, <pattern>{, MUL #<imm>}}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8;
    let dn : integer = UInt(Rdn);
    let pat : bits(5) = pattern;
    let imm : integer = UInt(imm4) + 1;

</div>

###### Doubleword

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1d1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1d1" />

</div>

###### Encoding

<div>

    INCD  <Xdn>{, <pattern>{, MUL #<imm>}}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let dn : integer = UInt(Rdn);
    let pat : bits(5) = pattern;
    let imm : integer = UInt(imm4) + 1;

</div>

###### Halfword

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2db?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2db" />

</div>

###### Encoding

<div>

    INCH  <Xdn>{, <pattern>{, MUL #<imm>}}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let dn : integer = UInt(Rdn);
    let pat : bits(5) = pattern;
    let imm : integer = UInt(imm4) + 1;

</div>

###### Word

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a60d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a60d" />

</div>

###### Encoding

<div>

    INCW  <Xdn>{, <pattern>{, MUL #<imm>}}

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let dn : integer = UInt(Rdn);
    let pat : bits(5) = pattern;
    let imm : integer = UInt(imm4) + 1;

</div>

###### Assembler Symbols

\<Xdn\>  
<a href="" id="isa_incb_r_rs_xdn">​</a>

Is the 64-bit name of the source and destination general-purpose register, encoded in the “Rdn” field.

<!-- -->

\<pattern\>  
<a href="" id="isa_incb_r_rs_pattern">​</a>

Is the optional pattern specifier, defaulting to ALL, encoded in “pattern”:

| **pattern** | **\<pattern\>** |
|-------------|-----------------|
| `00000`     | `POW2`          |
| `00001`     | `VL1`           |
| `00010`     | `VL2`           |
| `00011`     | `VL3`           |
| `00100`     | `VL4`           |
| `00101`     | `VL5`           |
| `00110`     | `VL6`           |
| `00111`     | `VL7`           |
| `01000`     | `VL8`           |
| `01001`     | `VL16`          |
| `01010`     | `VL32`          |
| `01011`     | `VL64`          |
| `01100`     | `VL128`         |
| `01101`     | `VL256`         |
| `0111x`     | `#uimm5`        |
| `101x1`     | `#uimm5`        |
| `10110`     | `#uimm5`        |
| `1x0x1`     | `#uimm5`        |
| `1x010`     | `#uimm5`        |
| `1xx00`     | `#uimm5`        |
| `11101`     | `MUL4`          |
| `11110`     | `MUL3`          |
| `11111`     | `ALL`           |

<!-- -->

\<imm\>  
<a href="" id="isa_incb_r_rs_imm__45">​</a>

Is the immediate multiplier, in the range 1 to 16, defaulting to 1, encoded in the “imm4” field.

###### Operation

<div>

    CheckSVEEnabled();
    let count : integer = DecodePredCount(pat, esize);
    let operand1 : bits(64) = X{64}(dn);
    X{64}(dn) = operand1 + count * imm;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
