##### ​C8.2.239
FMLS (indexed)

##### C8.2.239 FMLS (indexed)

Floating-point fused multiply-subtract by indexed element

This instruction multiplies the floating-point elements of the first source vector by the indexed floating-point element from the corresponding 128-bit segment of the second source vector. The products are subtracted without intermediate rounding from the corresponding floating-point elements of the destination vector.

The elements within the second source vector are specified using an immediate index that selects the same element position within each 128-bit vector segment.

This instruction is unpredicated.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-239-FMLS--indexed-?lang=en#isa_fmls_z_zzzi_iclass_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-239-FMLS--indexed-?lang=en#isa_fmls_z_zzzi_iclass_half_precision">Half-precision</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-239-FMLS--indexed-?lang=en#isa_fmls_z_zzzi_iclass_single_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-239-FMLS--indexed-?lang=en#isa_fmls_z_zzzi_iclass_single_precision">Single-precision</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-239-FMLS--indexed-?lang=en#isa_fmls_z_zzzi_iclass_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-239-FMLS--indexed-?lang=en#isa_fmls_z_zzzi_iclass_double_precision">Double-precision</a>

###### Half-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a3e2?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a3e2" />

</div>

###### Encoding

<div>

    FMLS  <Zda>.H, <Zn>.H, <Zm>.H[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let index : integer = UInt(i3h::i3l);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Single-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a2cb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a2cb" />

</div>

###### Encoding

<div>

    FMLS  <Zda>.S, <Zn>.S, <Zm>.S[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let index : integer = UInt(i2);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Double-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aba9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aba9" />

</div>

###### Encoding

<div>

    FMLS  <Zda>.D, <Zn>.D, <Zm>.D[<imm>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let index : integer = UInt(i1);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda);

</div>

###### Assembler Symbols

\<Zda\>  
<a href="" id="isa_fmls_z_zzzi_zda">​</a>

Is the name of the third source and destination scalable vector register, encoded in the “Zda” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmls_z_zzzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmls_z_zzzi_zm__4">​</a>

For the “Half-precision” and “Single-precision” variants: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_fmls_z_zzzi_zm__2">​</a>

For the “Double-precision” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_fmls_z_zzzi_imm__36">​</a>

For the “Half-precision” variant: is the immediate index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_fmls_z_zzzi_imm__55">​</a>

For the “Single-precision” variant: is the immediate index, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_fmls_z_zzzi_imm__54">​</a>

For the “Double-precision” variant: is the immediate index, in the range 0 to 1, encoded in the “i1” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let op1 : bits(VL) = Z{VL}(n);
    let op2 : bits(VL) = Z{VL}(m);
    var result : bits(VL) = Z{VL}(da);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        let elem2 : bits(esize) = GetElem{esize, VL}(op2, s);
        let op1elt : bits(esize) = GetElem{esize, VL}(op1, e);
        let elem1 : bits(esize) = FPNeg{esize}(op1elt, FPCR());
        let elem3 : bits(esize) = GetElem{esize, VL}(result, e);
        let sum : bits(esize) = FPMulAdd{esize}(elem3, elem1, elem2, FPCR());
        result = SetElem{VL, esize}(result, e, sum);
    end;
    Z{VL}(da) = result;

</div>

###### Operational Information

This instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` must be unpredicated.
- The `MOVPRFX` must specify the same destination register as this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of this instruction.
