##### ​C8.2.542
PUNPKHI, PUNPKLO

##### C8.2.542 PUNPKHI, PUNPKLO

Unpack and widen half of predicate

This instruction unpacks elements from the lowest or highest half of the source predicate and places them in elements of twice their size within the destination predicate. This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-542-PUNPKHI--PUNPKLO?lang=en#isa_punpkhi_p_p_iclass_high_half" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-542-PUNPKHI--PUNPKLO?lang=en#isa_punpkhi_p_p_iclass_high_half">High half</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-542-PUNPKHI--PUNPKLO?lang=en#isa_punpkhi_p_p_iclass_low_half" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-542-PUNPKHI--PUNPKLO?lang=en#isa_punpkhi_p_p_iclass_low_half">Low half</a>

###### High half

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed89801?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed89801" />

</div>

###### Encoding

<div>

    PUNPKHI  <Pd>.H, <Pn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Pn);
    let d : integer = UInt(Pd);
    let hi : boolean = TRUE;

</div>

###### Low half

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7c3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7c3" />

</div>

###### Encoding

<div>

    PUNPKLO  <Pd>.H, <Pn>.B

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 16;
    let n : integer = UInt(Pn);
    let d : integer = UInt(Pd);
    let hi : boolean = FALSE;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_punpkhi_p_p_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_punpkhi_p_p_pn__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let operand : bits(PL) = P{PL}(n);
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let pbit : bit = PredicateElement{PL}(operand, if hi then e + elements else e, esize DIV 2);
        result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
    end;
    P{PL}(d) = result;

</div>
