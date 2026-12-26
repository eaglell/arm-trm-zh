##### ​C8.2.168
FCM<cc> (zero)

##### C8.2.168 FCM\<cc\> (zero)

Floating-point compare with zero

This instruction compares Active floating-point elements in the source vector with zero, and places the boolean results of the specified comparison in the corresponding elements of the destination predicate. Inactive elements in the destination predicate register are set to zero. This instruction does not set the condition flags.

| \<cc\> | Comparison            |
|--------|-----------------------|
| EQ     | equal                 |
| GE     | greater than or equal |
| GT     | greater than          |
| LE     | less than or equal    |
| LT     | less than             |
| NE     | not equal             |
| UO     | unordered             |

It has encodings from 6 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_equal">Equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_greater_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_greater_than">Greater than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_greater_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_greater_than_or_equal">Greater than or equal</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_less_than" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_less_than">Less than</a>, <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_less_than_or_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_less_than_or_equal">Less than or equal</a>, and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_not_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-168-FCM-cc---zero-?lang=en#isa_fcmeq_p_p_z0_iclass_not_equal">Not equal</a>

###### Equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89bd0?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89bd0" />

</div>

###### Encoding

<div>

    FCMEQ  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0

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
    let d : integer = UInt(Pd);
    let op : CmpOp = Cmp_EQ;

</div>

###### Greater than

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adf3?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adf3" />

</div>

###### Encoding

<div>

    FCMGT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0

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
    let d : integer = UInt(Pd);
    let op : CmpOp = Cmp_GT;

</div>

###### Greater than or equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a80f?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a80f" />

</div>

###### Encoding

<div>

    FCMGE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0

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
    let d : integer = UInt(Pd);
    let op : CmpOp = Cmp_GE;

</div>

###### Less than

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c6b?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c6b" />

</div>

###### Encoding

<div>

    FCMLT  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0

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
    let d : integer = UInt(Pd);
    let op : CmpOp = Cmp_LT;

</div>

###### Less than or equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89c84?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89c84" />

</div>

###### Encoding

<div>

    FCMLE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0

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
    let d : integer = UInt(Pd);
    let op : CmpOp = Cmp_LE;

</div>

###### Not equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8a73e?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8a73e" />

</div>

###### Encoding

<div>

    FCMNE  <Pd>.<T>, <Pg>/Z, <Zn>.<T>, #0.0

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
    let d : integer = UInt(Pd);
    let op : CmpOp = Cmp_NE;

</div>

###### Assembler Symbols

\<Pd\>  
<a href="" id="isa_fcmeq_p_p_z0_pd">​</a>

Is the name of the destination scalable predicate register, encoded in the “Pd” field.

<!-- -->

\<T\>  
<a href="" id="isa_fcmeq_p_p_z0_t__47">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>**  |
|----------|------------|
| `00`     | `RESERVED` |
| `01`     | `H`        |
| `10`     | `S`        |
| `11`     | `D`        |

<!-- -->

\<Pg\>  
<a href="" id="isa_fcmeq_p_p_z0_pg">​</a>

Is the name of the governing scalable predicate register P0-P7, encoded in the “Pg” field.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcmeq_p_p_z0_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer{} = VL DIV esize;
    let mask : bits(PL) = P{PL}(g);
    let operand : bits(VL) = if AnyActiveElement{PL}(mask, esize) then Z{VL}(n) else Zeros{VL};
    var result : bits(PL);
    let psize : integer{} = esize DIV 8;
    for e = 0 to elements-1 do
        var res : boolean;
        if ActivePredicateElement{PL}(mask, e, esize) then
            let element : bits(esize) = GetElem{esize, VL}(operand, e);
            case op of
                when Cmp_EQ => res = FPCompareEQ{esize}(element, 0[esize-1:0], FPCR());
                when Cmp_GE => res = FPCompareGE{esize}(element, 0[esize-1:0], FPCR());
                when Cmp_GT => res = FPCompareGT{esize}(element, 0[esize-1:0], FPCR());
                when Cmp_NE => res = FPCompareNE{esize}(element, 0[esize-1:0], FPCR());
                when Cmp_LT => res = FPCompareGT{esize}(0[esize-1:0], element, FPCR());
                when Cmp_LE => res = FPCompareGE{esize}(0[esize-1:0], element, FPCR());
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
