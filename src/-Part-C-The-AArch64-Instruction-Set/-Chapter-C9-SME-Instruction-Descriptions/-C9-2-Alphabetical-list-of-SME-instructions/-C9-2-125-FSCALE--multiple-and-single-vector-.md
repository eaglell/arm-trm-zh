##### ​C9.2.125
FSCALE (multiple and single vector)

##### C9.2.125 FSCALE (multiple and single vector)

Multi-vector floating-point adjust exponent by vector

This instruction multiplies the floating-point elements of the two or four first source vectors by 2.0 to the power of the signed integer values in the corresponding elements of the second source vector and destructively places the results in the corresponding elements of the two or four first source vectors.

This instruction follows SME2 floating-point numerical behaviors corresponding to instructions that place their results in one or more SVE Z vectors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-125-FSCALE--multiple-and-single-vector-?lang=en#isa_fscale_mz_zzv_iclass_two_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-125-FSCALE--multiple-and-single-vector-?lang=en#isa_fscale_mz_zzv_iclass_two_registers">Two registers</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-125-FSCALE--multiple-and-single-vector-?lang=en#isa_fscale_mz_zzv_iclass_four_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-125-FSCALE--multiple-and-single-vector-?lang=en#isa_fscale_mz_zzv_iclass_four_registers">Four registers</a>

###### Two registers

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a102?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a102" />

</div>

###### Encoding

<div>

    FSCALE  { <Zdn1>.<T>-<Zdn2>.<T> }, { <Zdn1>.<T>-<Zdn2>.<T> }, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let dn : integer = UInt(Zdn::‘0’);
    let m : integer = UInt(‘0’::Zm);
    let nreg : integer{} = 2;

</div>

###### Four registers

###### (FEAT_SME2 && FEAT_FP8)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8abf8?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8abf8" />

</div>

###### Encoding

<div>

    FSCALE  { <Zdn1>.<T>-<Zdn4>.<T> }, { <Zdn1>.<T>-<Zdn4>.<T> }, <Zm>.<T>

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_FP8) then
        EndOfDecode(Decode_UNDEF);
    end;
    let esize : integer{} = 8 << UInt(size);
    let dn : integer = UInt(Zdn::‘00’);
    let m : integer = UInt(‘0’::Zm);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Zdn1\>  
<a href="" id="isa_fscale_mz_zzv_zdn1">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 2.

<a href="" id="isa_fscale_mz_zzv_zdn1__2">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 4.

<!-- -->

\<T\>  
<a href="" id="isa_fscale_mz_zzv_t__37">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zdn2\>  
<a href="" id="isa_fscale_mz_zzv_zdn2">​</a>

Is the name of the second scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 2 plus 1.

<!-- -->

\<Zm\>  
<a href="" id="isa_fscale_mz_zzv_zm__2">​</a>

Is the name of the second source scalable vector register Z0-Z15, encoded in the “Zm” field.

<!-- -->

\<Zdn4\>  
<a href="" id="isa_fscale_mz_zzv_zdn4">​</a>

Is the name of the fourth scalable vector register of the destination and first source multi-vector group, encoded as “Zdn” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    var results : array [[4]] of bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}(dn+r);
        let operand2 : bits(VL) = Z{VL}(m);
        for e = 0 to elements-1 do
            let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
            var res : bits(esize);
            let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
            res = FPScale{esize}(element1, SInt(element2), FPCR());
            results[[r]] = SetElem{VL, esize}(results[[r]], e, res);
        end;
    end;
    for r = 0 to nreg-1 do
        Z{VL}(dn+r) = results[[r]];
    end;

</div>
