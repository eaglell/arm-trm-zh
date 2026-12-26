##### ​C8.2.171
FCMLA (indexed)

##### C8.2.171 FCMLA (indexed)

Floating-point complex multiply-add by indexed element

This instruction multiplies the duplicated real components for rotations 0 and 180, or imaginary components for rotations 90 and 270, of the floating-point complex numbers in each 128-bit segment of the first source vector by the specified complex number in the corresponding the second source vector segment rotated by 0, 90, 180, or 270 degrees in the direction from the positive real axis towards the positive imaginary axis, when considered in polar representation.

This instruction then destructively adds the products to the corresponding components of the complex numbers in the addend and destination vector, without intermediate rounding.

These transformations permit the creation of a variety of multiply-add and multiply-subtract operations on complex numbers by combining two of these instructions with the same vector operands but with rotations that are 90 degrees apart.

Each complex number is represented in a vector register as an even/odd pair of elements with the real part in the even-numbered element and the imaginary part in the odd-numbered element.

The complex numbers within the second source vector are specified using an immediate index that selects the same complex number position within each 128-bit vector segment. This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-171-FCMLA--indexed-?lang=en#isa_fcmla_z_zzzi_iclass_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-171-FCMLA--indexed-?lang=en#isa_fcmla_z_zzzi_iclass_half_precision">Half-precision</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-171-FCMLA--indexed-?lang=en#isa_fcmla_z_zzzi_iclass_single_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-171-FCMLA--indexed-?lang=en#isa_fcmla_z_zzzi_iclass_single_precision">Single-precision</a>

###### Half-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89956?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89956" />

</div>

###### Encoding

<div>

    FCMLA  <Zda>.H, <Zn>.H, <Zm>.H[<imm>], <const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let index : integer{} = UInt(i2);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let sel_a : integer{} = UInt(rot[0]);
    let sel_b : integer{} = UInt(NOT rot[0]);
    let neg_i : boolean = (rot[1] == ‘1’);
    let neg_r : boolean = (rot[0] != rot[1]);

</div>

###### Single-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897cf?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897cf" />

</div>

###### Encoding

<div>

    FCMLA  <Zda>.S, <Zn>.S, <Zm>.S[<imm>], <const>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let index : integer{} = UInt(i1);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);
    let sel_a : integer{} = UInt(rot[0]);
    let sel_b : integer{} = UInt(NOT rot[0]);
    let neg_i : boolean = (rot[1] == ‘1’);
    let neg_r : boolean = (rot[0] != rot[1]);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fcmla_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcmla_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fcmla_z_zzzi_zm__4">​</a>

For the “Half-precision” variant: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_fcmla_z_zzzi_zm__2">​</a>

For the “Single-precision” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_fcmla_z_zzzi_imm__51">​</a>

For the “Half-precision” variant: is the index of a Real and Imaginary pair, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_fcmla_z_zzzi_imm__52">​</a>

For the “Single-precision” variant: is the index of a Real and Imaginary pair, in the range 0 to 1, encoded in the “i1” field.

<!-- -->

\<const\>  
<a href="" id="isa_fcmla_z_zzzi_const__4">​</a>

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
    let pairs : integer{} = VL DIV (2 * esize);
    let pairspersegment : integer{} = 128 DIV (2 * esize);
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    let operand3 : bits(VL) = Z{VL}(da);
    var result : bits(VL);
    for p = 0 to pairs-1 do
        let segmentbase : integer{} = p - p MOD pairspersegment;
        let s : integer{} = segmentbase + index;
        var addend_r : bits(esize) = GetElem{esize, VL}(operand3, 2 * p + 0);
        var addend_i : bits(esize) = GetElem{esize, VL}(operand3, 2 * p + 1);
        let elt1_a : bits(esize) = GetElem{esize, VL}(operand1, 2 * p + sel_a);
        var elt2_a : bits(esize) = GetElem{esize, VL}(operand2, 2 * s + sel_a);
        var elt2_b : bits(esize) = GetElem{esize, VL}(operand2, 2 * s + sel_b);
        if neg_r then elt2_a = FPNeg{esize}(elt2_a, FPCR()); end;
        if neg_i then elt2_b = FPNeg{esize}(elt2_b, FPCR()); end;
        addend_r = FPMulAdd{esize}(addend_r, elt1_a, elt2_a, FPCR());
        addend_i = FPMulAdd{esize}(addend_i, elt1_a, elt2_b, FPCR());
        result = SetElem{VL, esize}(result, 2 * p + 0, addend_r);
        result = SetElem{VL, esize}(result, 2 * p + 1, addend_i);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
