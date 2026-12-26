##### ​C8.2.270
FRINT<r>

##### C8.2.270 FRINT\<r\>

Floating-point round to integral value (predicated)

This instruction rounds to an integral floating-point value with the specified rounding option from each Active floating-point element of the source vector, and places the results in the corresponding elements of the destination vector. Inactive elements in the destination vector register remain unmodified or are set to zero, depending on whether merging or zeroing predication is selected.

| \<r\> | Rounding Option                               |
|-------|-----------------------------------------------|
| N     | to nearest, with ties to even                 |
| A     | to nearest, with ties away from zero          |
| M     | toward minus Infinity                         |
| P     | toward plus Infinity                          |
| Z     | toward zero                                   |
| I     | current FPCR rounding mode                    |
| X     | current FPCR rounding mode, signaling inexact |

It has encodings from 14 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_signaling_inexact_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_signaling_inexact_merging">Current mode signaling inexact, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_signaling_inexact_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_signaling_inexact_zeroing">Current mode signaling inexact, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_merging">Current mode, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_current_mode_zeroing">Current mode, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_away_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_away_merging">Nearest with ties to away, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_away_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_away_zeroing">Nearest with ties to away, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_even_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_even_merging">Nearest with ties to even, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_even_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_nearest_with_ties_to_even_zeroing">Nearest with ties to even, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_zero_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_zero_merging">Toward zero, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_zero_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_zero_zeroing">Toward zero, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_minus_infinity_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_minus_infinity_merging">Toward minus infinity, merging</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_minus_infinity_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_minus_infinity_zeroing">Toward minus infinity, zeroing</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_plus_infinity_merging" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_plus_infinity_merging">Toward plus infinity, merging</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_plus_infinity_zeroing" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-270-FRINT-r-?lang=en#isa_frinta_z_p_z_iclass_toward_plus_infinity_zeroing">Toward plus infinity, zeroing</a>

###### Current mode signaling inexact, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89d1f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89d1f" />

</div>

###### Encoding

<div>

    FRINTX  <Zd>.<T>, <Pg>/M, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### Current mode signaling inexact, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abdd?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abdd" />

</div>

###### Encoding

<div>

    FRINTX  <Zd>.<T>, <Pg>/Z, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### Current mode, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f1f?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f1f" />

</div>

###### Encoding

<div>

    FRINTI  <Zd>.<T>, <Pg>/M, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = TRUE;

</div>

###### Current mode, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adad?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adad" />

</div>

###### Encoding

<div>

    FRINTI  <Zd>.<T>, <Pg>/Z, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRoundingMode(FPCR());
    let merging : boolean = FALSE;

</div>

###### Nearest with ties to away, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ccf?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ccf" />

</div>

###### Encoding

<div>

    FRINTA  <Zd>.<T>, <Pg>/M, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_TIEAWAY;
    let merging : boolean = TRUE;

</div>

###### Nearest with ties to away, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a067?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a067" />

</div>

###### Encoding

<div>

    FRINTA  <Zd>.<T>, <Pg>/Z, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_TIEAWAY;
    let merging : boolean = FALSE;

</div>

###### Nearest with ties to even, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b34?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b34" />

</div>

###### Encoding

<div>

    FRINTN  <Zd>.<T>, <Pg>/M, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_TIEEVEN;
    let merging : boolean = TRUE;

</div>

###### Nearest with ties to even, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7bb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7bb" />

</div>

###### Encoding

<div>

    FRINTN  <Zd>.<T>, <Pg>/Z, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_TIEEVEN;
    let merging : boolean = FALSE;

</div>

###### Toward zero, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a28c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a28c" />

</div>

###### Encoding

<div>

    FRINTZ  <Zd>.<T>, <Pg>/M, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = TRUE;

</div>

###### Toward zero, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa3a?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa3a" />

</div>

###### Encoding

<div>

    FRINTZ  <Zd>.<T>, <Pg>/Z, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_ZERO;
    let merging : boolean = FALSE;

</div>

###### Toward minus infinity, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a910?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a910" />

</div>

###### Encoding

<div>

    FRINTM  <Zd>.<T>, <Pg>/M, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_NEGINF;
    let merging : boolean = TRUE;

</div>

###### Toward minus infinity, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f74?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f74" />

</div>

###### Encoding

<div>

    FRINTM  <Zd>.<T>, <Pg>/Z, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_NEGINF;
    let merging : boolean = FALSE;

</div>

###### Toward plus infinity, merging

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a204?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a204" />

</div>

###### Encoding

<div>

    FRINTP  <Zd>.<T>, <Pg>/M, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_POSINF;
    let merging : boolean = TRUE;

</div>

###### Toward plus infinity, zeroing

###### (FEAT_SVE2p2 \|\| FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e30a104f53664ed8b29b?token=" class="document-resource" data-document-resource-id="6b23e30a104f53664ed8b29b" />

</div>

###### Encoding

<div>

    FRINTP  <Zd>.<T>, <Pg>/Z, <Zn>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE2p2) && !IsFeatureImplemented(FEAT_SME2p2) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd);
    let exact : boolean = FALSE;
    let rounding : FPRounding = FPRounding_POSINF;
    let merging : boolean = FALSE;

</div>

###### Assembler Symbols

\<Zd\>  
<a href="" id="isa_frinta_z_p_z_zd">​</a>

Is the name of the destination scalable vector register, encoded in the “Zd” field.

<!-- -->

\<T\>  
<a href="" id="isa_frinta_z_p_z_t__38">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_frinta_z_p_z_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_frinta_z_p_z_zn">​</a>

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
            let res : bits(esize) = FPRoundInt{esize}(element, FPCR(), rounding, exact);
            result = SetElem{VL, esize}(result, e, res);
        end;
    end;
    Z{VL}(d) = result;

</div>

###### Operational Information

For the Current mode signaling inexact, merging, Current mode, merging, Nearest with ties to away, merging, Nearest with ties to even, merging, Toward zero, merging, Toward minus infinity, merging, Toward plus infinity, merging variants:

The merging variant of this instruction might be immediately preceded in program order by a `MOVPRFX` instruction. The `MOVPRFX` must conform to all of the following requirements, otherwise the behavior of the `MOVPRFX` and the merging variant of this instruction is <span class="small">CONSTRAINED UNPREDICTABLE</span>:

- The `MOVPRFX` can be predicated or unpredicated.
- A predicated `MOVPRFX` must use the same governing predicate register as the merging variant of this instruction.
- A predicated `MOVPRFX` must use the larger of the destination element size and first source element size in the preferred disassembly of the merging variant of this instruction.
- The `MOVPRFX` must specify the same destination register as the merging variant of this instruction.
- The destination register must not refer to architectural register state referenced by any other source operand register of the merging variant of this instruction.
