##### ​C9.2.12
BFCLAMP

##### C9.2.12 BFCLAMP

Multi-vector BFloat16 clamp to minimum/maximum number

This instruction clamps each BFloat16 element in the two or four destination vectors to between the BFloat16 minimum value in the corresponding element of the first source vector and the BFloat16 maximum value in the corresponding element of the second source vector and destructively places the clamped results in the corresponding elements of the two or four destination vectors.

The behavior is as follows for each minimum number and maximum number operation:

- Negative zero compares less than positive zero.
- If one value is numeric and the other is a quiet NaN, the quiet NaN value is ignored and the result is the numeric value.
- When FPCR.DN is 0, if either value is a signaling NaN or if both values are NaNs, the result is a quiet NaN derived as follows:
  - If FPCR.AH is 0:
    - If at least one value is a signaling NaN, the result is a quiet NaN derived from the first signaling NaN value.
    - Otherwise, the result is a quiet NaN derived from the first NaN value.
  - If FPCR.AH is 1, the result is a quiet NaN derived from the first NaN value.
- When FPCR.DN is 1, if either value is a signaling NaN or if both values are NaNs, the result is default NaN.

This instruction follows SME2 non-widening BFloat16 numerical behaviors corresponding to instructions that place their results in two or four SVE Z vectors.

This instruction is unpredicated.

ID_AA64ZFR0_EL1.B16B16 indicates whether this instruction is implemented.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-12-BFCLAMP?lang=en#isa_bfclamp_mz_zz_iclass_two_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-12-BFCLAMP?lang=en#isa_bfclamp_mz_zz_iclass_two_registers">Two registers</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-12-BFCLAMP?lang=en#isa_bfclamp_mz_zz_iclass_four_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-12-BFCLAMP?lang=en#isa_bfclamp_mz_zz_iclass_four_registers">Four registers</a>

###### Two registers

###### (FEAT_SME2 && FEAT_SVE_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8aa38?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8aa38" />

</div>

###### Encoding

<div>

    BFCLAMP  { <Zd1>.H-<Zd2>.H }, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_SVE_B16B16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd::‘0’);
    let nreg : integer{} = 2;

</div>

###### Four registers

###### (FEAT_SME2 && FEAT_SVE_B16B16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f59?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f59" />

</div>

###### Encoding

<div>

    BFCLAMP  { <Zd1>.H-<Zd4>.H }, <Zn>.H, <Zm>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) || !IsFeatureImplemented(FEAT_SVE_B16B16) then
        EndOfDecode(Decode_UNDEF);
    end;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let d : integer = UInt(Zd::‘00’);
    let nreg : integer{} = 4;

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_bfclamp_mz_zz_zd1">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<a href="" id="isa_bfclamp_mz_zz_zd1__2">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<!-- -->

\<Zd2\>  
<a href="" id="isa_bfclamp_mz_zz_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_bfclamp_mz_zz_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_bfclamp_mz_zz_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

<!-- -->

\<Zd4\>  
<a href="" id="isa_bfclamp_mz_zz_zd4">​</a>

Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 16;
    var results : array [[4]] of bits(VL);
    for r = 0 to nreg-1 do
        let operand1 : bits(VL) = Z{VL}(n);
        let operand2 : bits(VL) = Z{VL}(m);
        let operand3 : bits(VL) = Z{VL}(d+r);
        for e = 0 to elements-1 do
            let element1 : bits(16) = GetElem{16, VL}(operand1, e);
            let element2 : bits(16) = GetElem{16, VL}(operand2, e);
            let element3 : bits(16) = GetElem{16, VL}(operand3, e);
            let maxelement : bits(16) = BFMaxNum{16}(element1, element3, FPCR());
            let clamped : bits(16) = BFMinNum{16}(maxelement, element2, FPCR());
            results[[r]] = SetElem{VL, 16}(results[[r]], e, clamped);
        end;
    end;
    for r = 0 to nreg-1 do
        Z{VL}(d+r) = results[[r]];
    end;

</div>
