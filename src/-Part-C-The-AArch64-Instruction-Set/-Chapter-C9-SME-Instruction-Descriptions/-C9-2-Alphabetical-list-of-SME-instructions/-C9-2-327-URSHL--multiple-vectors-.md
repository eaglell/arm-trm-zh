##### ​C9.2.327
URSHL (multiple vectors)

##### C9.2.327 URSHL (multiple vectors)

Multi-vector unsigned rounding shift left

This instruction shifts the unsigned elements of the two or four first source vectors by the corresponding elements of the two or four second source vectors, and destructively places the rounded results in the corresponding elements of the two or four first source vectors. A positive shift amount performs a left shift, otherwise a right shift by the negated shift amount is performed.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-327-URSHL--multiple-vectors-?lang=en#isa_urshl_mz_zzw_iclass_two_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-327-URSHL--multiple-vectors-?lang=en#isa_urshl_mz_zzw_iclass_two_registers">Two registers</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-327-URSHL--multiple-vectors-?lang=en#isa_urshl_mz_zzw_iclass_four_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-327-URSHL--multiple-vectors-?lang=en#isa_urshl_mz_zzw_iclass_four_registers">Four registers</a>

###### Two registers

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e0a?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e0a" />

</div>

###### Encoding

<div>

    URSHL  { <Zdn1>.<T>-<Zdn2>.<T> }, { <Zdn1>.<T>-<Zdn2>.<T> }, { <Zm1>.<T>-<Zm2>.<T> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let dn : integer = UInt(Zdn::‘0’);
    let m : integer = UInt(Zm::‘0’);
    let nreg : integer{} = 2;

</div>

###### Four registers

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89e76?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89e76" />

</div>

###### Encoding

<div>

    URSHL  { <Zdn1>.<T>-<Zdn4>.<T> }, { <Zdn1>.<T>-<Zdn4>.<T> }, { <Zm1>.<T>-<Zm4>.<T> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let dn : integer = UInt(Zdn::‘00’);
    let m : integer = UInt(Zm::‘00’);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Zdn1\>  
<a href="" id="isa_urshl_mz_zzw_zdn1">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 2.

<a href="" id="isa_urshl_mz_zzw_zdn1__2">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 4.

<!-- -->

\<T\>  
<a href="" id="isa_urshl_mz_zzw_t__3">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `00`     | `B`       |
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zdn2\>  
<a href="" id="isa_urshl_mz_zzw_zdn2">​</a>

Is the name of the second scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 2 plus 1.

<!-- -->

\<Zm1\>  
<a href="" id="isa_urshl_mz_zzw_zm1__3">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 2.

<a href="" id="isa_urshl_mz_zzw_zm1__4">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 4.

<!-- -->

\<Zm2\>  
<a href="" id="isa_urshl_mz_zzw_zm2__2">​</a>

Is the name of the second scalable vector register of the second source multi-vector group, encoded as “Zm” times 2 plus 1.

<!-- -->

\<Zdn4\>  
<a href="" id="isa_urshl_mz_zzw_zdn4">​</a>

Is the name of the fourth scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 4 plus 3.

<!-- -->

\<Zm4\>  
<a href="" id="isa_urshl_mz_zzw_zm4__2">​</a>

Is the name of the fourth scalable vector register of the second source multi-vector group, encoded as “Zm” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    var results : array [[4]] of bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}(dn+r);
        let operand2 : bits(VL) = Z{VL}(m+r);
        for e = 0 to elements-1 do
            let element : integer = UInt(GetElem{esize, VL}(operand1, e));
            var shift : integer = SInt(GetElem{esize, VL}(operand2, e));
            shift = ShiftSat(shift, esize);
            var res : integer;
            if shift >= 0 then
                res = element << shift;
            else
                shift = -shift;
                res = (element + 1 << (shift - 1)) >> shift;
            end;
            results[[r]] = SetElem{VL, esize}(results[[r]], e, res[esize-1:0]);
        end;
    end;
    for r = 0 to nreg-1 do
        Z{VL}(dn+r) = results[[r]];
    end;

</div>
