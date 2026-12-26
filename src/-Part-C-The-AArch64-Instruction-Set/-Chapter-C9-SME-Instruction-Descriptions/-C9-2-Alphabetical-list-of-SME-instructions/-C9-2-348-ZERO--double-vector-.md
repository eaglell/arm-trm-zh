##### ​C9.2.348
ZERO (double-vector)

##### C9.2.348 ZERO (double-vector)

Zero ZA double-vector groups

This instruction zeroes one, two, or four ZA double-vector groups.

The double-vector group within all of, each half of, or each quarter of the ZA array is selected by the sum of the vector select register and offset range, modulo all, half, or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA double-vector groups respectively.

It has encodings from 3 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-348-ZERO--double-vector-?lang=en#isa_zero_za2_ri_iclass_one_za_double_vector" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-348-ZERO--double-vector-?lang=en#isa_zero_za2_ri_iclass_one_za_double_vector">One ZA double-vector</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-348-ZERO--double-vector-?lang=en#isa_zero_za2_ri_iclass_two_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-348-ZERO--double-vector-?lang=en#isa_zero_za2_ri_iclass_two_za_double_vectors">Two ZA double-vectors</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-348-ZERO--double-vector-?lang=en#isa_zero_za2_ri_iclass_four_za_double_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-348-ZERO--double-vector-?lang=en#isa_zero_za2_ri_iclass_four_za_double_vectors">Four ZA double-vectors</a>

###### One ZA double-vector

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b22f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b22f" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs1>:<offs2>]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o3::‘0’);
    let ngrp : integer = 1;
    let nvec : integer = 2;

</div>

###### Two ZA double-vectors

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b144?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b144" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs1>:<offs2>, VGx2]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o2::‘0’);
    let ngrp : integer = 2;
    let nvec : integer = 2;

</div>

###### Four ZA double-vectors

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0fa?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0fa" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs1>:<offs2>, VGx4]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o2::‘0’);
    let ngrp : integer = 4;
    let nvec : integer = 2;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_zero_za2_ri_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs1\>  
<a href="" id="isa_zero_za2_ri_offs1">​</a>

For the “One ZA double-vector” variant: is the first vector select offset, encoded as “o3” times 2.

<a href="" id="isa_zero_za2_ri_offs1__2">​</a>

For the “Four ZA double-vectors” and “Two ZA double-vectors” variants: is the first vector select offset, encoded as “o2” times 2.

<!-- -->

\<offs2\>  
<a href="" id="isa_zero_za2_ri_offs2">​</a>

For the “One ZA double-vector” variant: is the second vector select offset, encoded as “o3” times 2 plus 1.

<a href="" id="isa_zero_za2_ri_offs2__2">​</a>

For the “Four ZA double-vectors” and “Two ZA double-vectors” variants: is the second vector select offset, encoded as “o2” times 2 plus 1.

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
