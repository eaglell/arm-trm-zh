##### ​C8.2.824
UCVTF (predicated)

##### C8.2.824 UCVTF (predicated)

Unsigned integer convert to floating-point (predicated)

This instruction converts to floating-point from the unsigned integer in each Active element of the source vector, and places the results in the corresponding elements of the destination vector. Inactive elements in the destination vector register remain unmodified or are set to zero, depending on whether merging or zeroing predication is selected.

If the input elements are smaller than the output elements, only input elements aligned with the output size are considered. All other input elements are ignored. If the input elements are larger than the output elements, output elements aligned with the input elements are written, and all other output elements are set to zero.

It has encodings from 14 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_16_bit_to_half_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_16_bit_to_half_precision_merging">16-bit to half-precision, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_16_bit_to_half_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_16_bit_to_half_precision_zeroing">16-bit to half-precision, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_half_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_half_precision_merging">32-bit to half-precision, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_half_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_half_precision_zeroing">32-bit to half-precision, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_single_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_single_precision_merging">32-bit to single-precision, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_single_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_single_precision_zeroing">32-bit to single-precision, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_double_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_double_precision_merging">32-bit to double-precision, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_double_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_32_bit_to_double_precision_zeroing">32-bit to double-precision, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_half_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_half_precision_merging">64-bit to half-precision, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_half_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_half_precision_zeroing">64-bit to half-precision, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_single_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_single_precision_merging">64-bit to single-precision, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_single_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_single_precision_zeroing">64-bit to single-precision, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_double_precision_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_double_precision_merging">64-bit to double-precision, merging</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_double_precision_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-824-UCVTF--predicated-?lang=en#isa_ucvtf_z_p_z_iclass_64_bit_to_double_precision_zeroing">64-bit to double-precision, zeroing</a>

###### 16-bit to half-precision, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b2eb?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b2eb" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.H, <Pg>/M, <Zn>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 16;
    let d_esize : integer{} = 16;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### 16-bit to half-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b09a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b09a" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.H, <Pg>/Z, <Zn>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 16;
    let d_esize : integer{} = 16;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### 32-bit to half-precision, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a14c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a14c" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.H, <Pg>/M, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 32;
    let d_esize : integer{} = 16;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### 32-bit to half-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a664?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a664" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.H, <Pg>/Z, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 32;
    let d_esize : integer{} = 16;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### 32-bit to single-precision, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a955?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a955" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.S, <Pg>/M, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 32;
    let d_esize : integer{} = 32;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### 32-bit to single-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a43f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a43f" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.S, <Pg>/Z, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 32;
    let d_esize : integer{} = 32;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### 32-bit to double-precision, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a5a8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a5a8" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.D, <Pg>/M, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 32;
    let d_esize : integer{} = 64;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### 32-bit to double-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab17?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab17" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.D, <Pg>/Z, <Zn>.S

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
    let s_esize : integer{} = 32;
    let d_esize : integer{} = 64;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### 64-bit to half-precision, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1ce?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1ce" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.H, <Pg>/M, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 64;
    let d_esize : integer{} = 16;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### 64-bit to half-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a754?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a754" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.H, <Pg>/Z, <Zn>.D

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
    let d_esize : integer{} = 16;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### 64-bit to single-precision, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aefa?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aefa" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.S, <Pg>/M, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 64;
    let d_esize : integer{} = 32;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### 64-bit to single-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab64?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab64" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.S, <Pg>/Z, <Zn>.D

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
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### 64-bit to double-precision, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9bd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9bd" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.D, <Pg>/M, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 64;
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let s_esize : integer{} = 64;
    let d_esize : integer{} = 64;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### 64-bit to double-precision, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f2d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f2d" />

</div>

###### Encoding

<div>

    UCVTF  <Zd>.D, <Pg>/Z, <Zn>.D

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
    let d_esize : integer{} = 64;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_ucvtf_z_p_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_ucvtf_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_ucvtf_z_p_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    var result : bits(VL) = if merging then Z{VL}(d) else Zeros{VL};
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element : bits(esize) = GetElem{esize, VL}(operand, e);
            let fpval : bits(d_esize) = FixedToFP{d_esize, s_esize}(element[s_esize-1:0], 0,
                                                                    unsigned, FPCR(), rounding);
            result = SetElem{VL, esize}(result, e, ZeroExtend{esize}(fpval));
        end;
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

For the 16-bit to half-precision, merging, 32-bit to half-precision, merging, 32-bit to single-precision, merging, 32-bit to double-precision, merging, 64-bit to half-precision, merging, 64-bit to single-precision, merging, 64-bit to double-precision, merging variants:

The merging variant of this instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and the merging variant of this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as the merging variant of this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of the merging variant of this instruction.
- The `MOVPRFX` must specify the same destination register as the merging variant of this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of the merging variant of this instruction.
