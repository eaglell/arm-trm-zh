##### ​C9.2.347
ZERO (single-vector)

##### C9.2.347 ZERO (single-vector)

Zero ZA single-vector groups

This instruction zeroes two or four ZA single-vector groups.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-347-ZERO--single-vector-?lang=en#isa_zero_za1_ri_iclass_two_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-347-ZERO--single-vector-?lang=en#isa_zero_za1_ri_iclass_two_za_single_vectors">Two ZA single-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-347-ZERO--single-vector-?lang=en#isa_zero_za1_ri_iclass_four_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-347-ZERO--single-vector-?lang=en#isa_zero_za1_ri_iclass_four_za_single_vectors">Four ZA single-vectors</a>

###### Two ZA single-vectors

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f97?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f97" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs>, VGx2]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o3);
    let ngrp : integer = 2;

</div>

###### Four ZA single-vectors

###### (FEAT_SME2p1)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89fda?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89fda" />

</div>

###### Encoding

<div>

    ZERO  ZA.D[<Wv>, <offs>, VGx4]

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p1) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let offset : integer = UInt(o3);
    let ngrp : integer = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_zero_za1_ri_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_zero_za1_ri_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV ngrp;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    for r = 0 to ngrp-1 do
        ZAvector{VL}(vec) = Zeros{VL};
        vec = vec + vstride;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
