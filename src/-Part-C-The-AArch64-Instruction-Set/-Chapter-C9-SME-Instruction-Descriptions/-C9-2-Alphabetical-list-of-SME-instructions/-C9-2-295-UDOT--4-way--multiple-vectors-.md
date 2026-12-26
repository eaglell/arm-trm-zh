##### ​C9.2.295
UDOT (4-way, multiple vectors)

##### C9.2.295 UDOT (4-way, multiple vectors)

Multi-vector unsigned integer dot product

This instruction calculates the dot product of four unsigned 8-bit or 16-bit integer values held in each 32-bit or 64-bit element of the two or four first source vectors and four unsigned 8-bit or 16-bit integer values in the corresponding 32-bit or 64-bit element of the two or four second source vectors. The widened dot product result is destructively added to the corresponding 32-bit or 64-bit element of the ZA single-vector groups.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction is unpredicated.

ID_AA64SMFR0_EL1.I16I64 indicates whether the 16-bit integer variant is implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-295-UDOT--4-way--multiple-vectors-?lang=en#isa_udot_za_zzw_iclass_two_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-295-UDOT--4-way--multiple-vectors-?lang=en#isa_udot_za_zzw_iclass_two_za_single_vectors">Two ZA single-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-295-UDOT--4-way--multiple-vectors-?lang=en#isa_udot_za_zzw_iclass_four_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-295-UDOT--4-way--multiple-vectors-?lang=en#isa_udot_za_zzw_iclass_four_za_single_vectors">Four ZA single-vectors</a>

###### Two ZA single-vectors

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a125?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a125" />

</div>

###### Encoding for the 32-bit variant

(FEAT_SME2) Applies when `(sz == '0')`

<div>

    UDOT  ZA.S[<Wv>, <offs>{, VGx2}], { <Zn1>.B-<Zn2>.B }, { <Zm1>.B-<Zm2>.B }

</div>

###### Encoding for the 64-bit variant

(FEAT_SME2 && FEAT_SME_I16I64) Applies when `(sz == '1')`

<div>

    UDOT  ZA.D[<Wv>, <offs>{, VGx2}], { <Zn1>.H-<Zn2>.H }, { <Zm1>.H-<Zm2>.H }

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_SME_I16I64) then
        EndOfDecode(Decode_UNDEF);
    end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 32 << UInt(sz);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(Zm::‘0’);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 2;

</div>

###### Four ZA single-vectors

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aadb?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aadb" />

</div>

###### Encoding for the 32-bit variant

(FEAT_SME2) Applies when `(sz == '0')`

<div>

    UDOT  ZA.S[<Wv>, <offs>{, VGx4}], { <Zn1>.B-<Zn4>.B }, { <Zm1>.B-<Zm4>.B }

</div>

###### Encoding for the 64-bit variant

(FEAT_SME2 && FEAT_SME_I16I64) Applies when `(sz == '1')`

<div>

    UDOT  ZA.D[<Wv>, <offs>{, VGx4}], { <Zn1>.H-<Zn4>.H }, { <Zm1>.H-<Zm4>.H }

</div>

###### Decode for all variants of this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    if sz == ‘1’ && !IsFeatureImplemented(FEAT_SME_I16I64) then
        EndOfDecode(Decode_UNDEF);
    end;
    let v : integer = UInt(‘010’::Rv);
    let esize : integer{} = 32 << UInt(sz);
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(Zm::‘00’);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_udot_za_zzw_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_udot_za_zzw_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zn1\>  
<a href="" id="isa_udot_za_zzw_zn1__2">​</a>

For the “Two ZA single-vectors” variants: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_udot_za_zzw_zn1__3">​</a>

For the “Four ZA single-vectors” variants: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_udot_za_zzw_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm1\>  
<a href="" id="isa_udot_za_zzw_zm1__3">​</a>

For the “Two ZA single-vectors” variants: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 2.

<a href="" id="isa_udot_za_zzw_zm1__4">​</a>

For the “Four ZA single-vectors” variants: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 4.

<!-- -->

\<Zm2\>  
<a href="" id="isa_udot_za_zzw_zm2__2">​</a>

Is the name of the second scalable vector register of the second source multi-vector group, encoded as “Zm” times 2 plus 1.

<!-- -->

\<Zn4\>  
<a href="" id="isa_udot_za_zzw_zn4__2">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” times 4 plus 3.

<!-- -->

\<Zm4\>  
<a href="" id="isa_udot_za_zzw_zm4__2">​</a>

Is the name of the fourth scalable vector register of the second source multi-vector group, encoded as “Zm” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV nreg;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}(n+r);
        let operand2 : bits(VL) = Z{VL}(m+r);
        let operand3 : bits(VL) = ZAvector{VL}(vec);
        for e = 0 to elements-1 do
            var sum : bits(esize) = GetElem{esize, VL}(operand3, e);
            for i = 0 to 3 do
                let element1 : integer = UInt(GetElem{esize DIV 4, VL}(operand1, 4 * e + i));
                let element2 : integer = UInt(GetElem{esize DIV 4, VL}(operand2, 4 * e + i));
                sum = sum + element1 * element2;
            end;
            result = SetElem{VL, esize}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
