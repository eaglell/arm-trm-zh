##### ​C8.2.183
FCVTZS

##### C8.2.183 FCVTZS

Floating-point convert to signed integer, rounding toward zero (predicated)

This instruction converts to the signed integer nearer to zero from each Active floating-point element of the source vector, and places the results in the corresponding elements of the destination vector. Inactive elements in the destination vector register remain unmodified or are set to zero, depending on whether merging or zeroing predication is selected.

If the input elements are smaller than the output elements, only input elements aligned with the output size are considered. All other input elements are ignored. For the Double-precision to 32-bit, merging and Double-precision to 32-bit, zeroing variants where input elements are larger than the output elements, the results are placed in the even-numbered 32-bit elements of the destination vector, and the corresponding odd-numbered elements are set to the sign bit of each result.

It has encodings from 14 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_16_bit_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_16_bit_merging">Half-precision to 16-bit, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_16_bit_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_16_bit_zeroing">Half-precision to 16-bit, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_32_bit_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_32_bit_merging">Half-precision to 32-bit, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_32_bit_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_32_bit_zeroing">Half-precision to 32-bit, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_64_bit_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_64_bit_merging">Half-precision to 64-bit, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_64_bit_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_half_precision_to_64_bit_zeroing">Half-precision to 64-bit, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_32_bit_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_32_bit_merging">Single-precision to 32-bit, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_32_bit_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_32_bit_zeroing">Single-precision to 32-bit, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_64_bit_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_64_bit_merging">Single-precision to 64-bit, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_64_bit_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_single_precision_to_64_bit_zeroing">Single-precision to 64-bit, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_32_bit_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_32_bit_merging">Double-precision to 32-bit, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_32_bit_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_32_bit_zeroing">Double-precision to 32-bit, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_64_bit_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_64_bit_merging">Double-precision to 64-bit, merging</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_64_bit_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-183-FCVTZS?lang=en#isa_fcvtzs_z_p_z_iclass_double_precision_to_64_bit_zeroing">Double-precision to 64-bit, zeroing</a>

###### Half-precision to 16-bit, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae89?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae89" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.H, <Pg>/M, <Zn>.H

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Half-precision to 16-bit, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a8f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a8f" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.H, <Pg>/Z, <Zn>.H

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Half-precision to 32-bit, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab02?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab02" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.S, <Pg>/M, <Zn>.H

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
    let s_esize : integer{} = 16;
    let d_esize : integer{} = 32;
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Half-precision to 32-bit, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a316?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a316" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.S, <Pg>/Z, <Zn>.H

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
    let s_esize : integer{} = 16;
    let d_esize : integer{} = 32;
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Half-precision to 64-bit, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1d6?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1d6" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.D, <Pg>/M, <Zn>.H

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
    let s_esize : integer{} = 16;
    let d_esize : integer{} = 64;
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Half-precision to 64-bit, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b23d?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b23d" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.D, <Pg>/Z, <Zn>.H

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
    let s_esize : integer{} = 16;
    let d_esize : integer{} = 64;
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Single-precision to 32-bit, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab6b?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab6b" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.S, <Pg>/M, <Zn>.S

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Single-precision to 32-bit, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a59e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a59e" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.S, <Pg>/Z, <Zn>.S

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Single-precision to 64-bit, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ce9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ce9" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.D, <Pg>/M, <Zn>.S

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Single-precision to 64-bit, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b87?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b87" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.D, <Pg>/Z, <Zn>.S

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Double-precision to 32-bit, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b040?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b040" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.S, <Pg>/M, <Zn>.D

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Double-precision to 32-bit, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4aa?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4aa" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.S, <Pg>/Z, <Zn>.D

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Double-precision to 64-bit, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a429?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a429" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.D, <Pg>/M, <Zn>.D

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Double-precision to 64-bit, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ab52?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ab52" />

</div>

###### Encoding

<div>

    FCVTZS  <Zd>.D, <Pg>/Z, <Zn>.D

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
    let unsigned : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_fcvtzs_z_p_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<Pg\>  
<a href="" id="isa_fcvtzs_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcvtzs_z_p_z_zn">​</a>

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
            let res : bits(d_esize) = FPToFixed{d_esize, s_esize}(element[s_esize-1:0], 0,
                                                                  unsigned, FPCR(), rounding);
            let extended : bits(esize) = Extend{esize}(res, unsigned);
            result = SetElem{VL, esize}(result, e, extended);
        end;
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

For the Half-precision to 16-bit, merging, Half-precision to 32-bit, merging, Half-precision to 64-bit, merging, Single-precision to 32-bit, merging, Single-precision to 64-bit, merging, Double-precision to 32-bit, merging, Double-precision to 64-bit, merging variants:

The merging variant of this instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and the merging variant of this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as the merging variant of this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of the merging variant of this instruction.
- The `MOVPRFX` must specify the same destination register as the merging variant of this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of the merging variant of this instruction.
