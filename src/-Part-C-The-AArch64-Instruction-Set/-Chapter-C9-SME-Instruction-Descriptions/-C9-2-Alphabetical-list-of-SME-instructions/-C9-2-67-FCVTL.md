##### ​C9.2.67
FCVTL

##### C9.2.67 FCVTL

Multi-vector half-precision convert to deinterleaved single-precision

This instruction converts each element of the source vector from half-precision to single-precision floating-point, and places the two-way deinterleaved results in the double-width destination elements of the destination vectors.

This instruction follows SME2 floating-point numerical behaviors corresponding to instructions that place their results in one or more SVE Z vectors.

This instruction is unpredicated.

ID_AA64SMFR0_EL1.F16F16 indicates whether this instruction is implemented.

###### SME2

###### (FEAT_SME_F16F16)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e308104f53664ed89df9?token=" class="document-resource" data-document-resource-id="6b23e308104f53664ed89df9" />

</div>

###### Encoding

<div>

    FCVTL  { <Zd1>.S-<Zd2>.S }, <Zn>.H

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SME_F16F16) then EndOfDecode(Decode_UNDEF); end;
    let n : integer = UInt(Zn);
    let d : integer = UInt(Zd::‘0’);

</div>

###### Assembler Symbols

\<Zd1\>  
<a href="" id="isa_fcvtl_mz2_z_zd1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zd” times 2.

<!-- -->

\<Zd2\>  
<a href="" id="isa_fcvtl_mz2_z_zd2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zd” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_fcvtl_mz2_z_zn">​</a>

Is the name of the source scalable vector register, encoded in the “Zn” field.

###### Operation

<div>

    CheckStreamingSVEEnabled();
    let VL : integer{} = CurrentVL();
    let pairs : integer{} = VL DIV 32;
    let operand : bits(VL) = Z{VL}(n);
    var result0 : bits(VL);
    var result1 : bits(VL);
    for p = 0 to pairs-1 do
        let element1 : bits(16) = GetElem{16, VL}(operand, 2*p+0);
        let element2 : bits(16) = GetElem{16, VL}(operand, 2*p+1);
        let res1 : bits(32) = FPConvertSVE{32, 16}(element1, FPCR());
        let res2 : bits(32) = FPConvertSVE{32, 16}(element2, FPCR());
        result0 = SetElem{VL, 32}(result0, p, res1);
        result1 = SetElem{VL, 32}(result1, p, res2);
    end;
    Z{VL}(d+0) = result0;
    Z{VL}(d+1) = result1;

</div>
