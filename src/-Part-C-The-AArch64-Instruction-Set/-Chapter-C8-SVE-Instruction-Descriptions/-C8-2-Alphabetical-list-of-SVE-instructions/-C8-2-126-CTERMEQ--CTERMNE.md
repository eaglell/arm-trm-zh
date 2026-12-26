##### ​C8.2.126
CTERMEQ, CTERMNE

##### C8.2.126 CTERMEQ, CTERMNE

Compare and terminate loop

This instruction detects termination conditions in serialized vector loops by testing whether the comparison between the scalar source operands holds true. If the comparison is not successful, the instruction tests the state of the !Last condition flag (C), which indicates whether the previous flag-setting predicate instruction selected the last element of the vector partition.

The Z and C condition flags are preserved by this instruction. The N and V condition flags are set as a pair to generate one of the following conditions for a subsequent conditional instruction:

| Condition | N   | V   | Meaning                                                      |
|-----------|-----|-----|--------------------------------------------------------------|
| GE        | 0   | 0   | Continue loop (compare failed and last element not selected) |
| LT        | 0   | 1   | Terminate loop (last element selected)                       |
| LT        | 1   | 0   | Terminate loop (compare succeeded)                           |
| GE        | 1   | 1   | Never generated                                              |

The scalar source operands are 32-bit or 64-bit general-purpose registers of the same size.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-126-CTERMEQ--CTERMNE?lang=en#isa_ctermeq_rr_iclass_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-126-CTERMEQ--CTERMNE?lang=en#isa_ctermeq_rr_iclass_equal">Equal</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-126-CTERMEQ--CTERMNE?lang=en#isa_ctermeq_rr_iclass_not_equal" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-126-CTERMEQ--CTERMNE?lang=en#isa_ctermeq_rr_iclass_not_equal">Not equal</a>

###### Equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8acaf?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8acaf" />

</div>

###### Encoding

<div>

    CTERMEQ  <R><n>, <R><m>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32 << UInt(sz);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let cmp_op : CmpOp = Cmp_EQ;

</div>

###### Not equal

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8ae07?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8ae07" />

</div>

###### Encoding

<div>

    CTERMNE  <R><n>, <R><m>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 32 << UInt(sz);
    let n : integer = UInt(Rn);
    let m : integer = UInt(Rm);
    let cmp_op : CmpOp = Cmp_NE;

</div>

###### Assembler Symbols

\<R\>  
<a href="" id="isa_ctermeq_rr_r__4">​</a>

Is a width specifier, encoded in “sz”:

| **sz** | **\<R\>** |
|--------|-----------|
| `0`    | `W`       |
| `1`    | `X`       |

<!-- -->

\<n\>  
<a href="" id="isa_ctermeq_rr_n__5">​</a>

Is the number \[0-30\] of the source general-purpose register or the name ZR (31), encoded in the “Rn” field.

<!-- -->

\<m\>  
<a href="" id="isa_ctermeq_rr_m__3">​</a>

Is the number \[0-30\] of the source general-purpose register or the name ZR (31), encoded in the “Rm” field.

###### Operation

<div>

    CheckSVEEnabled();
    let operand1 : bits(esize) = X{esize}(n);
    let operand2 : bits(esize) = X{esize}(m);
    let element1 : integer = UInt(operand1);
    let element2 : integer = UInt(operand2);
    var term : boolean;
    case cmp_op of
        when Cmp_EQ => term = element1 == element2;
        when Cmp_NE => term = element1 != element2;
    end;
    if term then
        PSTATE.N = ‘1’;
        PSTATE.V = ‘0’;
    else
        PSTATE.N = ‘0’;
        PSTATE.V = NOT PSTATE.C;
    end;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
