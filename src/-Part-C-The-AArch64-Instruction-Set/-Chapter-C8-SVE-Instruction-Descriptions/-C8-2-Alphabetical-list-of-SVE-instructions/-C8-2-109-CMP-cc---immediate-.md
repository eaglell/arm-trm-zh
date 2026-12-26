##### ​C8.2.109
CMP<cc> (immediate)

##### C8.2.109 CMP\<cc\> (immediate)

Compare vector to immediate

This instruction compares Active integer elements in the source vector with an immediate, and places the boolean results of the specified comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction sets the First (N), None (Z), and !Last (C) condition flags based on the predicate result, and sets the V flag to zero.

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

It has encodings from 10 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_equal">Equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_greater_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_greater_than">Greater than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_greater_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_greater_than_or_equal">Greater than or equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_higher" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_higher">Higher</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_higher_or_same" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_higher_or_same">Higher or same</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_less_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_less_than">Less than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_less_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_less_than_or_equal">Less than or equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_lower" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_lower">Lower</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_lower_or_same" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_lower_or_same">Lower or same</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_not_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-109-CMP-cc---immediate-?lang=en#isa_cmpeq_p_p_zi_iclass_not_equal">Not equal</a>

###### Equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adc9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adc9" />

</div>

###### Encoding

<div>

    CMPEQ  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_EQ;
    let imm : integer = SInt(imm5);
    let unsigned : boolean = FALSE;

</div>

###### Greater than

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b0ef?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b0ef" />

</div>

###### Encoding

<div>

    CMPGT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GT;
    let imm : integer = SInt(imm5);
    let unsigned : boolean = FALSE;

</div>

###### Greater than or equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a743?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a743" />

</div>

###### Encoding

<div>

    CMPGE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GE;
    let imm : integer = SInt(imm5);
    let unsigned : boolean = FALSE;

</div>

###### Higher

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abad?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abad" />

</div>

###### Encoding

<div>

    CMPHI  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GT;
    let imm : integer = UInt(imm7);
    let unsigned : boolean = TRUE;

</div>

###### Higher or same

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7b1?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7b1" />

</div>

###### Encoding

<div>

    CMPHS  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GE;
    let imm : integer = UInt(imm7);
    let unsigned : boolean = TRUE;

</div>

###### Less than

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89b7d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89b7d" />

</div>

###### Encoding

<div>

    CMPLT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LT;
    let imm : integer = SInt(imm5);
    let unsigned : boolean = FALSE;

</div>

###### Less than or equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adf9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adf9" />

</div>

###### Encoding

<div>

    CMPLE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LE;
    let imm : integer = SInt(imm5);
    let unsigned : boolean = FALSE;

</div>

###### Lower

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a35d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a35d" />

</div>

###### Encoding

<div>

    CMPLO  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LT;
    let imm : integer = UInt(imm7);
    let unsigned : boolean = TRUE;

</div>

###### Lower or same

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a4e6?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a4e6" />

</div>

###### Encoding

<div>

    CMPLS  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_LE;
    let imm : integer = UInt(imm7);
    let unsigned : boolean = TRUE;

</div>

###### Not equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b117?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b117" />

</div>

###### Encoding

<div>

    CMPNE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #<imm>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_NE;
    let imm : integer = SInt(imm5);
    let unsigned : boolean = FALSE;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_cmpeq_p_p_zi_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_cmpeq_p_p_zi_t__23">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Pg\>  
<a href="" id="isa_cmpeq_p_p_zi_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_cmpeq_p_p_zi_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<imm\>  
<a href="" id="isa_cmpeq_p_p_zi_imm__43">​</a>

For the “Equal”, “Greater than”, “Greater than or equal”, “Less than”, “Less than or equal”, and “Not equal” variants: is the signed immediate operand, in the range -16 to 15, encoded in the “imm5” field.

<a href="" id="isa_cmpeq_p_p_zi_imm__44">​</a>

For the “Higher”, “Higher or same”, “Lower”, and “Lower or same” variants: is the unsigned immediate operand, in the range 0 to 127, encoded in the “imm7” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand1 : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        let op1elt : bits(esize) = GetElem{esize, VL}(operand1, e);
        let element1 : integer = if unsigned then UInt(op1elt) else SInt(op1elt);
        if ActivePredicateElement{PL}(mask, e, esize) then
            var cond : boolean;
            case cmp_op of
                when Cmp_EQ => cond = element1 == imm;
                when Cmp_NE => cond = element1 != imm;
                when Cmp_GE => cond = element1 >= imm;
                when Cmp_LT => cond = element1 <  imm;
                when Cmp_GT => cond = element1 >  imm;
                when Cmp_LE => cond = element1 <= imm;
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
