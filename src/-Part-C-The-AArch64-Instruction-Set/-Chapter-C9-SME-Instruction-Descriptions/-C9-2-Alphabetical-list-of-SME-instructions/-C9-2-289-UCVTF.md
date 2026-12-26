##### ​C9.2.289
UCVTF

##### C9.2.289 UCVTF

Multi-vector unsigned 32-bit integer convert to single-precision

This instruction converts each element of the two or four source vectors from unsigned 32-bit integer to single-precision, and places the results in the corresponding elements of the two or four destination vectors.

This instruction follows SME2 floating-point numerical behaviors corresponding to instructions that place their results in one or more SVE Z vectors.

This instruction is unpredicated.

It has encodings from 2 classes: <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-289-UCVTF?lang=en#isa_ucvtf_mz_z_iclass_two_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-289-UCVTF?lang=en#isa_ucvtf_mz_z_iclass_two_registers">Two registers</a> and <a href="/documentation/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-289-UCVTF?lang=en#isa_ucvtf_mz_z_iclass_four_registers" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-C-The-AArch64-Instruction-Set/-Chapter-C9-SME-Instruction-Descriptions/-C9-2-Alphabetical-list-of-SME-instructions/-C9-2-289-UCVTF?lang=en#isa_ucvtf_mz_z_iclass_four_registers">Four registers</a>

###### Two registers

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89f02?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89f02" />

</div>

###### Encoding

<div>

    UCVTF  { <Zd1>.S-<Zd2>.S }, { <Zn1>.S-<Zn2>.S }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn::‘0’);
    let d : integer = UInt(Zd::‘0’);
    let nreg : integer{} = 2;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());

</div>

###### Four registers

###### (FEAT_SME2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e307104f53664ed897d2?token=" class="document-resource" data-document-resource-id="6b23e307104f53664ed897d2" />

</div>

###### Encoding

<div>

    UCVTF  { <Zd1>.S-<Zd4>.S }, { <Zn1>.S-<Zn4>.S }

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME2) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn::‘00’);
    let d : integer = UInt(Zd::‘00’);
    let nreg : integer{} = 4;
    let unsigned : boolean = TRUE;
    let rounding : FPRounding = FPRoundingMode(FPCR());

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_ucvtf_mz_z_zd1">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<a href="" id="isa_ucvtf_mz_z_zd1__2">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 4.

<!-- -->

\<Zd2\>  
<a href="" id="isa_ucvtf_mz_z_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn1\>  
<a href="" id="isa_ucvtf_mz_z_zn1__4">​</a>

For the “Two registers” variant: is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 2.

<a href="" id="isa_ucvtf_mz_z_zn1__6">​</a>

For the “Four registers” variant: is the name of the first scalable vector register of the source multi-vector group, encoded as “Zn” times 4.

<!-- -->

\<Zn2\>  
<a href="" id="isa_ucvtf_mz_z_zn2__3">​</a>

Is the name of the second scalable vector register of the source multi-vector group, encoded as “Zn” times 2 plus 1.

<!-- -->

\<Zd4\>  
<a href="" id="isa_ucvtf_mz_z_zd4">​</a>

Is the name of the fourth scalable vector register of the destination multi-vector group, encoded as “Zd” times 4 plus 3.

<!-- -->

\<Zn4\>  
<a href="" id="isa_ucvtf_mz_z_zn4__3">​</a>

Is the name of the fourth scalable vector register of the source multi-vector group, encoded as “Zn” times 4 plus 3.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 32;
    var results : array [[4]] of bits(VL);
    for r = 0 to nreg-1 do
        let operand : bits(VL) = Z{VL}(n+r);
        for e = 0 to elements-1 do
            let element : bits(32) = GetElem{32, VL}(operand, e);
            let fpval : bits(32) = FixedToFP{32, 32}(element, 0, unsigned, FPCR(), rounding);
            results[[r]] = SetElem{VL, 32}(results[[r]], e, fpval);
        end;
    end;
    for r = 0 to nreg-1 do
        Z{VL}(d+r) = results[[r]];
    end;

</div>
