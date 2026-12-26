##### ​C8.2.879
UQINCP (scalar)

##### C8.2.879 UQINCP (scalar)

Unsigned saturating increment scalar by count of true predicate elements

This instruction determines the number of true elements in the source predicate and then uses the result to increment the scalar destination. The result is saturated to the general-purpose register’s unsigned integer range.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-879-UQINCP--scalar-?lang=en#isa_uqincp_r_p_r_iclass_32_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-879-UQINCP--scalar-?lang=en#isa_uqincp_r_p_r_iclass_32_bit">32-bit</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-879-UQINCP--scalar-?lang=en#isa_uqincp_r_p_r_iclass_64_bit" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C8-SVE-Instruction-Descriptions/-C8-2-Alphabetical-list-of-SVE-instructions/-C8-2-879-UQINCP--scalar-?lang=en#isa_uqincp_r_p_r_iclass_64_bit">64-bit</a>

###### 32-bit

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8991d?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8991d" />

</div>

###### Encoding

<div>

    UQINCP  <Wdn>, <Pm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let m : integer = UInt(Pm);
    let dn : integer = UInt(Rdn);
    let unsigned : boolean = TRUE;
    let ssize : integer{} = 32;

</div>

###### 64-bit

###### (FEAT_SVE \|\| FEAT_SME)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b271?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b271" />

</div>

###### Encoding

<div>

    UQINCP  <Xdn>, <Pm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE) && !IsFeatureImplemented(FEAT_SME) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let m : integer = UInt(Pm);
    let dn : integer = UInt(Rdn);
    let unsigned : boolean = TRUE;
    let ssize : integer{} = 64;

</div>

###### Assembler Symbols

\<Wdn\>  
<a href="" id="isa_uqincp_r_p_r_wdn">​</a>

Is the 32-bit name of the source and destination general-purpose register, encoded in the “Rdn” field.

<!-- -->

\<Pm\>  
<a href="" id="isa_uqincp_r_p_r_pm__3">​</a>

Is the name of the source scalable predicate register, encoded in the “Pm” field.

<!-- -->

\<T\>  
<a href="" id="isa_uqincp_r_p_r_t__31">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Xdn\>  
<a href="" id="isa_uqincp_r_p_r_xdn">​</a>

Is the 64-bit name of the source and destination general-purpose register, encoded in the “Rdn” field.

###### Operation

<div>

    CheckSVEEnabled();
    let VL : integer{} = CurrentVL();
    let PL : integer{} = VL DIV 8;
    let elements : integer = VL DIV esize;
    let operand1 : bits(ssize) = X{ssize}(dn);
    let operand2 : bits(PL) = P{PL}(m);
    var result : bits(ssize);
    var count : integer = 0;
    for e = 0 to elements-1 do
        if ActivePredicateElement{PL}(operand2, e, esize) then
            count = count + 1;
        end;
    end;
    if unsigned then
        (result, -) = UnsignedSatQ{ssize}(UInt(operand1) + count);
        X{64}(dn) = ZeroExtend{64}(result);
    else
        (result, -) = SignedSatQ{ssize}(SInt(operand1) + count);
        X{64}(dn) = SignExtend{64}(result);
    end;

</div>

###### Operational Information

If FEAT_SME is implemented and the PE is in Streaming SVE mode, then any subsequent instruction that is dependent on the general-purpose register written by this instruction might be significantly delayed.
