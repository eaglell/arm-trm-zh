##### ​C8.2.655
SQINCD (scalar)

##### C8.2.655 SQINCD (scalar)

Signed saturating increment scalar by multiple of 64-bit predicate constraint element count

This instruction determines the number of Active 64-bit elements implied by the named predicate constraint, multiplies that by an immediate in the range 1 to 16 inclusive, and then uses the result to increment the scalar destination. The result is saturated to the source general-purpose register’s signed integer range. A 32-bit saturated result is then sign-extended to 64 bits.

The named predicate constraint limits the number of Active elements in a single predicate to:

- A fixed number (VL1 to VL256)
- The largest power of two (POW2)
- The largest multiple of three or four (MUL3 or MUL4)
- All available, implicitly a multiple of two (ALL).

Unspecified or out of range constraint encodings generate an empty predicate or zero element count rather than Undefined Instruction exception.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-655-SQINCD--scalar-?lang=en#isa_sqincd_r_rs_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-655-SQINCD--scalar-?lang=en#isa_sqincd_r_rs_iclass_32_bit">32-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-655-SQINCD--scalar-?lang=en#isa_sqincd_r_rs_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-655-SQINCD--scalar-?lang=en#isa_sqincd_r_rs_iclass_64_bit">64-bit</a>

###### 32-bit

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a758?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a758" />

</div>

###### Encoding

<div>

    SQINCD  <Xdn>, <Wdn>{, <pattern>{, MUL #<imm>}}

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
    let unsigned : boolean = FALSE;
    let ssize : integer{} = 32;

</div>

###### 64-bit

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a802?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a802" />

</div>

###### Encoding

<div>

    SQINCD  <Xdn>{, <pattern>{, MUL #<imm>}}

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
    let unsigned : boolean = FALSE;
    let ssize : integer{} = 64;

</div>

###### Assembler Symbols

\<Xdn\>  
<a href="" id="isa_sqincd_r_rs_xdn">​</a>

Is the 64-bit name of the source and destination general-purpose register, encoded in the “Rdn” field.

<!-- -->

\<Wdn\>  
<a href="" id="isa_sqincd_r_rs_wdn">​</a>

Is the 32-bit name of the source and destination general-purpose register, encoded in the “Rdn” field.

<!-- -->

\<pattern\>  
<a href="" id="isa_sqincd_r_rs_pattern">​</a>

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
<a href="" id="isa_sqincd_r_rs_imm__45">​</a>

Is the immediate multiplier, in the range 1 to 16, defaulting to 1, encoded in the “imm4” field.

###### Operation

<div>

    CheckSVEEnabled();
    let count : integer = DecodePredCount(pat, esize);
    let operand1 : bits(ssize) = X{ssize}(dn);
    var result : bits(ssize);
    if unsigned then
        (result, -) = UnsignedSatQ{ssize}(UInt(operand1) + count * imm);
    else
        (result, -) = SignedSatQ{ssize}(SInt(operand1) + count * imm);
    end;
    X{64}(dn) = Extend{64}(result, unsigned);

</div>
