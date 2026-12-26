##### ​C9.2.5
ADDHA

##### C9.2.5 ADDHA

Add horizontally vector elements to ZA tile

This instruction adds each element of the source vector to the corresponding Active element of each horizontal slice of a ZA tile. The tile elements are predicated by a pair of governing predicates. An element of a horizontal slice is considered Active if its corresponding element in the second governing predicate is TRUE and the element corresponding to its horizontal slice number in the first governing predicate is TRUE. Inactive elements in the destination tile remain unmodified.

ID_AA64SMFR0_EL1.I16I64 indicates whether the 64-bit integer variant is implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-5-ADDHA?lang=en#isa_addha_za_pp_z_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-5-ADDHA?lang=en#isa_addha_za_pp_z_iclass_32_bit">32-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-5-ADDHA?lang=en#isa_addha_za_pp_z_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-5-ADDHA?lang=en#isa_addha_za_pp_z_iclass_64_bit">64-bit</a>

###### 32-bit

###### (FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a807?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a807" />

</div>

###### Encoding

<div>

    ADDHA  <ZAda>.S, <Pn>/M, <Pm>/M, <Zn>.S

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 32;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let da : integer = UInt(ZAda);

</div>

###### 64-bit

###### (FEAT_SME_I16I64)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b88?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b88" />

</div>

###### Encoding

<div>

    ADDHA  <ZAda>.D, <Pn>/M, <Pm>/M, <Zn>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_I16I64) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 64;
    let a : integer = UInt(Pn);
    let b : integer = UInt(Pm);
    let n : integer = UInt(Zn);
    let da : integer = UInt(ZAda);

</div>

###### Assembler Symbols

\<ZAda\>  
<a href="" id="isa_addha_za_pp_z_zada__0to3">​</a>

For the “32-bit” variant: is the name of the ZA tile ZA0-ZA3, encoded in the “ZAda” field.

<a href="" id="isa_addha_za_pp_z_zada__0to7">​</a>

For the “64-bit” variant: is the name of the ZA tile ZA0-ZA7, encoded in the “ZAda” field.

<!-- -->

\<Pn\>  
<a href="" id="isa_addha_za_pp_z_pn">​</a>

Is the name of the first governing scalable predicate register P0-P7, encoded in the “Pn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_addha_za_pp_z_pm">​</a>

Is the name of the second governing scalable predicate register P0-P7, encoded in the “Pm” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_addha_za_pp_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckStreamingSVEAndZAEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let dim : integer{} = VL DIV esize;
    let mask1 : bits(PL) = P{PL}(a);
    let mask2 : bits(PL) = P{PL}(b);
    let operand_src : bits(VL) = Z{VL}(n);
    let operand_acc : bits(dim*dim*esize) = ZAtile{dim*dim*esize}(da, esize);
    var result : bits(dim*dim*esize);
    for col = 0 to dim-1 do
        let element : bits(esize) = GetElem{esize, VL}(operand_src, col);
        for row = 0 to dim-1 do
            var res : bits(esize) = GetElem{esize, dim*dim*esize}(operand_acc, row*dim+col);
            if (ActivePredicateElement{PL}(mask1, row, esize) &&
                  ActivePredicateElement{PL}(mask2, col, esize)) then
                res = res + element;
            end;
            result = SetElem{dim*dim*esize, esize}(result, row*dim+col, res);
        end;
    end;
    ZAtile{dim*dim*esize}(da, esize) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
