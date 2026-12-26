##### ​C8.2.110
CMP<cc> (wide elements)

##### C8.2.110 CMP\<cc\> (wide elements)

Compare vector to 64-bit wide elements

This instruction compares Active integer elements in the first source vector with overlapping 64-bit doubleword elements in the second source vector, and places the boolean results of the specified comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

| \<cc\> | Comparison                   |
|--------|------------------------------|
| EQ     | equal                        |
| GE     | signed greater than or equal |
| GT     | signed greater than          |
| HI     | unsigned higher than         |
| HS     | unsigned higher than or same |
| LE     | signed less than or equal    |
| LO     | unsigned lower than          |
| LS     | unsigned lower than or same  |
| LT     | signed less than             |
| NE     | not equal                    |

It has encodings from 10 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_equal">Equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_greater_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_greater_than">Greater than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_greater_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_greater_than_or_equal">Greater than or equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_higher" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_higher">Higher</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_higher_or_same" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_higher_or_same">Higher or same</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_less_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_less_than">Less than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_less_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_less_than_or_equal">Less than or equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_lower" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_lower">Lower</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_lower_or_same" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_lower_or_same">Lower or same</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_not_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-110-CMP-cc---wide-elements-?lang=en#isa_cmpeq_p_p_zw_iclass_not_equal">Not equal</a>

###### Equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9f9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9f9" />

</div>

###### Encoding

<div>

    CMPEQ  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a947?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a947" />

</div>

###### Encoding

<div>

    CMPGT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a879?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a879" />

</div>

###### Encoding

<div>

    CMPGE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af95?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af95" />

</div>

###### Encoding

<div>

    CMPHI  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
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

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a9e9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a9e9" />

</div>

###### Encoding

<div>

    CMPHS  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GE;
    let unsigned : boolean = TRUE;

</div>

###### Less than

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a0e4?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a0e4" />

</div>

###### Encoding

<div>

    CMPLT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LT;
    let unsigned : boolean = FALSE;

</div>

###### Less than or equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89ab3?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89ab3" />

</div>

###### Encoding

<div>

    CMPLE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LE;
    let unsigned : boolean = FALSE;

</div>

###### Lower

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8af06?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8af06" />

</div>

###### Encoding

<div>

    CMPLO  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LT;
    let unsigned : boolean = TRUE;

</div>

###### Lower or same

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7e9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7e9" />

</div>

###### Encoding

<div>

    CMPLS  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LE;
    let unsigned : boolean = TRUE;

</div>

###### Not equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8add1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8add1" />

</div>

###### Encoding

<div>

    CMPNE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘11’ then EndOfDecode(Decode_UNDEF); end;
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
<a href="" id="isa_cmpeq_p_p_zw_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_cmpeq_p_p_zw_t__24">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `B`        |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `RESERVED` |

<!-- -->

\<Pg\>  
<a href="" id="isa_cmpeq_p_p_zw_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_cmpeq_p_p_zw_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_cmpeq_p_p_zw_zm">​</a>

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
            let op2elt : bits(64) = GetElem{64, VL}(operand2, (e * esize) DIVRM 64);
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
