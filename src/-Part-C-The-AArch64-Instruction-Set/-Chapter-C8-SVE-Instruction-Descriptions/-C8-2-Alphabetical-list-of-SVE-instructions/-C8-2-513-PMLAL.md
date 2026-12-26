##### ​C8.2.513
PMLAL

##### C8.2.513 PMLAL

Multi-vector polynomial multiply long and accumulate

This instruction performs a polynomial multiplication over \[0, 1\] of the even-numbered elements of the first source vector by the corresponding elements of the second source vector, and then performs a bitwise exclusive-OR between the result and the overlapping double-width elements of the first destination vector. The same operation is performed with odd-numbered elements of the source vectors, writing to the second destination vector. This instruction is unpredicated.

This instruction is legal when executed in Streaming SVE mode if both FEAT_SSVE_AES and FEAT_SVE_AES2 are implemented.

###### SVE2

###### (FEAT_SVE_AES2)

<div class="documents-fignone">

<div>

<a href="" class="documents-figcap"></a>

</div>

<img src="https://documentation-service.arm.com/static/6b23e309104f53664ed8b1fa?token=" class="document-resource" data-document-resource-id="6b23e309104f53664ed8b1fa" />

</div>

###### Encoding

<div>

    PMLAL  { <Zda1>.Q-<Zda2>.Q }, <Zn>.D, <Zm>.D

</div>

###### Decode for this encoding

<div>

    if !IsFeatureImplemented(FEAT_SVE_AES2) then EndOfDecode(Decode_UNDEF); end;
    let esize : integer{} = 128;
    let n : integer = UInt(Zn);
    let m : integer = UInt(Zm);
    let da : integer = UInt(Zda::‘0’);

</div>

###### Assembler Symbols

\<Zda1\>  
<a href="" id="isa_pmlal_mz_zzzw_zda1">​</a>

Is the name of the first scalable vector register of the destination multi-vector group, encoded as “Zda” times 2.

<!-- -->

\<Zda2\>  
<a href="" id="isa_pmlal_mz_zzzw_zda2">​</a>

Is the name of the second scalable vector register of the destination multi-vector group, encoded as “Zda” times 2 plus 1.

<!-- -->

\<Zn\>  
<a href="" id="isa_pmlal_mz_zzzw_zn__2">​</a>

Is the name of the first source scalable vector register, encoded in the “Zn” field.

<!-- -->

\<Zm\>  
<a href="" id="isa_pmlal_mz_zzzw_zm">​</a>

Is the name of the second source scalable vector register, encoded in the “Zm” field.

###### Operation

<div>

    if IsFeatureImplemented(FEAT_SSVE_AES) then
        CheckSVEEnabled();
    else
        CheckNonStreamingSVEEnabled();
    end;
    let VL : integer{} = CurrentVL();
    let elements : integer{} = VL DIV esize;
    let operand1 : bits(VL) = Z{VL}(n);
    let operand2 : bits(VL) = Z{VL}(m);
    var result_lo : bits(VL) = Z{VL}(da + 0);
    var result_hi : bits(VL) = Z{VL}(da + 1);
    for e = 0 to elements-1 do
        let element1_lo : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand1, 2*e + 0);
        let element2_lo : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand2, 2*e + 0);
        let element1_hi : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand1, 2*e + 1);
        let element2_hi : bits(esize DIV 2) = GetElem{esize DIV 2, VL}(operand2, 2*e + 1);
        let product_lo : bits(esize) = PolynomialMult{esize DIV 2, esize DIV 2}(element1_lo,
                                                                                element2_lo);
        let product_hi : bits(esize) = PolynomialMult{esize DIV 2, esize DIV 2}(element1_hi,
                                                                                element2_hi);
        let reselt_lo : bits(esize) = GetElem{esize, VL}(result_lo, e);
        result_lo = SetElem{VL, esize}(result_lo, e, reselt_lo XOR product_lo);
        let reselt_hi : bits(esize) = GetElem{esize, VL}(result_hi, e);
        result_hi = SetElem{VL, esize}(result_hi, e, reselt_hi XOR product_hi);
    end;
    Z{VL}(da + 0) = result_lo;
    Z{VL}(da + 1) = result_hi;

</div>

###### Operational Information

This instruction is a data-independent-time instruction as described in <a href="/documentation/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3" class="document-topic" data-document-topic-path="/ddi0487/na/-Part-B-The-AArch64-Application-Level-Architecture/-Chapter-B1-The-AArch64-Application-Level-Programmers--Model/-B1-5-Software-control-features-and-EL0/-B1-5-6-About-PSTATE-DIT?lang=en#beiccddab3">About PSTATE.DIT</a>.
