##### ​C9.2.63 FCVT
(widening)

##### C9.2.63 FCVT (widening)

Multi-vector half-precision convert to single-precision

This instruction converts each element of the source vector from half-precision to single-precision floating-point, and places the results in the double-width destination elements of the destination vectors.

This instruction follows SME2 floating-point numerical behaviors corresponding to instructions that place their results in one or more SVE Z vectors.

This instruction is unpredicated.

ID_AA64SMFR0_EL1.F16F16 indicates whether this instruction is implemented.

###### SME2

###### (FEAT_SME_F16F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8adb9?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8adb9" />

</div>

###### Encoding

<div>

    FCVT  { <Zd1>.S-<Zd2>.S }, <Zn>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd::‘0’);

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_fcvt_mz2_z_zd1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<!-- -->

\<Zd2\>  
<a href="" id="isa_fcvt_mz2_z_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcvt_mz2_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV 16;
    let operand : bits(VL) = Z{VL}(n);
    var result : bits(2*VL);
    for e = 0 to elements-1 do
        let element : bits(16) = GetElem{16, VL}(operand, e);
        let res : bits(32) = FPConvertSVE{32, 16}(element, FPCR());
        result = SetElem{2*VL, 32}(result, e, res);
    end;
    Z{VL}(d+0) = result[VL-1:0];
    Z{VL}(d+1) = result[2*VL-1:VL];

</div>
