##### ​C8.2.505 ORR
(immediate)

##### C8.2.505 ORR (immediate)

Bitwise inclusive OR with immediate (unpredicated)

This instruction performs a bitwise inclusive OR between an immediate and each 64-bit element of the source vector, and destructively places the results in the corresponding elements of the source vector. The immediate is a 64-bit value consisting of a single run of ones or zeros repeating every 2, 4, 8, 16, 32, or 64 bits. This instruction is unpredicated.

This instruction is used by the pseudo-instruction <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-499-ORN--immediate-?lang=en#isa_orn_orr_z_zi" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-499-ORN--immediate-?lang=en#isa_orn_orr_z_zi">ORN (immediate)</a>.

###### SVE

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed898b2?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed898b2" />

</div>

###### Encoding

<div>

    ORR  <Zdn>.<T>, <Zdn>.<T>, #<const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let dn : integer = UInt(Zdn);
    var imm : bits(64);
    var undef : boolean;
    (undef, imm, -) = DecodeBitMasks{64}(imm13[12], imm13[5:0], imm13[11:6], TRUE);
    if undef then
        EndOfDecode(Decode_UNDEF);
    end;

</div>

###### Assembler Symbols

\<Zdn\>  
<a href="" id="isa_orr_z_zi_zdn__2">​</a>

Is the name of the source and destination scalable vector register, encoded in the “Zdn” field.

<!-- -->

\<T\>  
<a href="" id="isa_orr_z_zi_t__12">​</a>

Is the size specifier, encoded in “imm13”:

| **imm13**       | **\<T\>**  |
|-----------------|------------|
| `0xxxxxx0xxxxx` | `S`        |
| `0xxxxxx10xxxx` | `H`        |
| `0xxxxxx110xxx` | `B`        |
| `0xxxxxx1110xx` | `B`        |
| `0xxxxxx11110x` | `B`        |
| `0xxxxxx11111x` | `RESERVED` |
| `1xxxxxxxxxxxx` | `D`        |

<!-- -->

\<const\>  
<a href="" id="isa_orr_z_zi_const">​</a>

Is a 64, 32, 16, or 8-bit bitmask consisting of replicated 2, 4, 8, 16, 32, or 64-bit fields, each field containing a rotated run of nonzero bits, encoded in the “imm13” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 64;
    let operand : bits(VL) = Z{VL}(dn);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let element1 : bits(64) = GetElem{64, VL}(operand, e);
        result = SetElem{VL, 64}(result, e, element1 OR imm);
    end;
    Z{VL}(dn) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
