##### ​C8.2.256 FMUL
(indexed)

##### C8.2.256 FMUL (indexed)

Floating-point multiply by indexed element

This instruction multiplies all floating-point elements within each 128-bit segment of the first source vector by the specified element in the corresponding second source vector segment. The results are placed in the corresponding elements of the destination vector.

The elements within the second source vector are specified using an immediate index that selects the same element position within each 128-bit vector segment. This instruction is unpredicated.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-256-FMUL--indexed-?lang=en#isa_fmul_z_zzi_iclass_half_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-256-FMUL--indexed-?lang=en#isa_fmul_z_zzi_iclass_half_precision">Half-precision</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-256-FMUL--indexed-?lang=en#isa_fmul_z_zzi_iclass_single_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-256-FMUL--indexed-?lang=en#isa_fmul_z_zzi_iclass_single_precision">Single-precision</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-256-FMUL--indexed-?lang=en#isa_fmul_z_zzi_iclass_double_precision" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-256-FMUL--indexed-?lang=en#isa_fmul_z_zzi_iclass_double_precision">Double-precision</a>

###### Half-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7b6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7b6" />

</div>

###### Encoding

<div>

    FMUL  <Zd>.H, <Zn>.H, <Zm>.H[<imm>]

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
    let d : integer = UInt(Zd);

</div>

###### Single-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ccb?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ccb" />

</div>

###### Encoding

<div>

    FMUL  <Zd>.S, <Zn>.S, <Zm>.S[<imm>]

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
    let d : integer = UInt(Zd);

</div>

###### Double-precision

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aaa5?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aaa5" />

</div>

###### Encoding

<div>

    FMUL  <Zd>.D, <Zn>.D, <Zm>.D[<imm>]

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
    let d : integer = UInt(Zd);

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fmul_z_zzi_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fmul_z_zzi_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fmul_z_zzi_zm__4">​</a>

For the “Half-precision” and “Single-precision” variants: is the name of the second source scalable vector register Z0-Z7, encoded in the “Zm” field.

<a href="" id="isa_fmul_z_zzi_zm__2">​</a>

For the “Double-precision” variant: is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<imm\>  
<a href="" id="isa_fmul_z_zzi_imm__36">​</a>

For the “Half-precision” variant: is the immediate index, in the range 0 to 7, encoded in the “i3h:i3l” fields.

<a href="" id="isa_fmul_z_zzi_imm__55">​</a>

For the “Single-precision” variant: is the immediate index, in the range 0 to 3, encoded in the “i2” field.

<a href="" id="isa_fmul_z_zzi_imm__54">​</a>

For the “Double-precision” variant: is the immediate index, in the range 0 to 1, encoded in the “i1” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer = VL DIV esize;
    let eltspersegment : integer = 128 DIV esize;
    let op1 : bits(VL) = Z{VL}(n);
    let op2 : bits(VL) = Z{VL}(m);
    var result : bits(VL);
    for e = 0 to elements-1 do
        let segmentbase : integer = e - e MOD eltspersegment;
        let s : integer = segmentbase + index;
        let elem2 : bits(esize) = GetElem{esize, VL}(op2, s);
        let elem1 : bits(esize) = GetElem{esize, VL}(op1, e);
        let product : bits(esize) = FPMul{esize}(elem1, elem2, FPCR());
        result = SetElem{VL, esize}(result, e, product);
    end;
    Z{VL}(d) = result;

</div>
