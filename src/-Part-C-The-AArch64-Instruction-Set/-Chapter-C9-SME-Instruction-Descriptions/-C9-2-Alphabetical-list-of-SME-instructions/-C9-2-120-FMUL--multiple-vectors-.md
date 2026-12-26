##### ​C9.2.120
FMUL (multiple vectors)

##### C9.2.120 FMUL (multiple vectors)

Multi-vector floating-point multiply

This instruction multiplies all the floating-point elements of the two or four first source vectors by the corresponding floating-point elements of the two or four second source vectors, and places the results in the corresponding elements of the two or four destination vectors.

This instruction follows SME2 floating-point numerical behaviors corresponding to instructions that place their results in one or more SVE Z vectors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-120-FMUL--multiple-vectors-?lang=en#isa_fmul_mz_zzw_iclass_two_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-120-FMUL--multiple-vectors-?lang=en#isa_fmul_mz_zzw_iclass_two_registers">Two registers</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-120-FMUL--multiple-vectors-?lang=en#isa_fmul_mz_zzw_iclass_four_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-120-FMUL--multiple-vectors-?lang=en#isa_fmul_mz_zzw_iclass_four_registers">Four registers</a>

###### Two registers

###### (FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed898ff?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed898ff" />

</div>

###### Encoding

<div>

    FMUL  { <Zd1>.<T>-<Zd2>.<T> }, { <Zn1>.<T>-<Zn2>.<T> }, { <Zm1>.<T>-<Zm2>.<T> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = UInt(Zd::‘0’);
    let n : integer = UInt(Zn::‘0’);
    let m : integer = UInt(Zm::‘0’);
    let nreg : integer{} = 2;

</div>

###### Four registers

###### (FEAT_SME2p2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed8a46c?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed8a46c" />

</div>

###### Encoding

<div>

    FMUL  { <Zd1>.<T>-<Zd4>.<T> }, { <Zn1>.<T>-<Zn4>.<T> }, { <Zm1>.<T>-<Zm4>.<T> }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2p2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 8 << UInt(size);
    let d : integer = UInt(Zd::‘00’);
    let n : integer = UInt(Zn::‘00’);
    let m : integer = UInt(Zm::‘00’);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_fmul_mz_zzw_zd1">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<a href="" id="isa_fmul_mz_zzw_zd1__2">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<!-- -->

\<T\>  
<a href="" id="isa_fmul_mz_zzw_t_fmul_hsd">​</a>

Is the size specifier, encoded in “size”:

| **size** | **\<T\>** |
|----------|-----------|
| `01`     | `H`       |
| `10`     | `S`       |
| `11`     | `D`       |

<!-- -->

\<Zd2\>  
<a href="" id="isa_fmul_mz_zzw_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn1\>  
<a href="" id="isa_fmul_mz_zzw_zn1__2">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_fmul_mz_zzw_zn1__3">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the first source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_fmul_mz_zzw_zn2__2">​</a>

Is the name of the second scalable vector register of the first source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zm1\>  
<a href="" id="isa_fmul_mz_zzw_zm1__3">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 2.

<a href="" id="isa_fmul_mz_zzw_zm1__4">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the second source multi-vector group, encoded as “Zm” times 4.

<!-- -->

\<Zm2\>  
<a href="" id="isa_fmul_mz_zzw_zm2__2">​</a>

Is the name of the second scalable vector register of the second source multi-vector group, encoded as “Zm” times 2 plus 1.

<!-- -->

\<Zd4\>  
<a href="" id="isa_fmul_mz_zzw_zd4">​</a>

Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

<!-- -->

\<Zn4\>  
<a href="" id="isa_fmul_mz_zzw_zn4__2">​</a>

Is the name of the fourth scalable vector register of the first source multi-vector group, encoded as “Zn” times 4 plus 3.

<!-- -->

\<Zm4\>  
<a href="" id="isa_fmul_mz_zzw_zm4__2">​</a>

Is the name of the fourth scalable vector register of the second source multi-vector group, encoded as “Zm” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    var results : array [[4]] of bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}(n+r);
        let operand2 : bits(VL) = Z{VL}(m+r);
        for e = 0 to elements-1 do
            let element1 : bits(esize) = GetElem{esize, VL}(operand1, e);
            let element2 : bits(esize) = GetElem{esize, VL}(operand2, e);
            let product : bits(esize) = FPMul{esize}(element1, element2, FPCR());
            results[[r]] = SetElem{VL, esize}(results[[r]], e, product);
        end;
    end;
    for r = 0 to nreg-1 do
        Z{VL}(d+r) = results[[r]];
    end;

</div>
