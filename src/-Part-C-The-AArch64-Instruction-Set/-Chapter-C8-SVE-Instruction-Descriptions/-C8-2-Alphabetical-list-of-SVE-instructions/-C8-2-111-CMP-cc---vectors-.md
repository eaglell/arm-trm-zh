##### ​C8.2.111
CMP<cc> (vectors)

##### C8.2.111 CMP\<cc\> (vectors)

Compare vectors

This instruction compares Active integer elements in the first source vector with the corresponding elements in the second source vector, and places the boolean results of the specified comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

| \<cc\> | Comparison                   |
|--------|------------------------------|
| EQ     | equal                        |
| GE     | signed greater than or equal |
| GT     | signed greater than          |
| HI     | unsigned higher than         |
| HS     | unsigned higher than or same |
| NE     | not equal                    |

This instruction is used by the pseudo-instructions <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-112-CMPLE--vectors-?lang=en#isa_cmple_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-112-CMPLE--vectors-?lang=en#isa_cmple_cmpeq_p_p_zz">CMPLE (vectors)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-113-CMPLO--vectors-?lang=en#isa_cmplo_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-113-CMPLO--vectors-?lang=en#isa_cmplo_cmpeq_p_p_zz">CMPLO (vectors)</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-114-CMPLS--vectors-?lang=en#isa_cmpls_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-114-CMPLS--vectors-?lang=en#isa_cmpls_cmpeq_p_p_zz">CMPLS (vectors)</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-115-CMPLT--vectors-?lang=en#isa_cmplt_cmpeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-115-CMPLT--vectors-?lang=en#isa_cmplt_cmpeq_p_p_zz">CMPLT (vectors)</a>.

It has encodings from 6 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_equal">Equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_greater_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_greater_than">Greater than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_greater_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_greater_than_or_equal">Greater than or equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_higher" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_higher">Higher</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_higher_or_same" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_higher_or_same">Higher or same</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_not_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-111-CMP-cc---vectors-?lang=en#isa_cmpeq_p_p_zz_iclass_not_equal">Not equal</a>

###### Equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89925?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89925" />

</div>

###### Encoding

<div>

    CMPEQ  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_EQ;
    let unsigned : boolean = FALSE;

</div>

###### Greater than

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a64e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a64e" />

</div>

###### Encoding

<div>

    CMPGT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GT;
    let unsigned : boolean = FALSE;

</div>

###### Greater than or equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e32?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e32" />

</div>

###### Encoding

<div>

    CMPGE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GE;
    let unsigned : boolean = FALSE;

</div>

###### Higher

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89a48?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89a48" />

</div>

###### Encoding

<div>

    CMPHI  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GT;
    let unsigned : boolean = TRUE;

</div>

###### Higher or same

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4c3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4c3" />

</div>

###### Encoding

<div>

    CMPHS  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GE;
    let unsigned : boolean = TRUE;

</div>

###### Not equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b119?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b119" />

</div>

###### Encoding

<div>

    CMPNE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_NE;
    let unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_cmpeq_p_p_zz_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_cmpeq_p_p_zz_t__25">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_cmpeq_p_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_cmpeq_p_p_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_cmpeq_p_p_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    let operand2 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(m) else Zeros{VL};
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
        if ActivePredicateElement{PL}(mask, e, esize) then
            var cond : boolean;
            let op2elt : bits(esize) = GetElem{esize, VL}(operand2, e);
            let element2 : integer = if unsigned then UInt(op2elt) else SInt(op2elt);
            case cmp_op of
                when Cmp_EQ => cond = element1 == element2;
                when Cmp_NE => cond = element1 != element2;
                when Cmp_GE => cond = element1 >= element2;
                when Cmp_LT => cond = element1 <  element2;
                when Cmp_GT => cond = element1 >  element2;
                when Cmp_LE => cond = element1 <= element2;
            end;
            let pbit : bit = if cond then ‘1’ else ‘0’;
            result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
        else
            result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(‘0’));
        end;
    end;
    PSTATE.[N,Z,C,V] = PredTest{PL}(mask, result, esize);
    P{PL}(d) = result;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the predicate register or NZCV condition flags written by this instruction might be significantly delayed.
