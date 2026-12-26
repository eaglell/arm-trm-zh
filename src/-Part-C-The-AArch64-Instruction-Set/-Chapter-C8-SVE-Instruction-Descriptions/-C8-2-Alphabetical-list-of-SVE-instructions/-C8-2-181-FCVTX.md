##### ​C8.2.181
FCVTX

##### C8.2.181 FCVTX

Double-precision convert to single-precision, rounding to odd (predicated)

This instruction converts Active double-precision elements from the source vector to single-precision, rounding to Odd, and places the results in the even-numbered 32-bit elements of the destination vector, while setting the odd-numbered elements to zero. Inactive elements in the destination vector register remain unmodified or are set to zero, depending on whether merging or zeroing predication is selected.

Rounding to Odd (aka Von Neumann rounding) permits a two-step conversion from double-precision to half-precision without incurring intermediate rounding errors.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-181-FCVTX?lang=en#isa_fcvtx_z_p_z_iclass_double_precision_to_single_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-181-FCVTX?lang=en#isa_fcvtx_z_p_z_iclass_double_precision_to_single_precision_merging">Double-precision to single-precision, merging</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-181-FCVTX?lang=en#isa_fcvtx_z_p_z_iclass_double_precision_to_single_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-181-FCVTX?lang=en#isa_fcvtx_z_p_z_iclass_double_precision_to_single_precision_zeroing">Double-precision to single-precision, zeroing</a>

###### Double-precision to single-precision, merging

###### (FEAT_SVE2 \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2d5?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2d5" />

</div>

###### Encoding

<div>

    FCVTX  <Zd>.S, <Pg>/M, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 64;
    let d_esize : integer{} = 32;
    let merging : boolean = TRUE;

</div>

###### Double-precision to single-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e61?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e61" />

</div>

###### Encoding

<div>

    FCVTX  <Zd>.S, <Pg>/Z, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 64;
    let d_esize : integer{} = 32;
    let merging : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fcvtx_z_p_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_fcvtx_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcvtx_z_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    var result : bits(VL) = if merging then Z{VL}(d) else Zeros{VL};
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element : bits(esize) = GetElem{esize, VL}(operand, e);
            let res : bits(d_esize) = FPConvertSVE{d_esize, s_esize}(element[s_esize-1:0],
                                                                   FPCR(), FPRounding_ODD);
            result = SetElem{VL, esize}(result, e, ZeroExtend{esize}(res));
        end;
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

For the Double-precision to single-precision, merging variant:

The merging variant of this instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and the merging variant of this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as the merging variant of this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of the merging variant of this instruction.
- The `MOVPRFX` must specify the same destination register as the merging variant of this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of the merging variant of this instruction.
