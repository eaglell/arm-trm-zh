##### ​C8.2.169
FCM<cc> (vectors)

##### C8.2.169 FCM\<cc\> (vectors)

Floating-point compare

This instruction compares Active floating-point elements in the first source vector with the corresponding elements in the second source vector, and places the boolean results of the specified comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

| \<cc\> | Comparison            |
|--------|-----------------------|
| EQ     | equal                 |
| GE     | greater than or equal |
| GT     | greater than          |
| NE     | not equal             |
| UO     | unordered             |

This instruction is used by the pseudo-instructions <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-172-FCMLE--vectors-?lang=en#isa_fcmle_fcmeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-172-FCMLE--vectors-?lang=en#isa_fcmle_fcmeq_p_p_zz">FCMLE (vectors)</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-173-FCMLT--vectors-?lang=en#isa_fcmlt_fcmeq_p_p_zz" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-173-FCMLT--vectors-?lang=en#isa_fcmlt_fcmeq_p_p_zz">FCMLT (vectors)</a>.

It has encodings from 5 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_equal">Equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_greater_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_greater_than">Greater than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_greater_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_greater_than_or_equal">Greater than or equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_not_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_not_equal">Not equal</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_unordered" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-169-FCM-cc---vectors-?lang=en#isa_fcmeq_p_p_zz_iclass_unordered">Unordered</a>

###### Equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a7e4?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a7e4" />

</div>

###### Encoding

<div>

    FCMEQ  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_EQ;

</div>

###### Greater than

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a443?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a443" />

</div>

###### Encoding

<div>

    FCMGT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GT;

</div>

###### Greater than or equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abbf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abbf" />

</div>

###### Encoding

<div>

    FCMGE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_GE;

</div>

###### Not equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c8d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c8d" />

</div>

###### Encoding

<div>

    FCMNE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_NE;

</div>

###### Unordered

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a020?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a020" />

</div>

###### Encoding

<div>

    FCMUO  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    if size == ‘00’ then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let g : integer = UInt(Pg);
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Pd);
    let cmp_op : CmpOp = Cmp_UN;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_fcmeq_p_p_zz_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fcmeq_p_p_zz_t__39">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_fcmeq_p_p_zz_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcmeq_p_p_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_fcmeq_p_p_zz_zm">​</a>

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
        var res : boolean;
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
            let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
            case cmp_op of
                when Cmp_EQ => res = FPCompareEQ{esize}(element1, element2, FPCR());
                when Cmp_GE => res = FPCompareGE{esize}(element1, element2, FPCR());
                when Cmp_GT => res = FPCompareGT{esize}(element1, element2, FPCR());
                when Cmp_UN => res = FPCompareUN{esize}(element1, element2, FPCR());
                when Cmp_NE => res = FPCompareNE{esize}(element1, element2, FPCR());
                when Cmp_LT => res = FPCompareGT{esize}(element2, element1, FPCR());
                when Cmp_LE => res = FPCompareGE{esize}(element2, element1, FPCR());
            end;
        else
            res = FALSE;
        end;
        let pbit : bit = if res then ‘1’ else ‘0’;
        result = SetElem{PL, psize}(result, e, ZeroExtend{psize}(pbit));
    end;
    P{PL}(d) = result;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the predicate register written by this instruction might be significantly delayed.
