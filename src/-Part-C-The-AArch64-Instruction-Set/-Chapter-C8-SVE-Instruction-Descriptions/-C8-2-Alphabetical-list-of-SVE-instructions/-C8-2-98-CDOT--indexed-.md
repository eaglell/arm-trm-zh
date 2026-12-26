##### ​C8.2.98 CDOT
(indexed)

##### C8.2.98 CDOT (indexed)

Complex integer dot product by indexed element

This instruction delimits the source vectors into pairs of 8-bit or 16-bit signed integer complex numbers. Within each pair, the complex numbers in the first source vector are multiplied by the corresponding complex numbers in the second source vector and the resulting wide real or wide imaginary part of the product is accumulated into a 32-bit or 64-bit destination vector element that overlaps all four of the elements that comprise a pair of complex number values in the first source vector.

As a result each instruction implicitly deinterleaves the real and imaginary components of their complex number inputs, so that the destination vector accumulates 4×wide real sums or 4×wide imaginary sums.

The complex numbers in the second source vector are rotated by 0, 90, 180, or 270 degrees in the direction from the positive real axis towards the positive imaginary axis, when considered in polar representation, by performing the following transformations prior to the dot product operations:

- If the rotation is \#0, the imaginary parts of the complex numbers in the second source vector are negated. The destination vector therefore accumulates the real parts of a complex dot product.
- If the rotation is \#90, the real and imaginary parts of the complex numbers the second source vector are swapped. The destination vector therefore accumulates the imaginary parts of a complex dot product.
- If the rotation is \#180, there is no transformation. The destination vector therefore accumulates the real parts of a complex conjugate dot product.
- If the rotation is \#270, the real parts of the complex numbers in the second source vector are negated and then swapped with the imaginary parts. The destination vector therefore accumulates the imaginary parts of a complex conjugate dot product.

The indexed form of these instructions select a single pair of complex numbers within each 128-bit segment of the second source vector as the multiplier for all pairs of complex numbers within the corresponding 128-bit segment of the first source vector. The complex number pairs within the second source vector are specified using an immediate index that selects the same complex number pair position within each 128-bit vector segment.

Each complex number is represented in a vector register as an even/odd pair of elements with the real part in the even-numbered element and the imaginary part in the odd-numbered element.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-98-CDOT--indexed-?lang=en#isa_cdot_z_zzzi_iclass_8_bit_to_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-98-CDOT--indexed-?lang=en#isa_cdot_z_zzzi_iclass_8_bit_to_32_bit">8-bit to 32-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-98-CDOT--indexed-?lang=en#isa_cdot_z_zzzi_iclass_16_bit_to_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-98-CDOT--indexed-?lang=en#isa_cdot_z_zzzi_iclass_16_bit_to_64_bit">16-bit to 64-bit</a>

###### 8-bit to 32-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3ed?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3ed" />

</div>

###### Encoding

<div>

    CDOT  <Zda>.S, <Zn>.B, <Zm>.B[<imm>], <const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let index : integer = UInt(i2);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let sel_a : integer{} = UInt(rot[0]);
    let sel_b : integer{} = UInt(NOT rot[0]);
    let sub_i : boolean = (rot[0] == rot[1]);

</div>

###### 16-bit to 64-bit

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8afb1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8afb1" />

</div>

###### Encoding

<div>

    CDOT  <Zda>.D, <Zn>.H, <Zm>.H[<imm>], <const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let index : integer = UInt(i1);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let sel_a : integer{} = UInt(rot[0]);
    let sel_b : integer{} = UInt(NOT rot[0]);
    let sub_i : boolean = (rot[0] == rot[1]);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_cdot_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_cdot_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_cdot_z_zzzi_zm__4">​</a>

For the “8-bit to 32-bit” variant: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_cdot_z_zzzi_zm__2">​</a>

For the “16-bit to 64-bit” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_cdot_z_zzzi_imm__40">​</a>

For the “8-bit to 32-bit” variant: is the immediate index of a group of four 8-bit values within each 128-bit vector segment, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_cdot_z_zzzi_imm__39">​</a>

For the “16-bit to 64-bit” variant: is the immediate index of a group of four 16-bit values within each 128-bit vector segment, in the range 0 to 1, encoded in the “i1” field.

<!-- -->

\<const\>  
<a href="" id="isa_cdot_z_zzzi_const__4">​</a>

Is the const specifier, encoded in “rot”:

| **rot** | **\<const\>** |
|---------|---------------|
| `00`    | `#0`          |
| `01`    | `#90`         |
| `10`    | `#180`        |
| `11`    | `#270`        |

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
            let elt1_r : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand1, 4 * e + 2 * i + 0);
            let elt1_i : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand1, 4 * e + 2 * i + 1);
            let elt2_a : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand2, 4 * s + 2 * i + sel_a);
            let elt2_b : bits(esize DIV 4) = GetElem{esize DIV 4, VL}(operand2, 4 * s + 2 * i + sel_b);
            if sub_i then
                res = (res + SInt(elt1_r) * SInt(elt2_a)) - SInt(elt1_i) * SInt(elt2_b);
            else
                res = res + SInt(elt1_r) * SInt(elt2_a) + SInt(elt1_i) * SInt(elt2_b);
            end;
        end;
        result = SetElem{VL, esize}(result, e, res);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
