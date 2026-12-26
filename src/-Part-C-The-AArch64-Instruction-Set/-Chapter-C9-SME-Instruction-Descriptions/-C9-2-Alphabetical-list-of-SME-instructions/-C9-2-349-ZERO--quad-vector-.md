##### ​C9.2.349
ZERO (quad-vector)

##### C9.2.349 ZERO (quad-vector)

Zero ZA quad-vector groups

This instruction zeroes one, two, or four ZA quad-vector groups.

The quad-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA quad-vector groups respectively.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-349-ZERO--quad-vector-?lang=en#isa_zero_za4_ri_iclass_one_za_quad_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-349-ZERO--quad-vector-?lang=en#isa_zero_za4_ri_iclass_one_za_quad_vector">One ZA quad-vector</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-349-ZERO--quad-vector-?lang=en#isa_zero_za4_ri_iclass_two_za_quad_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-349-ZERO--quad-vector-?lang=en#isa_zero_za4_ri_iclass_two_za_quad_vectors">Two ZA quad-vectors</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-349-ZERO--quad-vector-?lang=en#isa_zero_za4_ri_iclass_four_za_quad_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-349-ZERO--quad-vector-?lang=en#isa_zero_za4_ri_iclass_four_za_quad_vectors">Four ZA quad-vectors</a>

###### One ZA quad-vector

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ac4c?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ac4c" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs1>:<offs4>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o2::‘00’);
    let ngrp : integer = 1;
    let nvec : integer = 4;

</div>

###### Two ZA quad-vectors

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a467?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a467" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs1>:<offs4>, VGx2]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o1::‘00’);
    let ngrp : integer = 2;
    let nvec : integer = 4;

</div>

###### Four ZA quad-vectors

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b132?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b132" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs1>:<offs4>, VGx4]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o1::‘00’);
    let ngrp : integer = 4;
    let nvec : integer = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_zero_za4_ri_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs1\>  
<a href="" id="isa_zero_za4_ri_offs1__3">​</a>

For the “One ZA quad-vector” variant: is the first vector select offset, encoded as “o2” times 4.

<a href="" id="isa_zero_za4_ri_offs1__4">​</a>

For the “Four ZA quad-vectors” and “Two ZA quad-vectors” variants: is the first vector select offset, encoded as “o1” times 4.

<!-- -->

\<offs4\>  
<a href="" id="isa_zero_za4_ri_offs4">​</a>

For the “One ZA quad-vector” variant: is the fourth vector select offset, encoded as “o2” times 4 plus 3.

<a href="" id="isa_zero_za4_ri_offs4__2">​</a>

For the “Four ZA quad-vectors” and “Two ZA quad-vectors” variants: is the fourth vector select offset, encoded as “o1” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV ngrp;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    vec = vec - vec MOD nvec;
    for r = 0 to ngrp-1 do
        for i = 0 to nvec-1 do
            ZAvector{VL}(vec + i) = Zeros{VL};
        end;
        vec = vec + vstride;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
