##### ​C8.2.830
UDOT (2-way, indexed)

##### C8.2.830 UDOT (2-way, indexed)

Unsigned integer dot product by indexed element (two-way)

This instruction calculates the dot product of a pair of unsigned 8-bit or 16-bit integer values held in each 16-bit or 32-bit element of the first source vector multiplied by a pair of unsigned 8-bit or 16-bit integer values in an indexed 16-bit or 32-bit element of the second source vector, and then destructively adds the widened dot product to the corresponding 16-bit or 32-bit element of the destination vector.

The groups within the second source vector are specified using an immediate index that selects the same group position within each 128-bit vector segment.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-830-UDOT--2-way--indexed-?lang=en#isa_udot_z32_zzzi_iclass_8_bit_to_16_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-830-UDOT--2-way--indexed-?lang=en#isa_udot_z32_zzzi_iclass_8_bit_to_16_bit">8-bit to 16-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-830-UDOT--2-way--indexed-?lang=en#isa_udot_z32_zzzi_iclass_16_bit_to_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-830-UDOT--2-way--indexed-?lang=en#isa_udot_z32_zzzi_iclass_16_bit_to_32_bit">16-bit to 32-bit</a>

###### 8-bit to 16-bit

###### (FEAT_SVE2p3 \|\| FEAT_SME2p3)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b21a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b21a" />

</div>

###### Encoding

<div>

    UDOT  <Zda>.H, <Zn>.B, <Zm>.B[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p3) && !IsFeatureImplemented(FEAT_SME2p3) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let index : integer = UInt(i3h::i3l);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### 16-bit to 32-bit

###### (FEAT_SME2 \|\| FEAT_SVE2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89814?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89814" />

</div>

###### Encoding

<div>

    UDOT  <Zda>.S, <Zn>.H, <Zm>.H[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) && !IsFeatureImplemented(FEAT_SVE2p1) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let index : integer = UInt(i2);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_udot_z32_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_udot_z32_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_udot_z32_zzzi_zm__4">​</a>

Is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_udot_z32_zzzi_imm__53">​</a>

For the “8-bit to 16-bit” variant: is the immediate index of a pair of 8-bit elements within each 128-bit vector segment, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_udot_z32_zzzi_imm__35">​</a>

For the “16-bit to 32-bit” variant: is the immediate index of a pair of 16-bit elements within each 128-bit vector segment, in the range 0 to 3, encoded in the “i2” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        var res : bits(esize) = GetElem{esize, VL}(operand3, e);
        for i = 0 to 1 do
            let element1 : integer = UInt(GetElem{esize DIV 2, VL}(operand1, 2 * e + i));
            let element2 : integer = UInt(GetElem{esize DIV 2, VL}(operand2, 2 * s + i));
            res = res + element1 * element2;
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
