##### ​C9.2.11
BFADD

##### C9.2.11 BFADD

Multi-vector BFloat16 accumulate to ZA array vectors

This instruction destructively adds all elements of the two or four source vectors to the corresponding BFloat16 elements of the ZA single-vector groups.

The single-vector group within each half of or each quarter of the ZA array is selected by the sum of the vector select register and offset, modulo half or quarter the number of ZA array vectors.

The `vector group` symbol, `VGx2` or `VGx4`, indicates that the ZA operand consists of two or four ZA single-vector groups respectively. The vector group symbol is preferred for disassembly, but optional in assembler source code.

This instruction follows SME2 ZA-targeting non-widening BFloat16 numerical behaviors.

This instruction is unpredicated.

ID_AA64SMFR0_EL1.B16B16 indicates whether this instruction is implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-11-BFADD?lang=en#isa_bfadd_za_zw_iclass_two_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-11-BFADD?lang=en#isa_bfadd_za_zw_iclass_two_za_single_vectors">Two ZA single-vectors</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-11-BFADD?lang=en#isa_bfadd_za_zw_iclass_four_za_single_vectors" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-11-BFADD?lang=en#isa_bfadd_za_zw_iclass_four_za_single_vectors">Four ZA single-vectors</a>

###### Two ZA single-vectors

###### (FEAT_SME_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e45?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e45" />

</div>

###### Encoding

<div>

    BFADD  ZA.H[<Wv>, <offs>{, VGx2}], { <Zm1>.H-<Zm2>.H }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let m : integer{} = UInt(Zm::‘0’);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 2;

</div>

###### Four ZA single-vectors

###### (FEAT_SME_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a712?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a712" />

</div>

###### Encoding

<div>

    BFADD  ZA.H[<Wv>, <offs>{, VGx4}], { <Zm1>.H-<Zm4>.H }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_B16B16) then EndOfDecode(Decode_UNDEF); end;
    let v : integer = UInt(‘010’::Rv);
    let m : integer{} = UInt(Zm::‘00’);
    let offset : integer = UInt(o3);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Wv\>  
<a href="" id="isa_bfadd_za_zw_wv">​</a>

Is the 32-bit name of the vector select register W8-W11, encoded as “Rv” plus 8.

<!-- -->

\<offs\>  
<a href="" id="isa_bfadd_za_zw_offs">​</a>

Is the vector select offset, in the range 0 to 7, encoded in the “o3” field.

<!-- -->

\<Zm1\>  
<a href="" id="isa_bfadd_za_zw_zm1">​</a>

For the “Two ZA single-vectors” variant: is the name of the first scalable vector register of the source multi-vector group, encoded as “Zm” times 2.

<a href="" id="isa_bfadd_za_zw_zm1__2">​</a>

For the “Four ZA single-vectors” variant: is the name of the first scalable vector register of the source multi-vector group, encoded as “Zm” times 4.

<!-- -->

\<Zm2\>  
<a href="" id="isa_bfadd_za_zw_zm2">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zm” times 2 plus 1.

<!-- -->

\<Zm4\>  
<a href="" id="isa_bfadd_za_zw_zm4">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zm” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 16;
    let vectors : integer = VL DIV 8;
    let vstride : integer = vectors DIV nreg;
    let vbase : bits(32) = X{32}(v);
    var vec : integer = (UInt(vbase) + offset) MOD vstride;
    var result : bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = ZAvector{VL}(vec);
        let operand2 : bits(VL) = Z{VL}(m+r);
        for e = 0 to elements-1 do
            let element1 : bits(16) = GetElem{16, VL}(operand1, e);
            let element2 : bits(16) = GetElem{16, VL}(operand2, e);
            let sum : bits(16) = BFAdd_ZA(element1, element2, FPCR());
            result = SetElem{VL, 16}(result, e, sum);
        end;
        ZAvector{VL}(vec) = result;
        vec = vec + vstride;
    end;

</div>
